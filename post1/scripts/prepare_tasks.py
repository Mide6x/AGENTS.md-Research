#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
TASKS_FILE = ROOT / "tasks" / "selected_tasks.json"
INSTANCES_DIR = ROOT / "instances"


def run(cmd: list[str], *, cwd: Path | None = None, input_text: str | None = None) -> str:
    proc = subprocess.run(
        cmd,
        cwd=cwd,
        input=input_text,
        text=True,
        capture_output=True,
        check=True,
    )
    return proc.stdout


def ensure_clean_dir(path: Path, force: bool) -> None:
    if path.exists() and force:
      shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def write_task_markdown(task: dict, base_commit: str, instance_dir: Path) -> None:
    md = f"""# Task

## ID
`{task["task_id"]}`

## Repository
`{task["repo"]}`

## Pull Request
[{task["title"]}]({task["url"]})

## Pre-fix Commit
`{base_commit}`

## Task Description
{task["body"]}

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
{chr(10).join(f"- `{path}`" for path in task["test_files"])}
"""
    (instance_dir / "TASK.md").write_text(md, encoding="utf-8")


def prepare_task(task: dict, force: bool) -> None:
    repo_dir = ROOT / task["repo_dir"]
    merge_commit = task["merge_commit"]
    base_commit = run(["git", "-C", str(repo_dir), "rev-parse", f"{merge_commit}^"]).strip()
    instance_dir = INSTANCES_DIR / task["task_id"]
    repo_instance = instance_dir / "repo"

    if instance_dir.exists() and not force:
        return

    ensure_clean_dir(instance_dir, force)

    run(["git", "clone", "--shared", "--no-checkout", str(repo_dir), str(repo_instance)])
    run(["git", "checkout", base_commit], cwd=repo_instance)

    diff = run(
        ["git", "-C", str(repo_dir), "diff", base_commit, merge_commit, "--", *task["test_files"]]
    )
    if diff.strip():
        run(["git", "apply", "-"], cwd=repo_instance, input_text=diff)

    task_data = {
        **task,
        "base_commit": base_commit,
        "test_command": [
            "python",
            "-m",
            "pytest",
            "-q",
            *(task.get("test_targets") or task["test_files"]),
        ],
    }
    (instance_dir / "task.json").write_text(json.dumps(task_data, indent=2), encoding="utf-8")
    write_task_markdown(task, base_commit, instance_dir)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    tasks = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    INSTANCES_DIR.mkdir(parents=True, exist_ok=True)
    for task in tasks:
        prepare_task(task, force=args.force)


if __name__ == "__main__":
    main()
