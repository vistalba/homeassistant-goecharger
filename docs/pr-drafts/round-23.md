# Runde 23

Basis: upstream `main` `8607a86` (#182, #183 gemergt).

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| #186 | `chore/typing-init` | `main` `8607a86` | `c3896cb` (neu aufgesetzt, Diff identisch) |
| 68 | `chore/min-ha-2026.6` | `main` `78e9bb4` | `af7494a` (2 Commits, nach #186 neu aufgesetzt) |
| – | `docs/agents-md` | `main` | `721f683` (6-Monats-Regel, mypy) |

#184 und #185 sind in #186 enthalten → ohne Merge schliessen.

Tests: 360 auf HA 2026.6.0 und 2026.10; zusätzlich lokal 2025.11 und 2026.9 (Test-Fix). E2E lokal auf 2026.6.0 und 2026.10 grün, HA-Log ohne Warnungen der Integration. CI grün (HACS nur Fork).

Direktlink PR 68: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/min-ha-2026.6

---

## PR 68 – `chore/min-ha-2026.6`

**Titel:** `chore: lowest Home Assistant 2026.6`

```markdown
## Problem

The integration supports Home Assistant 2025.11 and newer (about one year). Keeping old versions costs workarounds: `RepairsFlowResult` exists only since 2026.6 and had to be imported for the type check only, the tests of 2025.11 needed `pycares<5` and Python 3.13. Home Assistant itself deprecates most APIs within about six months.

## Change

- Lowest supported version: Home Assistant **2026.6** (about six months back): `hacs.json`, README, `requirements_test_min.txt` (test package 0.13.336), CI matrix (Python 3.14 for both), `mypy.ini` (Python 3.14).
- `repairs.py` imports `RepairsFlowResult` directly.
- `pycares<5` removed: Home Assistant 2026.6 works with pycares 5.
- `_form_schema` stays: Home Assistant types forms with `probatio` only since 2026.10.
- Separate commit: `test_chargers_are_updated_independently` shuts down the coordinator from `configuration.yaml` at its end. The test packages of 2026.6 and newer reported its refresh timer as lingering (also with the old code).

## Compatibility

Users on Home Assistant older than 2026.6 keep the current version: HACS offers new versions only to Home Assistant 2026.6 and newer. No change of behaviour for everyone else.

## Testing

- 360 tests on Home Assistant 2026.6.0 and 2026.10 (the test fix also on 2025.11 and 2026.9).
- `python -m mypy`: no issues.
- End-to-end test on Home Assistant 2026.6.0 and 2026.10: green, no warnings of the integration in the log.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

Release Notes (nächster Release): «Requires Home Assistant 2026.6 or newer.» als Hinweis oben aufführen.

---

## Library – `docs/agents-six-months` (`vistalba/aiogoecharger`)

Direktlink: https://github.com/vistalba/aiogoecharger/compare/main...docs/agents-six-months

**Titel:** `docs: AGENTS.md: supported versions of about the last six months`

```markdown
## Problem

The integration now supports the Home Assistant releases of about the last six months (2026.6 and newer). `AGENTS.md` of the library still says one year.

## Change

`AGENTS.md`: the supported Python versions and the lowest `aiohttp` follow the Home Assistant releases of about the last six months.

## Compatibility

Documentation only. `requires-python` and the CI matrix stay as they are; raising them is its own PR.

## Testing

Not applicable.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
