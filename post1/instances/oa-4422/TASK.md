# Task

## ID
`oa-4422`

## Repository
`openai/openai-agents-python`

## Pull Request
[fix: preserve scripted annotation streaming across Python SDK releases](https://github.com/openai/openai-agents-python/pull/4422)

## Pre-fix Commit
`50d65f65c367a3b09dcd3313ee8d78471c35885e`

## Task Description
Preserve scripted annotation streaming before the next Python SDK release introduces accurately typed annotation-added events. Keep annotation contents, event ordering, and sequence numbers intact across released and upcoming SDK versions.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/test_scripted_model.py`
