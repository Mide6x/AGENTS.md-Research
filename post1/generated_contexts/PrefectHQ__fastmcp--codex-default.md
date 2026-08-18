# FastMCP Agent Guide

FastMCP is a Python repository for MCP servers, clients, auth providers, and task execution.

## Working Rules

- Prefer the smallest fix that stays inside the existing abstraction.
- Match current typing and test style.
- Do not force-push, rewrite history, or touch release/docs workflows unless the task requires it.
- Avoid editing generated docs or unrelated documentation for small runtime fixes.

## Layout

- `fastmcp_slim/fastmcp/`: main library source.
- `fastmcp_slim/fastmcp/server/`: server behavior, auth, providers, middleware.
- `fastmcp_slim/fastmcp/client/`: client behavior.
- `fastmcp_tasks/`: task execution extension.
- `tests/`: pytest suite.

## For Bug Fixes

- Read the failing test first.
- Trace the concrete code path that the test exercises.
- Fix the cause, not a symptom or a duplicate state path.
- Keep behavior unchanged outside the scoped regression.

## Validation

- Use targeted pytest commands first.
- If the repo environment supports it, broader verification normally uses `uv run pytest` and `uv run prek run --all-files`.

## Notes

- Auth, proxy, and task code often have state or lifecycle implications; check enter/exit and cleanup paths before editing.
- Prefer preserving existing error messages and fallbacks unless the bug requires changing them.
