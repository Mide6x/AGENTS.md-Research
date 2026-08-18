# Task

## ID
`oa-4416`

## Repository
`openai/openai-agents-python`

## Pull Request
[fix(sandbox): keep model paths POSIX-normalized](https://github.com/openai/openai-agents-python/pull/4416)

## Pre-fix Commit
`6b62225f03d34833d409fcdac608f0860509dfd5`

## Task Description
Keep sandbox tool path handling independent of the SDK host operating system. Model-provided path strings should be normalized using the sandbox's POSIX rules instead of host-native pathlib behavior.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/sandbox/test_posix_tool_paths.py`
