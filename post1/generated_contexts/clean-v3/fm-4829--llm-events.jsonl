# AGENTS.md

## Navigation

- `fastmcp_slim/fastmcp/` is the main `fastmcp` implementation: server, client, tools, resources, prompts, CLI, apps, and utilities.
- `fastmcp_tasks/fastmcp_tasks/` implements the background-tasks extension.
- `fastmcp_remote/fastmcp_remote/` is the standalone remote-MCP stdio bridge.
- `tests/` mirrors feature areas (`server/`, `client/`, `tools/`, `resources/`, `tasks/`, `cli/`, etc.); shared fixtures and isolation live in `tests/conftest.py`.
- `docs/` contains user documentation; `examples/` contains runnable feature examples.

## Implementation constraints

- This is a `uv` workspace. Make changes in the owning package, not the top-level `fastmcp` meta-package.
- Preserve `fastmcp/__init__.py` lazy imports: importing `fastmcp` must not eagerly import client/server dependency chains.
- Keep optional functionality behind its declared extras and retain helpful missing-extra import errors.
- Maintain Python 3.10 compatibility and Ruff/ty configuration in the root `pyproject.toml`.
- Treat `docs/python-sdk/` as generated API-reference output; regenerate it with the relevant `just api-ref…` command rather than hand-editing generated pages.

## Targeted testing

- Set up dependencies with `uv sync`; run a focused test with `uv run --frozen pytest -xvs <test path>`.
- Run the full suite with `just test`; type-check with `just typecheck`.
- Use tests nearest the changed feature area. `tests/test_mcp_config.py` exercises configuration, subprocess, and transport behavior; it has extended timeouts.
- Tests under `tests/integration_tests/` are automatically marked `integration`; exclude them locally with `-m "not integration"` when appropriate.
- `client_process` and `subprocess_heavy` tests create processes and should remain explicitly marked. MCP conformance tests require Node.js and `npx` and run with `-m conformance`.
