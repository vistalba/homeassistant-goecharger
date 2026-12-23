# Runde 25 – PV-Überschuss mit Daten aus Home Assistant (ids, Beta)

Basis: Library `main` `ad8aedb` (v0.2.2), Integration upstream `main` `6677646`.

| Nr. | Repo | Branch | Baut auf | Commits |
|---|---|---|---|---|
| 72 | Library | `feat/pv-data` | `main` `ad8aedb` | `6a92c54` Feature, `25a07e0` Version 0.3.0 |
| 73 | Integration | `feat/pv-surplus-data` | `main` `6677646` | `d4e989d` Feature, `05d8f20` E2E, `9e3fc06` Warnbox |
| 74 | Integration | `fix/fixtures-hardware-v4` | `main` `6677646` | `27751e8` (1 Commit) |

Tests:
- Library: 224 Tests, Abdeckung 100 %, mypy und ruff grün.
- Integration: 394 Tests auf HA 2026.6.0 und 2026.10.4 (lokal mit der Library von `feat/pv-data`), mypy grün; `pv_data.py` 100 %.
- E2E lokal auf 2026.6.0 und 2026.10.4 komplett grün (neuer Schritt «PV data», 34 Checks: Options-Flow über die REST-API, W/kW, zwei Netzsensoren, Batterie invertiert, Sensor ohne Wert, Vorzeichen-Hinweis, Senden alle 5 s, Netzsensor unavailable und zurück, Diagnosesensoren, Ausschalten). HA-Log: nur die erwartete Warnung «grid unknown» (einmal) und «sent again».
- Hardware: Verhalten von `ids` vorab mit curl getestet (Laden mit 6 A, Stopp ~10 s nach dem letzten Senden). Integration selbst noch nicht auf Hardware getestet.

Vorgehen:
1. PR 72 (Library) eröffnen und mergen.
2. Release v0.3.0 erstellen → PyPI.
3. PR 73 (Integration) eröffnen (CI braucht 0.3.0 von PyPI).
4. Hardware-Test vor dem Merge von PR 73: evcc pausieren, `docs/ids-test/goe_settings.py backup`, Option einschalten, eco + PV-Überschuss, danach `restore`.
5. Nach dem Release: Kommentar in #40 (Entwurf in Runde 24, um den Hinweis auf die Beta ergänzen).

Direktlinks:
- PR 72: https://github.com/vistalba/aiogoecharger/compare/main...feat/pv-data
- PR 73: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/pv-surplus-data
- PR 74: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/fixtures-hardware-v4

PR 74 ist unabhängig und kann jederzeit eröffnet werden (369 Tests grün).

---

## PR 72 – Library `feat/pv-data`

**Titel:** `feat: send PV surplus data to the charger (ids)`

```markdown
## Problem

In eco mode with PV surplus, the charger needs the power at the grid connection. Without a go-e Controller or a supported inverter, it can get it through the API v2 key `ids`, but the library had no setter for it and did not read back what the charger received.

## Change

- `async_set_pv_data(grid, pv=None, battery=None)` (API v2): sends `{"pGrid", "pPv", "pAkku"}` in W. Grid from the grid positive, battery discharging positive. Values that are not finite are refused; PV and battery are left out if `None`.
- New `ChargerStatus` fields (API v2): `pv_data_grid`, `pv_data_pv`, `pv_data_battery`, `pv_data_source`, `pv_data_age` (s, from `rbt` − `inva`) and `pv_average_grid`, `pv_average_pv`, `pv_average_battery`.
- Fake charger: `ids` is writable and read back.
- README: new setter and fields.
- Version 0.3.0 (new feature).

## Compatibility

Additive only: new method and new optional fields (`None` with the API v1 or without data). Nothing existing changes.

## Testing

- 224 tests, coverage 100 %, mypy and ruff clean.
- Checked on a charger (hardware v4, firmware 60.6) with curl: the values are read back as `pgrid`/`ppv`/`pakku`, `dsrc` is `custom`, they expire after about 10 s, and each send replaces all three values.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 73 – Integration `feat/pv-surplus-data`

**Titel:** `feat: PV surplus with data from Home Assistant sensors (beta)`

```markdown
## Problem

