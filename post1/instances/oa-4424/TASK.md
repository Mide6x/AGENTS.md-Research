# Task

## ID
`oa-4424`

## Repository
`openai/openai-agents-python`

## Pull Request
[fix(mcp): stop handing the tools cache to callers](https://github.com/openai/openai-agents-python/pull/4424)

## Pre-fix Commit
`4e5e7b26956d3f4065c9b8681fd20c6a396011aa`

## Task Description
The MCP server leaks its live tools cache to callers. Returning the internal cached list lets callers mutate shared state and corrupt later results. The cache must stay internal and callers should receive snapshots.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/mcp/test_caching.py`
