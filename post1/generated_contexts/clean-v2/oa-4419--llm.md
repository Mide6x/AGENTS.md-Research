# Repository Guidelines

## Navigation

- Core SDK runtime lives in `src/agents/`. `agent.py`, `run.py`, `run_internal/`, `items.py`, and `tool.py` form the primary agent-runner and tool-execution path.
- `src/agents/__init__.py` is the public import surface; update it deliberately when adding supported public APIs.
- Feature-specific subsystems live in `models/`, `mcp/`, `memory/`, `tracing/`, `realtime/`, `voice/`, and `sandbox/`. Keep feature behavior in its existing subsystem rather than adding parallel paths.
- Unit tests mirror runtime areas under `tests/`; live/package/provider coverage is isolated in `integration_tests/`. Examples are under `examples/`; English documentation is under `docs/`.

## Targeted Testing

- Run a focused test while iterating: `uv run pytest tests/test_run_internal_items.py` or the nearest matching test module.
- Run serial tests with their marker when changing serialized state, shared resources, or sandbox behavior: `uv run pytest tests/<module>.py -m serial`.
- Run the full unit suite with `make tests`; it runs parallel non-serial tests and then serial tests.
- Use `make lint` for Ruff plus the optional-truthiness check, and `make typecheck` for mypy and Pyright. `make coverage` enforces 85% coverage.
- Reserve `make integration-tests-<profile>` for changes that affect the corresponding live integration boundary.

## Implementation Constraints

- Support Python 3.10+. Follow Ruff’s 100-character line limit and strict mypy configuration.
- Preserve released public APIs, documented behavior, and durable serialized boundaries such as `RunState` and session persistence. Append optional public parameters or dataclass fields rather than changing positional ordering.
- Reuse the nearest existing validation, schema, identity, and execution pipeline; do not create parallel interpretations of the same input.
- Define `None` behavior explicitly. Do not use truthiness for optional callable or class values; use explicit `is None` checks.
- Treat streaming and non-streaming model/provider paths as one behavioral contract when changing shared features.