The charger can charge with PV surplus by itself (eco mode, PV surplus), but only if it knows the power at the grid connection, usually from a go-e Controller or a supported inverter. Many users already have this power as a sensor in Home Assistant, e.g. from a smart meter, and today need their own automation that changes the current (#40).

## Change

New option (API v2 only, marked beta): **Send PV data from Home Assistant**.

- Options flow: switch on, then choose how grid and battery are measured: one sensor with a sign (can be inverted) or two positive sensors (from/to the grid, charging/discharging). PV is optional, the battery can be left out. Only power sensors are offered; W, kW etc. are converted to W.
- Each chosen sensor needs a value at the moment. The last step shows the values as the charger gets them and the house consumption that follows; a negative house consumption shows a hint (a sign is probably wrong). Saving is still possible.
- Home Assistant sends the values every 5 s (`ids`, aiogoecharger 0.3.0). Without a grid value nothing is sent, so the charger stops PV charging after about 10 s; this is logged once, and again when it works. A missing PV or battery value is left out.
- Diagnostic sensors with what the charger received: `pv_data_grid`, `pv_data_pv`, `pv_data_battery` (W), `pv_data_age` (s). They exist only while the option is on.
- Diagnostics: the chosen settings, the last values sent and the last problem. The sends are not added to `last_writes`.
- README: new section with a caution box (beta, not together with a go-e Controller or evcc, feedback with diagnostics), setup, sensor group helper for several PV systems or batteries, and how it works.
- E2E: the simulator keeps `ids` for 10 s; new step for the whole flow in a real Home Assistant.

## Compatibility

- Off by default: nothing changes for existing setups.
- With the API v1 the option is not shown and not stored; settings from the API v2 do nothing after a switch to the API v1.
- Requires aiogoecharger 0.3.0.

## Testing

- 394 tests on HA 2026.6.0 and 2026.10.4, mypy clean; `pv_data.py` 100 % covered.
- E2E on HA 2026.6.0 and 2026.10.4: all steps passed, including the new "PV data" step (34 checks). Home Assistant log: only the expected warning while the grid sensor was unavailable.
- Charger behaviour with `ids` checked on hardware v4, firmware 60.6 with curl: charged with 6 A from PV surplus and stopped about 10 s after the last send.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 74 – Integration `fix/fixtures-hardware-v4`

**Titel:** `fix: the recorded charger data is from hardware v4`

```markdown
## Problem

The API v1 fixtures in `tests/fixtures/` were recorded on a hardware v4 charger, but their names, `_meta.hardware` and the README say hardware v3. The README therefore claims tests with hardware v3 that never happened.

## Change

- Renamed `status_v3_fw60.6_*.json` to `status_v4_fw60.6_*.json` and set `_meta.hardware` to `v4`; `tests/const.py` and `tests/fixtures/README.md` follow.
- README: "Tested with real data of hardware v4 / firmware 60.6"; the missing temperatures with firmware 60.x via the API v1 are marked as checked with hardware v4.

## Compatibility

Tests and docs only; no change to the integration.

## Testing

369 tests pass.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 75 – Integration `fix/card-sensor-no-unit`

Basis: upstream `main` `2cdff67`, Commit `1206c37`. Tests: 395 auf 2026.6.0 und 2026.10.4, mypy grün. Der neue Testfall schlägt ohne den Fix fehl.

Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/card-sensor-no-unit

**Titel:** `fix: card sensor without a unit, shown as a timeline`

```markdown
## Problem

`sensor.goecharger_<name>_unlocked_by_card` has the unit "Card ID". With a unit, Home Assistant treats the card number as a measurement and draws a line graph in the history (e.g. a ramp from 0 to 1 with an axis "Card ID", values like 0.4). The number is an index, not a quantity.

## Change

The sensor has no unit any more. The history shows it as a timeline: which card was used when.

## Compatibility

- The state is unchanged (`0`, `1`, …); automations and templates on the state keep working.
- Only the attribute `unit_of_measurement` is gone. The sensor has no state class, so there are no long-term statistics to migrate and no repair is shown.

## Testing

- New test case: no device class and no unit, state unchanged; it fails without the fix.
- 395 tests on HA 2026.6.0 and 2026.10.4, mypy clean.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 76 – Integration `docs/readme-pv-data-details`

Basis: upstream `main` `b16dbd6` (0.33.4), Commit `45512e1`. Nur README.

Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:docs/readme-pv-data-details

**Titel:** `docs: README: PV data from Home Assistant in the related entities and the diagnostics`

```markdown
## Problem

After #190 some parts of the README did not mention PV data from Home Assistant, and a hardware test showed a missing step:
- `use_pv_surplus` and the energy by source named only a go-e Controller or an inverter as the source of the PV data.
- The PV data setup did not say that force charging must be `neutral`; with `off` the charger does not charge.
- The diagnostics section did not list `entry`, `options` and `pv_data`, and named only `/status` for the raw response (API v2: `/api/status`).
- `unlocked_by_card` did not say that `0` means no card.

## Change

README only: the points above.

## Compatibility

Docs only.

## Testing

Checked against the code (diagnostics keys, `unlocked_by_card` is `0` without a card) and the diagnostics of a hardware v4 charger.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
