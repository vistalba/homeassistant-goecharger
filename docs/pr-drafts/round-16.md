# Runde 16 – Fixes aus dem End-to-End-Test (PR 34, 35)

Basis: Upstream-`main` `f59d2c3` (#151). Zwei unabhängige Branches mit je einem Commit, beide auch auf `main` reproduziert. Gefunden mit einem echten Home Assistant und einem simulierten Charger (Test-Branch, `e2e/run.sh`).

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 34 | `fix/refresh-after-setting` | `main` | `aa01d36` |
| 35 | `fix/diagnostics-not-loaded` | `main` | `54dfb6b` |

Tests: je alle grün mit den Pins von `main` (HA 2026.2, goecharger 0.0.16): PR 34 202, PR 35 199. Die neuen Tests schlagen ohne den Fix fehl.

**Vorgehen:** Beide normal eröffnen (kein Draft), Reihenfolge egal. Mögliche Konflikte mit PR 32 (aiogoecharger) löse ich mit einem Rebase von PR 32.

Direktlinks:
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/refresh-after-setting?expand=1`
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/diagnostics-not-loaded?expand=1`

---

## PR 34 – `fix/refresh-after-setting`

**Titel:** `fix: show a changed setting at once, also several in a row`

```markdown
## Problem

After a setting is changed (switch, number, select or action), the status is read with a debounced refresh (`async_request_refresh`, 10 s cooldown). The first change is shown at once, but a second change within 10 seconds only about 10 seconds later. Meanwhile the entity shows the old value: e.g. "Allow charging" switched off jumps back to on in the UI and then to off 10 seconds later.

## Change

The status is read right after every setting (`async_refresh`): in the number and select entities, the switch and the actions.

## Compatibility

No change to entities or actions. At most one more status request per changed setting.

## Testing

- `test_status_read_after_each_setting`: three changes in a row via number, select, switch and action; the status is read after each one. Fails before the change (no read after the second change).
- Checked in a real Home Assistant with a simulated charger: every written value is shown at once (before: 9–10 s for the second change).
- 202 tests pass.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 35 – `fix/diagnostics-not-loaded`

**Titel:** `fix: diagnostics of a charger that is not set up`

```markdown
## Problem

Home Assistant offers "Download diagnostics" also for a charger that could not be set up, e.g. because it was offline at the start of Home Assistant. The download then fails with HTTP 500 (`'ConfigEntry' object has no attribute 'runtime_data'`), exactly when the diagnostics are needed.

## Change

Without a running coordinator the diagnostics contain the entry (redacted), its state (`entry_state`, e.g. `setup_retry`) and the answer of the charger or the error. With a running coordinator they also contain `entry_state`; everything else is unchanged.

## Compatibility

No change for chargers that are set up, apart from the new field `entry_state`.

## Testing

- `test_diagnostics_entry_not_loaded`: charger offline at setup, the download works and shows `setup_retry` and the error with the host hidden. Fails before the change with HTTP 500.
- Checked in a real Home Assistant with a simulated charger that is offline at the start.
- 199 tests pass.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
