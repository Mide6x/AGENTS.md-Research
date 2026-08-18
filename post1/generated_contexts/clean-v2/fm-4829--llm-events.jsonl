# Repository Guidelines

## Repository Navigation

- `fastmcp_slim/fastmcp/` is the primary `fastmcp` implementation. Its major surfaces are `server/`, `client/`, `tools/`, `resources/`, `prompts/`, `apps/`, and `utilities/`.
- The root package is a metadata distribution that forwards dependencies to workspace members; do not add primary implementation code there.
- `fastmcp_remote/fastmcp_remote/` provides the `fastmcp-remote` stdio bridge; `fastmcp_tasks/fastmcp_tasks/` implements the optional background-tasks extension.
- Mirror production areas in `tests/`: e.g. server changes belong in `tests/server/`, client changes in `tests/client/`, and task changes in `tests/tasks/`. `tests/integration_tests/` is separately marked as integration coverage.
- `docs/` is the Mintlify documentation source. `docs/v3/` is versioned documentation; update it only when the change intentionally affects v3 content.

## Targeted Testing

- Set up the workspace with `just build` (`uv sync`).
- Run a focused test with `uv run --frozen pytest tests/server/test_example.py -xvs`; pytest automatically includes all workspace source roots.
- Run non-integration coverage with `uv run --frozen pytest -m "not integration" -xvs tests`.
- Use `just test` for the full suite. Tests have a default five-second timeout.
- Run protocol conformance tests with `uv run --frozen pytest -m conformance tests/conformance`; these require Node.js and `npx`.
- Validate typing with `just typecheck`.

## Implementation Constraints

- Support Python 3.10+ and preserve type annotations; `ty` checks `fastmcp_slim`, `fastmcp_remote`, `fastmcp_tasks`, `tests`, and examples.
- Keep imports and formatting compatible with Ruff. The stricter Ruff rules apply to `fastmcp_slim/fastmcp/**`; non-core Python files intentionally have many of those rules disabled.
- Tests run with `FASTMCP_TEST_MODE=1`, isolated settings homes, and automatic async mode. Avoid assumptions about persistent local settings or shared state.
- Do not introduce legacy `httpx` usage: the project uses `httpx2` at the MCP boundary and for FastMCP-owned HTTP.
