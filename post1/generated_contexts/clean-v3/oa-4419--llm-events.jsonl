# Repository Guidelines

## Navigation

- `src/agents/` is the SDK package. `__init__.py` defines the top-level public API; keep exports deliberate.
- Core run orchestration lives in `agent.py`, `run.py`, `run_internal/`, `items.py`, `tool.py`, `guardrail.py`, and `run_state.py`.
- Subsystems live under `models/`, `mcp/`, `memory/`, `tracing/`, `realtime/`, `voice/`, and `sandbox/`. Optional integrations belong in `extensions/`.
- Mirror production ownership in `tests/`; `integration_tests/` validates built wheel/sdist behavior and is not part of `make tests`.
- English documentation is in `docs/`; generated API-reference sources are under `docs/ref/`.

## Targeted Testing

- Bootstrap dependencies with `make sync`.
- Run a focused unit test with `uv run pytest tests/path/to/test_file.py`.
- Run all unit tests with `make tests`; it runs parallel-safe tests under xdist, then serial tests.
- Use `uv run pytest -m serial` when specifically exercising serial tests. Every file containing serial tests must contain the literal `pytest.mark.serial`.
- Use `agents.testing.ScriptedModel` for provider-neutral workflows; use the corresponding scripted Realtime, Voice, and Sandbox helpers for those subsystems.
- Run `make typecheck` for type-sensitive changes, `make lint` for Ruff and optional-truthiness checks, and `make format-check` for formatting.
- `make coverage` enforces 85% coverage. Use integration targets only for changes requiring packaged artifacts, optional extras, live providers, or Docker-backed sandbox behavior.

## Implementation Constraints

- Python 3.10+; use Ruff’s 100-character line limit and Google-style docstrings. Mypy is strict; Pyright checks both `src` and `tests`.
- Preserve deterministic tests: wait on observable state, avoid arbitrary sleeps, isolate mutable globals/resources, and clean up processes or sessions in `finally`.
- Do not call real model methods in unit tests unless explicitly marked `allow_call_model_methods`.
- Keep optional-provider and sandbox dependencies isolated to their declared extras; do not make optional integrations unconditional core imports.
- Update English docs when changing documented public behavior; do not edit translated documentation directly.
