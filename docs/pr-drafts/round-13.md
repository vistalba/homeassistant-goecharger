# Runde 13 – Library-Update goecharger 0.2.1 (PR 31)

Basis: Upstream-`main` `f59d2c3` (#151). Ein Commit.

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 31 | `chore/goecharger-0.2.1` | `main` | `2b0773a` |

Tests: 199 grün auf HA 2025.11 und 2026.10, getestet mit dem Stand von Library-PR L4 (`fix/null-temperature-values`). Der neue Test für #60 schlägt mit 0.2.0 fehl.

**Vorgehen:** Als **Draft** eröffnen. Erst auf «Ready for review» setzen, wenn goecharger 0.2.1 (mit L4, siehe [`library.md`](library.md)) auf PyPI ist. Bis dahin schlägt die CI fehl, weil `goecharger==0.2.1` nicht installiert werden kann. Kommt das Release unter einer anderen Nummer, passe ich den Pin an.

Der alte Branch `chore/goecharger-0.2.0` ist überholt; bitte im Fork löschen: https://github.com/vistalba/homeassistant-goecharger/branches

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/goecharger-0.2.1?expand=1`

---

## PR 31 – `chore/goecharger-0.2.1`

**Titel:** `chore: update goecharger to 0.2.1`

```markdown
> Draft: needs goecharger 0.2.1 on PyPI (cathiele/goecharger: release with the fix for null temperature sensors). Until then the CI fails, because the pinned version cannot be installed.

## Problem

With goecharger 0.0.16:
- voltage, current, power and power factor are cut off to whole numbers with firmware 60.x (234 V instead of 234.36 V)
- the temperatures are 0 °C with firmware 60.x on hardware v3/v4, because the charger sends none via the API v1
- a temperature sensor that sends `null` stops the whole update: "Unexpected error fetching goecharger data", all entities unavailable (#60)

## Change

- `goecharger` 0.0.16 → 0.2.1, which contains cathiele/goecharger#20 (decimals), #21 (missing temperatures are unknown) and the fix for `null` temperature sensors.
- README: missing temperatures with firmware 60.x under "Known limitations".

Fixes #60

## Compatibility

Entity IDs, units and state classes stay the same. Values are more precise; a temperature that was a wrong 0 °C is now unknown.

## Testing

- `test_charging_single_phase` checks the decimals and the unknown temperature with the recorded firmware 60.6 data.
- `test_temperature_sensor_null`: with `tma` `[30.5, null, 31.0, null]` the charger loads, the sensor with `null` is unknown, the others have values.
- `test_state_class` expects `unknown` for `charger_temp` with firmware 60.6.
- 199 tests pass on HA 2025.11 and 2026.10 (with the library from the release branch).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
