# Runde 13 – Library-Update goecharger 0.2.x (PR 31)

Basis: Upstream-`main` `f59d2c3` (#151). Ein Commit.

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 31 | `chore/goecharger-0.2.0` | `main` | `c634c7f` |

Tests: 198 grün auf HA 2025.11 und 2026.10, getestet mit goecharger 0.2.0 aus dem Git-Tag.

**Vorgehen:** Erst eröffnen, wenn die Library auf PyPI ist. goecharger 0.2.0 ist nur getaggt, auf PyPI fehlt es (dort 0.1.0). Ohne PyPI-Release schlägt die CI fehl und HA kann die Abhängigkeit nicht installieren.
- Zuerst Library-PR L4 (`fix/null-temperature-values`, siehe [`library.md`](library.md)) eröffnen; er bittet um ein Release auf PyPI.
- Kommt das Release als 0.2.1 (mit L4), ändere ich vorher den Pin auf `goecharger==0.2.1` und ergänze im Text «Fixes #60».

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/goecharger-0.2.0?expand=1`

---

## PR 31 – `chore/goecharger-0.2.0`

**Titel:** `chore: update goecharger to 0.2.0`

```markdown
## Problem

With firmware 60.x (hardware v3/v4), goecharger 0.0.16:
- cuts off voltage, current, power and power factor to whole numbers (234 V instead of 234.36 V)
- reports 0 °C for the temperatures, because the charger sends none via the API v1

## Change

- `goecharger` 0.0.16 → 0.2.0, which contains cathiele/goecharger#20 (decimals) and #21 (missing temperatures are unknown).
- README: missing temperatures with firmware 60.x under "Known limitations".

## Compatibility

Entity IDs, units and state classes stay the same. Values are more precise; a temperature that was a wrong 0 °C is now unknown.

## Testing

- `test_charging_single_phase` checks the decimals and the unknown temperature with the recorded firmware 60.6 data.
- `test_state_class` expects `unknown` for `charger_temp` with this firmware.
- 198 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
