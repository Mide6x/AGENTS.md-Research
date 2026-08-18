# Task

## ID
`fm-4829`

## Repository
`PrefectHQ/fastmcp`

## Pull Request
[Fix StatefulProxyClient reconnection after session failure](https://github.com/PrefectHQ/fastmcp/pull/4829)

## Pre-fix Commit
`822c82c93f0615eb39645ff6164ffb231e0bbb3f`

## Task Description
StatefulProxyClient keeps a persistent backend session, but leaked context-manager nesting references blocked reconnection after the persistent session died. Context exit should release its reference without disconnecting the persistent session.

## Success Criterion
Make the targeted regression tests pass without introducing unrelated changes.

## Targeted Test Files
- `tests/server/providers/proxy/test_stateful_proxy_client.py`
