# Repository Guidelines

## Navigation

This is a `uv` workspace. The primary `fastmcp` implementation is `fastmcp_slim/fastmcp/`; the root package is a dynamic wrapper around `fastmcp-slim`. Keep remote-bridge code in `fastmcp_remote/fastmcp_remote/` and background-task support in `fastmcp_tasks/fastmcp_tasks/`.

Source and tests mirror each other: for example, server code under `fastmcp_slim/fastmcp/server/` is covered by `tests/server/`. Use `docs/` for published documentation and `examples/` for runnable usage patterns.

## Targeted Testing

Run a focused test file with:

```bash
uv run pytest tests/server/test_auth.py
```

Run the parallel suite with:

```bash
uv run pytest -n auto
```

For a fast local pass that excludes external and process-spawning tests:

```bash
uv run pytest -m "not integration and not client_process and not subprocess_heavy"
```

`pytest` handles async tests automatically and applies a five-second default timeout. Use in-memory `FastMCP`/`Client` tests for ordinary behavior; reserve real transports for transport behavior. Tests must be isolated because settings storage is isolated per test.

Mark external-service tests `integration`. Mark stdio client-process tests `client_process`; tests that launch a fresh Python interpreter importing `fastmcp` also need `subprocess_heavy`. Conformance tests require Node.js/npx. Update inline snapshots only deliberately with `--inline-snapshot=fix`.

## Implementation Constraints

Support Python 3.10+. Preserve `fastmcp-slim`’s dependency boundary: optional functionality must not make a bare slim import require the full MCP SDK or optional extras.

Run `uv run ruff check` and `uv run ruff format` for Python changes; run `uv run ty check` when changes affect typed source, tests, or examples. Ruff’s configured rules apply fully to `fastmcp_slim/fastmcp/`; non-core paths have intentionally broader per-file ignores.
