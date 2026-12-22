# Runde 14 – Umstellung auf aiogoecharger (PR 32)

Basis: PR 31 `chore/goecharger-0.2.1` (`2b0773a`). Ein neuer Commit.

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 32 | `feat/aiogoecharger` | 31 | `7c98d73` |

Tests: 226 grün auf HA 2025.11 und 2026.10, mit `aiogoecharger` vom Branch `feat/async-client`.

**Vorgehen:** Als **Draft** eröffnen. Auf «Ready for review» erst, wenn:
1. PR 31 gemergt ist (danach rebase ich diesen Branch), und
2. `aiogoecharger` 0.1.0 auf PyPI ist (siehe [`aiogoecharger.md`](aiogoecharger.md)).

Bis dahin schlägt die CI fehl (Pakete nicht auf PyPI). In der Zeile «Depends on» die Nummer von PR 31 eintragen (oder mir geben).

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/aiogoecharger?expand=1`

---

## PR 32 – `feat/aiogoecharger`

**Titel:** `feat: use the asynchronous library aiogoecharger`

```markdown
> Draft: depends on #<PR 31> – only the last commit is new. Needs `aiogoecharger` 0.1.0 on PyPI; until then the CI fails.

> **Question before review:** do you want this change at all? It replaces `goecharger` with a new library, `aiogoecharger` (my repository, published on PyPI with Trusted Publishing, MIT, 100 % test coverage). It is the base for the API v2 (temperatures with firmware 60.x, 11/22 kW detection, phase switching later). If you prefer, I can:
> - move the library to a neutral place or add you as a maintainer of the repository and on PyPI, or
> - keep `goecharger` and only fix it further.
>
> Just tell me which way you prefer before you spend time on the review.

## Problem

`goecharger` is synchronous: every request to the charger runs in an executor thread (quality scale rule *async-dependency*, Platinum). The library is not developed further, and it only knows the API v1 (#60, #49, #40 need more).

## Change

- `goecharger` → `aiogoecharger` 0.1.0 (https://github.com/vistalba/aiogoecharger), which uses the HTTP session of Home Assistant.
- Still the local HTTP API v1, with the same requests as before. API v2 follows in a separate PR.
- `status.py` turns the status of `aiogoecharger` into the values of the sensors: same keys, texts, units and rounding as before.
- Diagnostics read the raw status through the library; the recorded writes show the new method names (`async_set_current(10)`).
- `loggers` in the manifest: debug logging also logs `aiogoecharger`.

`goecharger` stays a test requirement only, for `tests/test_status.py`.

## Compatibility

Entity IDs, states, units and services stay the same. Two small differences:
- A setting the charger does not take is reported as an error instead of being ignored (the charger answers with the old value).
- The charge limit is rounded to 0.1 kWh instead of cut off (e.g. 2.2999… kWh is now 2.3 kWh, not 2.2 kWh).

## Testing

- `tests/test_status.py`: for all recorded fixtures (firmware 033 to 60.6), further variants, missing keys and 500 random measurements, the sensor values equal those of `goecharger` 0.2.1 (value and type).
- The tests replace only the HTTP session; `aiogoecharger` sends real requests and parses the recorded answers. A setting changes the simulated status, as on the charger.
- New tests: rejected setting, answer without the state of the car (config flow and coordinator), rounding of the charge limit.
- 226 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
