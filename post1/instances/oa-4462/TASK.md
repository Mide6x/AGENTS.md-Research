# Task

## ID
`oa-4462`

## Repository
`openai/openai-agents-python`

## Pull Request
[fix(sandbox): validate view_image raster content](https://github.com/openai/openai-agents-python/pull/4462)

## Pre-fix Commit
`fdcec69620cec75bd2a8c962155e56ac9415210f`

## Task Description
Fix view_image so raster-looking filenames cannot authorize arbitrary bytes as structured image output. Raster formats should require byte signatures, while SVG and SVGZ should retain their explicit suffix-based compatibility path.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/sandbox/test_view_image_content_validation.py`
