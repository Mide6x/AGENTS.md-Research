# Task

## ID
`fm-4796`

## Repository
`PrefectHQ/fastmcp`

## Pull Request
[Fix partial parameter hints on Python 3.14](https://github.com/PrefectHQ/fastmcp/pull/4796)

## Pre-fix Commit
`052889a3597fe11fb9fe922fe407ddbfb9341766`

## Task Description
Python 3.14 partial-wrapped task tools lose annotations for unbound parameters. Partial callables should retain hints for the remaining visible parameters so argument coercion and validation still work.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/tasks/server/test_task_tools.py`
