# PR-Entwurf – Library `vistalba/aiogoecharger`

**Status: ✅ #1 gemergt, v0.1.0 auf PyPI (22.12.2026).** PR 32 kann eröffnet werden, sobald PR 31 gemergt ist; Tests mit dem PyPI-Paket: 226 grün.

Eigenes Repo: du eröffnest und mergst selbst. Danach Release auf PyPI, erst dann kann die Integration umgestellt werden (PR 32, [`round-14.md`](round-14.md)).

| Nr. | Branch | Baut auf | Commits |
|---|---|---|---|
| A1 | `feat/async-client` | `main` | `335297b` … `52f2d94` (6) |

Tests: 395 grün auf Python 3.13 und 3.14, aiohttp 3.10 und 3.14, Coverage 100 %, ruff und mypy strict sauber. Die CI läuft erst mit dem PR (Workflow ist noch nicht auf `main`).

**Vorgehen:**
1. PR A1 eröffnen, CI abwarten, mergen (Merge-Commit oder Squash, beides geht).
2. Einmalig auf pypi.org: *Account → Publishing → Add a new pending publisher*: Owner `vistalba`, Repository `aiogoecharger`, Workflow `release.yml`, Environment `pypi`.
3. Einmalig auf GitHub: *Settings → Environments → New environment* `pypi`.
4. GitHub-Release mit Tag `v0.1.0` erstellen. Der Workflow `release.yml` prüft, dass Tag und Version übereinstimmen, und lädt auf PyPI hoch.
5. Kontrolle: https://pypi.org/project/aiogoecharger/ zeigt 0.1.0. Dann mir Bescheid geben.

Direktlink:
`https://github.com/vistalba/aiogoecharger/compare/main...feat/async-client?expand=1`

---

## PR A1 – `feat/async-client`

**Titel:** `feat: asynchronous client for the local HTTP API v1 and v2`

```markdown
## Problem

`goecharger` is synchronous (requests), so Home Assistant has to run every request in an executor thread. It only knows the API v1, which go-e does not develop further; newer chargers (hardware v3/v4) also offer the API v2 with more values (phase switching, model status, reboot).

## Change

New package `aiogoecharger`, replacing the old code of this fork:
- asynchronous client with aiohttp; takes an existing session (Home Assistant)
- API v1 (`/status`, `/mqtt?payload=`) and v2 (`/api/status`, `/api/set`), detected automatically or set fixed
- typed status (`ChargerStatus`) with SI units (V, A, W, kWh, °C) and enums
- setters check their values and the answer of the charger (`GoeChargerSetError` if the charger keeps the old value)
- clear errors: connection, response, setting, not supported (e.g. a go-eController)
- API v2 has no stop mode: the charger stops by kWh as soon as a charge limit is set; `StopMode.MANUAL` removes the charge limit
- a temperature sensor that sends `null` is `None`, the others keep their value
- `scripts/record_status.py`: records anonymized answers of a charger for tests (Python 3.8+, no dependencies)
- packaging with `pyproject.toml` (hatchling), CI (ruff, mypy strict, pytest on Python 3.13/3.14 and the lowest aiohttp), release to PyPI with Trusted Publishing, Dependabot

## Compatibility

New package name and API; `goecharger` stays as it is. The README has a migration table from `goecharger` and lists the intended differences (values are checked instead of clamped, the charge limit is rounded, LED auto off uses `lse`, an unreachable charger raises an error instead of returning zeros).

## Testing

- `tests/test_parity.py`: `goecharger` 0.0.16 and `aiogoecharger` against the same simulated charger. All requests are byte-identical, all values equal, for every recorded answer.
- Answers of a real charger (hardware v4, firmware 60.6), recorded via API v1 and v2 at the same moment, connected and charging: `test_v1_and_v2_agree` checks that both APIs give the same values. This confirmed the units of API v2.
- 395 tests, coverage 100 %, ruff and mypy strict.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
