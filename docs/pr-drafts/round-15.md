# Runde 15 – Dezimalstellen der Sensoren (PR 33)

Basis: Upstream-`main` `f59d2c3` (#151). Ein Commit, unabhängig von PR 31 und 32.

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 33 | `fix/sensor-display-precision` | `main` | `a6c8049` |

Tests: 208 grün mit den Pins von `main` (HA 2026.2, goecharger 0.0.16), dazu im Test-Branch mit aiogoecharger 247 grün auf HA 2025.11 und 2026.10.

**Vorgehen:** Normal eröffnen (kein Draft). Konflikte mit PR 32 sind nicht zu erwarten (andere Stellen in `sensor.py`); falls doch, rebase ich PR 32.

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/sensor-display-precision?expand=1`

---

## PR 33 – `fix/sensor-display-precision`

**Titel:** `fix: show voltages and currents with fitting decimals`

```markdown
## Problem

Home Assistant shows the sensors with its default number of decimals for the unit:
- the current settings (max current, absolute max current, cable max current) are shown with decimals (e.g. `16.00 A`), although the charger only uses whole amperes
- voltages and measured currents do not consistently show the decimals the charger sends (e.g. 234.36 V, 5.85 A)

## Change

Suggested display precision for the sensors:
- 2 decimals: voltages `u_l1`–`u_l3`, `u_n` and measured currents `i_l1`–`i_l3`
- 0 decimals: `charger_max_current`, `charger_absolute_max_current`, `cable_max_current`

## Compatibility

Only the display changes. States, statistics, units and entity IDs stay the same. A display precision the user has set in the entity settings is kept.

## Testing

- `test_display_precision` checks the suggested display precision in the entity registry for each sensor, and that the state is still the value of the charger.
- 208 tests pass.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
