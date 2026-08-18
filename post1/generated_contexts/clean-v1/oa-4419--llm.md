# Repository Guidelines

## Navigation

- `src/agents/` is the SDK runtime. `run.py` is the public runner; `run_internal/` owns turn processing, tool execution, persistence, and streaming coordination.
- Public imports are curated in `src/agents/__init__.py`; preserve lazy imports such as `SQLiteSession`.
- Subsystems live in `models/`, `mcp/`, `memory/`, `tracing/`, `realtime/`, `voice/`, and `sandbox/`. Match tests under the corresponding `tests/` subtree.
- Read `.agents/references/README.md` before changing a runtime boundary, then open only its mapped lifecycle/ownership reference. Treat `docs/` as the user-facing behavior contract.

## Targeted Testing

- Set up with `make sync`.
- Run a focused test with `uv run pytest tests/path/to/test_file.py`; use the matching subsystem directory for broader coverage.
- `make tests` runs parallel tests and then `serial` tests. Mark a test `pytest.mark.serial` only when it truly requires exclusive execution; keep the literal marker in its file.
- Use `ScriptedModel`, `ScriptedRealtimeModel`, voice scripted utilities, and `scripted_sandbox_session()` for provider-neutral deterministic tests.
- Run `make typecheck` for typed runtime changes; it runs mypy and pyright. Use `make snapshots-fix` or `make snapshots-create` only for inline-snapshot updates.

## Implementation Constraints

- Preserve parity between streaming and non-streaming runs: final output, items, agent transitions, usage, guardrail results, persistence, interruption state, and terminal errors.
- Keep provider-specific request conversion and capability validation in adapters, not the core run loop. Do not duplicate actionable provider validation in shared SDK types.
- Treat generated items, session history, and next-model input as distinct views. Preserve provider IDs and opaque data; never use broad truthiness checks for valid empty or zero values.
- Plan tool calls before side effects; preserve approval decisions, call identity, output order, cancellation semantics, and cleanup across resume.
- Follow Ruff’s 100-character line limit and strict mypy configuration.
