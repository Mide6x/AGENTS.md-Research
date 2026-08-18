# Repository Guidelines

## Project Structure & Navigation

FastMCP is a uv workspace with three packages:

- `fastmcp_slim/fastmcp/` is the primary `fastmcp` implementation: server, client, apps, tools, resources, prompts, utilities, and CLI.
- `fastmcp_remote/fastmcp_remote/` provides the `fastmcp-remote` stdio bridge.
- `fastmcp_tasks/fastmcp_tasks/` implements the MCP tasks extension.

Tests mirror the public areas under `tests/` (`server/`, `client/`, `tools/`, `resources/`, `prompts/`, `apps/`, `tasks/`, and `cli/`). Use `docs/` for Mintlify documentation and `examples/` for runnable usage patterns.

The root `fastmcp` distribution is metadata-only; implementation changes normally belong in `fastmcp_slim`. Keep `fastmcp/__init__.py` lazy imports intact so server-only users do not import client dependencies.

Changes to shared MCP component behavior should account for tools, resources, resource templates, and prompts. Their core implementations are in `fastmcp_slim/fastmcp/{tools,resources,prompts}/`.

## Targeted Testing

Initialize the locked workspace with `just build`. Run a focused test with:

```bash
uv run --frozen pytest tests/server/test_server.py::test_name
```

Use `just test` for the repository test suite and `just typecheck` for `ty check`. Tests run async functions automatically; do not add `@pytest.mark.asyncio`.

Use in-memory server/client transport for ordinary behavior tests; reserve HTTP and stdio for transport-specific coverage. Integration tests are auto-marked from `tests/integration_tests/`; select them with `-m integration`. Tests marked `client_process`, `subprocess_heavy`, or `conformance` run serially in CI; conformance tests require Node.js.

For schemas or complex structured values, use `inline-snapshot`; create or update snapshots with `--inline-snapshot=create` or `--inline-snapshot=fix`.

## Implementation Constraints

Python targets 3.10+. Ruff formats and lints Python; `ty` type-checks `fastmcp_slim`, `fastmcp_remote`, `fastmcp_tasks`, tests, and eligible examples. Keep imports at module scope in tests.

The workspace uses local package sources and `uv.lock`; do not change dependency constraints or the lockfile unless the implementation requires it. `fastmcp-slim` keeps optional client/server/provider dependencies separated: avoid introducing optional-feature imports into base import paths.
