# Post 1 Experiment Workspace

This folder contains the research notes, task harness, experiment artifacts, and draft article for:

`Do AGENTS.md Files Actually Make Coding Agents Better? I Tested the Research`

The benchmark here uses small, historical, test-backed GitHub tasks from:

- `openai/openai-agents-python`
- `PrefectHQ/fastmcp`

Each task is evaluated under three conditions:

- `none`: no repository context file
- `human`: repository's committed `AGENTS.md` or `CLAUDE.md`
- `llm`: a generated `AGENTS.md`

Primary scripts:

- `scripts/prepare_tasks.py`: materialize pre-fix task instances
- `scripts/run_experiment.py`: run the agent across conditions and collect metrics

