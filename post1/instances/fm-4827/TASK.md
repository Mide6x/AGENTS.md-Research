# Task

## ID
`fm-4827`

## Repository
`PrefectHQ/fastmcp`

## Pull Request
[Add audience pinning to GoogleTokenVerifier](https://github.com/PrefectHQ/fastmcp/pull/4827)

## Pre-fix Commit
`19d9360cc1106c5ff6074742ed4cb7f16b9985bb`

## Task Description
GoogleTokenVerifier accepts valid Google credentials but should also support audience pinning so standalone use verifies tokens were minted for the intended OAuth client, not just any Google OAuth client.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/server/auth/providers/test_google.py`
