# AGENTS.md

Instructions for AI coding agents (and humans) working on this repository.

## Project

Asynchronous Python client for the local HTTP API (v1 and v2) of the
go-eCharger. No dependency on Home Assistant; used by the integration
[homeassistant-goecharger](https://github.com/cathiele/homeassistant-goecharger).
Published on PyPI.

## References

- go-e API v1: [goecharger/go-eCharger-API-v1](https://github.com/goecharger/go-eCharger-API-v1)
- go-e API v2: [goecharger/go-eCharger-API-v2](https://github.com/goecharger/go-eCharger-API-v2),
  keys per firmware in `API_KEYS_FIRMWARE/`
- [Integration Quality Scale](https://developers.home-assistant.io/docs/core/integration-quality-scale/),
  rules that concern a library: `async-dependency`, `inject-websession`,
  `strict-typing`
- Home Assistant skill [`ha-integration-knowledge`](https://github.com/home-assistant/core/blob/dev/.claude/skills/ha-integration-knowledge/SKILL.md)

## Principles

- Typed results: `ChargerStatus` and enums, not raw values.
- A key the charger does not send is `None`: older firmware keeps working.
- The caller passes the `aiohttp` session.
- Values stay compatible with the old library `goecharger` (parity test).
- Semantic versioning; no breaking change in a minor release.
- Never commit personal data. Fixtures are real recordings, anonymized with
  `scripts/record_status.py`.
- Code comments, commits, PRs and docs are in English.

## Testing

- `ruff format --check`, `ruff check`, `mypy` (strict) and `pytest` with
  100 % coverage, as in CI.
- Change an existing test only when the change makes it fail on purpose.
- New keys or setters get parse and client tests (with `tests/fake_charger.py`).
- Check new values with a real charger when possible.

## Release

- Version in `pyproject.toml`; GitHub release with tag `v<version>`;
  PyPI publishes with Trusted Publishing. Release notes list the changes.
- The integration updates the library in its own `chore:` PR.

## Contributions

- One branch and one PR per feature or fix; branch `<type>/<kebab-case>`.
- PR title with a conventional prefix; body with `## Problem`, `## Change`,
  `## Compatibility`, `## Testing`.
