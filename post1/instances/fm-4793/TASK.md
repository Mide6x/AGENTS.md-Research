# Task

## ID
`fm-4793`

## Repository
`PrefectHQ/fastmcp`

## Pull Request
[fix(openapi): extract parameter-level example and examples](https://github.com/PrefectHQ/fastmcp/pull/4793)

## Pre-fix Commit
`e108bc539e6bc380ecf82d227cc474adeae88e32`

## Task Description
OpenAPI parsing drops parameter-level example and examples declarations. Preserve those values, resolve references, and ensure parameter-level examples take precedence over schema-level examples while remaining JSON-serializable.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/utilities/openapi/test_parser.py`
