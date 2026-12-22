# Runde 14 – Umstellung auf aiogoecharger (PR 32)

Basis: Upstream-`main` `80fa82f` (enthält #152–#155). Ein Commit.

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 32 | `feat/aiogoecharger` | `main` | `49b6a40` |

Tests: 241 grün auf HA 2025.11 und 2026.10, mit `aiogoecharger` 0.1.0 und `goecharger` 0.2.1 von PyPI. Beim Rebase angepasst: Diagnose eines nicht geladenen Eintrags (#155) fragt den Charger über `aiogoecharger` ab.

**Status: ⏳ #156 als Draft eröffnet.**

**Vorgehen:** Als **Draft** eröffnen. Die Frage an cathiele steht oben im Text. Auf «Ready for review» erst, wenn er sich für einen Weg entschieden hat. Alle Pakete sind auf PyPI, die CI sollte grün sein.

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/aiogoecharger?expand=1`

---

## PR 32 – `feat/aiogoecharger`

**Titel:** `feat: use the asynchronous library aiogoecharger`

```markdown
> Draft: uses `aiogoecharger` 0.1.0 from PyPI.

> **Question before review:** do you want this change at all? It replaces `goecharger` with a new library, [`aiogoecharger`](https://github.com/vistalba/aiogoecharger) ([PyPI](https://pypi.org/project/aiogoecharger/), MIT, 100 % test coverage, published with Trusted Publishing). It is the base for the API v2: temperatures with firmware 60.x, detection of 11/22 kW, later phase switching. Possible ways:
> 1. **The library stays with me.** I maintain and release it; you only review the integration.
> 2. **You become a co-maintainer** of the repository and of the PyPI project, so either of us can release.
> 3. **You take it over:** I transfer the repository to you and make you owner on PyPI (you would then add your own trusted publisher). Then it is maintained like `goecharger` today.
> 4. **No new library:** keep `goecharger` and only fix it further. The API v2 would then not come to this integration.
>
> Just tell me which way you prefer before you spend time on the review.

## Problem

`goecharger` is synchronous: every request to the charger runs in an executor thread (quality scale rule *async-dependency*, Platinum). The library is not developed further, and it only knows the API v1 (#60, #49, #40 need more).

## Change

- `goecharger` → `aiogoecharger` 0.1.0 (https://github.com/vistalba/aiogoecharger), which uses the HTTP session of Home Assistant.
- Still the local HTTP API v1, with the same requests as before. API v2 follows in a separate PR.
- `status.py` turns the status of `aiogoecharger` into the values of the sensors: same keys, texts, units and rounding as before.
- Diagnostics read the raw status through the library, also for a charger that is not set up (#155); the recorded writes show the new method names (`async_set_current(10)`).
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
- 241 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
