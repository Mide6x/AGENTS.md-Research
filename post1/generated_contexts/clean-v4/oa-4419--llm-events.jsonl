# Repository Guidelines

## Navigation

- The installable SDK is in `src/agents/`; `src/agents/__init__.py` is the primary public import surface.
- Core orchestration lives in `agent.py`, `run.py`, `run_state.py`, `items.py`, `tool.py`, and `models/`.
- Feature subsystems are isolated in `sandbox/`, `realtime/`, `voice/`, `memory/`, `tracing/`, and `handoffs/`. Keep changes and tests within the owning subsystem where possible.
- Unit tests mirror this layout under `tests/`; live, built-artifact checks belong in `integration_tests/` and are not part of ordinary unit runs.
- `examples/` and `docs/` demonstrate public behavior; update them only when the requested public behavior changes.

## Targeted Testing

- Bootstrap the development environment with `make sync`.
- Run a focused test with `uv run pytest tests/path/to/test_file.py`.
- Run the subsystem directory after focused changes, e.g. `uv run pytest tests/sandbox`.
- Use `make tests` for the full unit suite. It runs parallel-safe tests first, then serial tests.
- Run `make format-check`, `make lint`, and `make typecheck` for source changes. `make typecheck` runs mypy on `src` and Pyright on both `src` and `tests`.
- Use `make coverage` only when coverage validation is required; it enforces 85%.

## Implementation Constraints

- Python 3.10 is the minimum supported version. Ruff enforces a 100-character line limit and import ordering; mypy is strict.
- Preserve the public API deliberately: exports are centralized through `agents`, while feature-level public exports use subsystem `__init__.py` files and `__all__`.
- For provider-neutral workflow tests, use `agents.testing.ScriptedModel`; use the corresponding scripted Realtime, Voice, and Sandbox helpers for those subsystems.
- Keep tests shard-safe: avoid shared mutable state, fixed writable paths, and order dependence. Mark truly exclusive tests with the literal `pytest.mark.serial`.
- Prefer observable synchronization (events, deterministic fakes, scoped mocks) over sleeps; keep lifecycle cleanup in `finally` paths.
