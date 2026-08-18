# Task

## ID
`oa-4419`

## Repository
`openai/openai-agents-python`

## Pull Request
[fix(realtime): handle non-finite audio rates](https://github.com/openai/openai-agents-python/pull/4419)

## Pre-fix Commit
`c0f2ff7d8f064fd4e15799ec1c1ae21e2e21cf6f`

## Task Description
Fix realtime PCM audio-format normalization for non-finite numeric rates. NaN and positive or negative infinity previously raised while being coerced with int(). They should follow the existing unsupported-rate path and safely fall back to the supported 24 kHz PCM format.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/realtime/test_audio_formats_unit.py`
