# AGENTS.md

## Scope

This repository is the Python Agents SDK (`openai-agents`). Keep guidance here specific to this repo’s layout, test workflow, and implementation boundaries.

## Repository map

- `src/agents/`: SDK runtime and public package surface.
- `src/agents/run.py`: public runtime entrypoint; keep it mostly orchestration.
- `src/agents/run_internal/`: new runner internals belong here, not in `run.py`.
- `src/agents/models/`, `realtime/`, `voice/`, `memory/`, `mcp/`, `sandbox/`, `tracing/`: subsystem owners.
- `src/agents/extensions/`: optional adapters and integrations.
- `src/agents/testing/`: test helpers; prefer these before inventing new fakes.
- `tests/`: main test suite.
- `examples/`: runnable SDK examples; many behavior patterns are easiest to understand here.
- `docs/`: English docs source.
- `docs/ja`, `docs/ko`, `docs/zh`: generated translations; do not edit directly.
- `.agents/references/`: maintainer reference docs for stable runtime invariants.
- `.agents/skills/`: repo-specific agent workflows and required handoff/check steps.

## Navigation rules

- Before changing a runtime boundary, read `.agents/references/README.md`, then only the reference file for the subsystem you are touching.
- For runner behavior, start with `runner-lifecycle.md`, `run-item-lifecycle.md`, and `conversation-state-ownership.md`.
- For tool behavior, read `tool-identity.md` and `tool-execution-lifecycle.md`.
- For model/provider changes, read `model-provider-boundaries.md`.
- For tracing, realtime, voice, sandbox, or persistence work, read the matching reference first.

## Implementation constraints

- Preserve public API compatibility. Constructor parameter order, dataclass field order, intended import paths, and `__all__` exports are treated as contract.
- Keep `src/agents/run.py` thin. Put new orchestration logic in `src/agents/run_internal/`.
- Reuse existing source-of-truth helpers instead of adding parallel normalization, dispatch, or schema paths.
- Prefer narrow support for the requested case over broad protocol emulation.
- Use `agents.decorators.tool` in examples and runnable docs snippets.
- Do not document unreleased behavior in `docs/` if it would be inaccurate for the latest published release.

## Testing workflow

- Use `uv` for Python commands and `make sync` to install dev dependencies.
- Main local verification order is `make format`, `make lint`, `make typecheck`, `make tests`.
- `make tests` runs xdist-safe tests first, then `serial` tests separately.
- Keep the literal marker `pytest.mark.serial` in any file that contains serial tests.
- `make tests-review` is only a lighter review pass; final verification still uses `make tests`.
- Prefer scripted helpers:
  - `agents.testing.ScriptedModel`
  - `agents.realtime.testing.ScriptedRealtimeModel`
  - `agents.voice.testing` utilities
  - `agents.testing.scripted_sandbox_session()`
- Snapshot tests use inline snapshots; update with `make snapshots-fix` or `make snapshots-create`.

## Docs and examples

- For docs changes that affect structure or API reference generation, run `make build-docs`.
- `mkdocs.yml` controls docs navigation and generated reference coverage.
- Examples are part of the repo’s intended usage surface; update them when behavior changes invalidate them.

## Agent-specific repo rules

- Read and follow any relevant skill in `.agents/skills/` before acting when the task matches it.
- Use the repo’s review/verification skills when applicable, especially for runtime code, tests, examples, or build/test configuration changes.
- Treat `.agents/references/` as stable background constraints, not as proof that current code still behaves correctly. Verify against code and tests.
