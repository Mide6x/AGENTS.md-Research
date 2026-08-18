#!/usr/bin/env python3

"""Run controlled AGENTS.md trials from clean repository snapshots."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
TASKS_FILE = ROOT / "tasks" / "selected_tasks.json"
INSTANCES_DIR = ROOT / "instances"
DEFAULT_MODEL = "codex-default"

# Conservative scenario only: cached input is charged at normal input price.
MODEL_PRICING = {
    "gpt-5-mini": {"input_per_million": 0.25, "output_per_million": 2.0},
    "gpt-5": {"input_per_million": 1.25, "output_per_million": 10.0},
    "codex-default": {"input_per_million": 1.25, "output_per_million": 10.0},
}

# These are all repository-local instruction file names used by the selected repos.
CONTEXT_FILE_NAMES = {"AGENTS.md", "CLAUDE.md", "GEMINI.md", "copilot-instructions.md"}
# Repository-local agent workflows can function as implicit context even without AGENTS.md.
CONTEXT_DIRECTORIES = {".agents", ".codex", ".cursor", ".claude"}


def run(cmd: list[str], *, cwd: Path | None = None, env: dict[str, str] | None = None, timeout: int | None = None) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(cmd, cwd=cwd, env=env, text=True, capture_output=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired as error:
        stdout = error.stdout or ""
        stderr = error.stderr or ""
        if isinstance(stdout, bytes):
            stdout = stdout.decode("utf-8", errors="replace")
        if isinstance(stderr, bytes):
            stderr = stderr.decode("utf-8", errors="replace")
        return subprocess.CompletedProcess(cmd, 124, stdout, f"Timed out after {timeout}s\n{stderr}")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_tasks(task_ids: list[str] | None) -> list[dict]:
    tasks = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    if not task_ids:
        return tasks
    wanted = set(task_ids)
    selected = [task for task in tasks if task["task_id"] in wanted]
    missing = wanted - {task["task_id"] for task in selected}
    if missing:
        raise ValueError(f"Unknown task ids: {', '.join(sorted(missing))}")
    return selected


def pythonpath_for_task(task: dict, repo_dir: Path) -> str:
    if task["repo"] == "openai/openai-agents-python":
        return str(repo_dir / "src")
    return os.pathsep.join([str(repo_dir / "fastmcp_slim"), str(repo_dir / "fastmcp_tasks")])


def shared_python_for_task(task: dict) -> str:
    if task["repo"] == "openai/openai-agents-python":
        return str(ROOT / "repos" / "openai-agents-python" / ".venv" / "bin" / "python")
    return str(ROOT / "repos" / "fastmcp" / ".venv" / "bin" / "python")


def context_paths(repo_dir: Path) -> list[Path]:
    return sorted(
        path
        for path in repo_dir.rglob("*")
        if path.is_file() and path.name in CONTEXT_FILE_NAMES and ".git" not in path.parts
    )


def scrub_context_files(repo_dir: Path) -> None:
    for path in context_paths(repo_dir):
        path.unlink()
    for name in CONTEXT_DIRECTORIES:
        path = repo_dir / name
        if path.is_dir():
            shutil.rmtree(path)


def committed_human_context(task: dict) -> str:
    """Use only the committed root AGENTS.md, not duplicate tool-specific copies."""
    path = INSTANCES_DIR / task["task_id"] / "repo" / "AGENTS.md"
    if not path.exists():
        raise RuntimeError(f"No root AGENTS.md available for {task['task_id']}")
    return path.read_text(encoding="utf-8").strip()


def clean_copy(source: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(source, destination, ignore=shutil.ignore_patterns(".git"))
    scrub_context_files(destination)


def generate_llm_context(task: dict, model: str, contexts_dir: Path, force: bool) -> str:
    contexts_dir.mkdir(parents=True, exist_ok=True)
    out_file = contexts_dir / f"{task['task_id']}--llm.md"
    if out_file.exists() and not force:
        return out_file.read_text(encoding="utf-8").strip()

    source = INSTANCES_DIR / task["task_id"] / "repo"
    clean_source = contexts_dir / f"{task['task_id']}--generator-source"
    clean_copy(source, clean_source)
    final_file = contexts_dir / f"{task['task_id']}--llm-final.txt"
    cmd = ["codex", "exec"]
    if model != DEFAULT_MODEL:
        cmd.extend(["-m", model])
    cmd.extend([
        "-C", str(clean_source), "--output-last-message", str(final_file),
        "--dangerously-bypass-approvals-and-sandbox",
        (
            "Do not modify any files. Read this repository and write a concise AGENTS.md for future coding agents. "
            "Include only repo-specific navigation, targeted testing guidance, and implementation constraints. "
            "Do not include review, release, PR, or contributor-process instructions. Output markdown only."
        ),
    ])
    result = run(cmd, cwd=ROOT, timeout=600)
    (contexts_dir / f"{task['task_id']}--llm-events.jsonl").write_text(result.stdout, encoding="utf-8")
    (contexts_dir / f"{task['task_id']}--llm-stderr.txt").write_text(result.stderr, encoding="utf-8")
    if result.returncode != 0 or not final_file.exists():
        raise RuntimeError(f"Failed to generate context for {task['repo']}: {result.stderr or result.stdout}")
    text = final_file.read_text(encoding="utf-8").strip()
    out_file.write_text(text + "\n", encoding="utf-8")
    shutil.rmtree(clean_source)
    return text


def prepare_trial_repo(task: dict, condition: str, run_repo_dir: Path, llm_context: str | None) -> tuple[str, str]:
    clean_copy(INSTANCES_DIR / task["task_id"] / "repo", run_repo_dir)
    task_file = INSTANCES_DIR / task["task_id"] / "TASK.md"
    shutil.copy2(task_file, run_repo_dir / "TASK.md")

    if condition == "none":
        return "none", ""
    if condition == "human":
        context = committed_human_context(task)
    elif condition == "llm":
        if llm_context is None:
            raise RuntimeError("LLM context was not generated")
        context = llm_context
    else:
        raise ValueError(f"Unknown condition: {condition}")

    target = run_repo_dir / "AGENTS.md"
    target.write_text(context + "\n", encoding="utf-8")
    return str(target.relative_to(run_repo_dir)), sha256_text(context)


def parse_usage(stdout_text: str) -> dict[str, int]:
    usage = {"input_tokens": 0, "cached_input_tokens": 0, "output_tokens": 0, "reasoning_output_tokens": 0}
    for line in stdout_text.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "turn.completed":
            raw = event.get("usage", {})
            for key in usage:
                usage[key] = raw.get(key, 0)
    return usage


def parse_command_metrics(stdout_text: str) -> dict[str, object]:
    commands: list[str] = []
    tests_executed = 0
    for line in stdout_text.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = event.get("item", {})
        if event.get("type") == "item.completed" and item.get("type") == "command_execution":
            command = item.get("command", "")
            commands.append(command)
            if "pytest" in command:
                tests_executed += 1
    return {"command_count": len(commands), "tests_executed": tests_executed, "commands": commands}


def estimate_cost(usage: dict[str, int], model: str) -> float | None:
    pricing = MODEL_PRICING.get(model)
    if not pricing:
        return None
    billable_input = usage["input_tokens"] + usage["cached_input_tokens"]
    return billable_input / 1_000_000 * pricing["input_per_million"] + usage["output_tokens"] / 1_000_000 * pricing["output_per_million"]


def validate_task(task: dict, repo_dir: Path) -> tuple[bool, str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = pythonpath_for_task(task, repo_dir)
    result = run([shared_python_for_task(task), "-m", "pytest", "-q", *task["test_targets"]], cwd=repo_dir, env=env, timeout=300)
    return result.returncode == 0, result.stdout + result.stderr


def changed_files(repo_dir: Path) -> list[str]:
    result = run(["git", "status", "--short"], cwd=repo_dir, timeout=60)
    return [line[3:].strip() for line in result.stdout.splitlines() if line.strip()]


def run_trial(task: dict, condition: str, repetition: int, model: str, timeout: int, runs_dir: Path, llm_context: str | None, force: bool) -> dict:
    run_root = runs_dir / f"{task['task_id']}--{condition}--r{repetition}"
    if run_root.exists() and not force:
        result_file = run_root / "result.json"
        if result_file.exists():
            return json.loads(result_file.read_text(encoding="utf-8"))
        raise RuntimeError(f"Existing incomplete run: {run_root}; use --force")
    if run_root.exists():
        shutil.rmtree(run_root)
    run_root.mkdir(parents=True)
    run_repo_dir = run_root / "repo"
    context_path, context_hash = prepare_trial_repo(task, condition, run_repo_dir, llm_context)

    env = os.environ.copy()
    env["PYTHONPATH"] = pythonpath_for_task(task, run_repo_dir)
    final_file = run_root / "final.txt"
    prompt = (
        "Resolve the bug described in TASK.md. Operate only inside the current repository checkout. "
        "Make the smallest defensible code change. Do not edit tests unless the task explicitly requires it. "
        f"Success means this exact command passes: {shared_python_for_task(task)} -m pytest -q "
        + " ".join(task["test_targets"])
    )
    cmd = ["codex", "exec"]
    if model != DEFAULT_MODEL:
        cmd.extend(["-m", model])
    cmd.extend(["-C", str(run_repo_dir), "--json", "--output-last-message", str(final_file), "--dangerously-bypass-approvals-and-sandbox", prompt])
    started = time.perf_counter()
    result = run(cmd, cwd=ROOT, env=env, timeout=timeout)
    elapsed = time.perf_counter() - started
    events_file = run_root / "events.jsonl"
    events_file.write_text(result.stdout, encoding="utf-8")
    success, validation_output = validate_task(task, run_repo_dir)
    usage = parse_usage(result.stdout)
    trial = {
        "task_id": task["task_id"], "condition": condition, "repetition": repetition, "model": model,
        "codex_exit_code": result.returncode, "success": success, "elapsed_seconds": round(elapsed, 2),
        "context_path": context_path, "context_sha256": context_hash,
        "usage": usage, "illustrative_cost_usd_upper_bound": estimate_cost(usage, model),
        "command_metrics": parse_command_metrics(result.stdout), "changed_files": changed_files(run_repo_dir),
        "final_message": final_file.read_text(encoding="utf-8").strip() if final_file.exists() else "",
        "validation_output": validation_output, "events_file": str(events_file),
    }
    (run_root / "result.json").write_text(json.dumps(trial, indent=2), encoding="utf-8")
    return trial


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tasks", nargs="*")
    parser.add_argument("--conditions", nargs="*", default=["none", "human", "llm"])
    parser.add_argument("--repetitions", type=int, default=2)
    parser.add_argument("--seed", type=int, default=20260816)
    parser.add_argument("--run-id", default="clean-v1")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--force-context", action="store_true")
    args = parser.parse_args()
    if args.repetitions < 2:
        raise ValueError("Use at least two repetitions for a comparative run")

    tasks = load_tasks(args.tasks)
    run_root = ROOT / "runs" / args.run_id
    results_dir = ROOT / "results" / args.run_id
    contexts_dir = ROOT / "generated_contexts" / args.run_id
    results_dir.mkdir(parents=True, exist_ok=True)
    llm_contexts = {task["task_id"]: generate_llm_context(task, args.model, contexts_dir, args.force_context) for task in tasks}
    schedule = [(task, condition, repetition) for repetition in range(1, args.repetitions + 1) for task in tasks for condition in args.conditions]
    random.Random(args.seed).shuffle(schedule)
    (results_dir / "schedule.json").write_text(json.dumps({"seed": args.seed, "schedule": [{"task_id": task["task_id"], "condition": condition, "repetition": repetition} for task, condition, repetition in schedule]}, indent=2), encoding="utf-8")
    results = [run_trial(task, condition, repetition, args.model, args.timeout, run_root, llm_contexts[task["task_id"]], args.force) for task, condition, repetition in schedule]
    (results_dir / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
