# Runde 5 – Coordinator & Statistik (Integration)

Reihenfolge: PR 12 zuerst. PR 13 baut darauf auf (enthält den Commit von PR 12) – erst nach dem Merge von PR 12 eröffnen, dann rebase ich.

---

## PR 12 – `refactor/per-entry-coordinator`

**Titel:** `refactor: one data update coordinator per charger`

```markdown
## Problem

All chargers share one `DataUpdateCoordinator`. This causes several issues:

- When a charger cannot be reached, its entities keep showing the last values forever instead of becoming unavailable (#42).
- "Unable to fetch state for Charger …" is logged as an error on every update (every 20 seconds) while a charger is offline (#39, #41).
- A read timeout or an invalid response raises an exception in the update and is logged with a traceback (#106).
- The scan interval entered in the config flow is stored but never used.
- One slow charger delays the updates of all other chargers.

## Change

- New `coordinator.py` with `GoeChargerCoordinator`: one coordinator per charger, for config entries and YAML.
- Connection errors, timeouts and invalid responses raise `UpdateFailed`. Home Assistant marks the entities as unavailable, logs the problem once and logs once when the charger is back.
- Config entries call `async_config_entry_first_refresh()`. If the charger is not reachable at startup, Home Assistant retries the setup in the background (`ConfigEntryNotReady`).
- The scan interval of the config entry is used (minimum 10 seconds, default 20 seconds, as for YAML).
- Services refresh only the affected charger.

## Compatibility

No changes to entity IDs, unique IDs, devices, services or the YAML/config entry options. The library is unchanged.

Visible differences, all intended:
- An unreachable charger shows "unavailable" instead of stale values.
- Config entries use the scan interval the user configured (before: always 20 seconds).

## Testing

- `tests/test_unavailable.py`: setup retry when the charger is unreachable; entities become unavailable on connection error, read timeout and invalid JSON and recover afterwards; the error is logged only once.
- `tests/test_coordinator.py`: scan interval from the config entry (including minimum and invalid values); an unreachable charger does not affect another charger.
- The new tests fail on `main`, all 30 tests pass with this change.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 13 – `feat/sensor-state-classes`

**Titel:** `feat: add state class to measurement sensors`

```markdown
## Problem

Only the energy sensors have a state class. Voltage, current, power, power factor and temperature have none, so Home Assistant records no long-term statistics for them: history is lost after the recorder's retention period (10 days by default) and they cannot be used in statistics cards.

## Change

State class `measurement` for:
- `u_l1`–`u_l3`, `u_n` (voltage)
- `i_l1`–`i_l3` (current)
- `p_l1`–`p_l3`, `p_n`, `p_all` (power)
- `lf_l1`–`lf_l3`, `lf_n` (power factor)
- `charger_temp`, `charger_temp0`–`charger_temp3`

Settings (`charger_max_current`, …) and text sensors are unchanged.

This complements #114 (device classes and units) and does not conflict with it.

## Compatibility

Only adds statistics. No changes to entity IDs, states or units.

## Testing

`tests/test_sensor.py` checks the state class of each type of sensor with recorded charging data, and that the measurement values are numeric.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
