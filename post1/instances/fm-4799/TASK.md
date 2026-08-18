# Task

## ID
`fm-4799`

## Repository
`PrefectHQ/fastmcp`

## Pull Request
[Backport CIMD assertion audience fix to v3](https://github.com/PrefectHQ/fastmcp/pull/4799)

## Pre-fix Commit
`c587bdd854c85052e908a7c8ef8088d108c87174`

## Task Description
OAuthProxy should validate client assertion audiences against the same normalized token endpoint URL it advertises. Bare-origin base URLs currently produce a double slash and break spec-following clients.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/server/auth/oauth_proxy/test_oauth_proxy.py`
