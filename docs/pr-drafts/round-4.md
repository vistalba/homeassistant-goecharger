# PR-Entwürfe – PR 6 bis 11

Stand: #125 gemergt, #126 (Options-Flow) offen. Alle Branches auf Upstream-`main` `edd7a00` rebased, jeder Fix-Branch enthält jetzt einen Regressionstest (scheitert auf `main`, besteht mit dem Fix). Alle Branches zusammen: konfliktfrei, 22 Tests grün.

Reihenfolge (immer max. 2 offen – sobald einer gemergt ist, den nächsten eröffnen):

| Nr. | Branch | Direktlink |
|---|---|---|
| 6 | `fix/unload-platforms` | https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/unload-platforms?expand=1 |
| 7 | `fix/sensor-missing-charger-data` | https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/sensor-missing-charger-data?expand=1 |
| 8 | `fix/coordinator-dict-iteration` | https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/coordinator-dict-iteration?expand=1 |
| 9 | `fix/service-handler-name-errors` | https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/service-handler-name-errors?expand=1 |
| 10 | `fix/cable-lock-mode-string-input` | https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/cable-lock-mode-string-input?expand=1 |
| 11 | `fix/blocking-call-in-setup` | https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/blocking-call-in-setup?expand=1 |

**Wichtig:** Bitte mir nach jedem Merge Bescheid geben – ich bringe dann die übrigen Branches (auch die offenen PRs) auf den neuen `main`, damit die Checks nicht wie bei #125 am alten Stand scheitern.

Jeder Text endet mit:

```
🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

(unten der Kürze halber weggelassen – bitte jeweils anhängen)

---

## PR 6 – `fix/unload-platforms`

**Titel:** `fix: unload sensor and switch platforms when unloading an entry`

```markdown
## Problem

`async_unload_entry` only removes the charger from `hass.data[DOMAIN]["api"]`. Its sensor and switch entities stay loaded. Disabling, reloading or deleting a go-eCharger entry therefore leaves orphaned entities behind, and reloading sets the platforms up a second time.

In addition, `async_setup_entry` schedules the platform setup as two background tasks instead of awaiting it.

## Change

- `async_unload_entry`: unload the platforms with `async_unload_platforms` and drop the charger's cached data.
- `async_setup_entry`: `await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)` for both platforms in one call.

Based on the work of tloetzer in tloetzer/homeassistant-goecharger (credited as co-author).

## Impact for users

Reloading, disabling and deleting an entry now work as expected. Entity IDs and unique IDs are unchanged.

## Testing

New test `tests/test_unload.py`: unload the entry, check that the entities are unavailable and the charger is removed, then set it up again. It fails on `main` (entities stay available after unload) and passes with this change.
```

---

## PR 7 – `fix/sensor-missing-charger-data`

**Titel:** `fix: KeyError when a charger has no data yet`

```markdown
## Problem

Sensors and the switch read `coordinator.data[<charger name>]` directly. If a charger cannot be reached when Home Assistant starts or when it is added, there is no data for it, and every state update raises `KeyError: '<charger name>'` (#92). The entities are not even created.

## Change

Add an `available` property to the sensor and switch entities: they are unavailable until data for their charger exists.

## Impact for users

An unreachable charger now shows up with unavailable entities instead of log errors and missing entities. As soon as it answers, the entities get their values. Nothing changes for reachable chargers; entity IDs and unique IDs are unchanged.

## Testing

New test `tests/test_unavailable.py`: the charger refuses the connection during setup; all entities must exist and be `unavailable`, without `KeyError` in the log. On `main` the entities are missing.

Fixes #92
Refs #39
```

---

## PR 8 – `fix/coordinator-dict-iteration`

**Titel:** `fix: RuntimeError 'dictionary changed size during iteration'`

```markdown
## Problem

`ChargerStateFetcher.fetch_states` iterates over `hass.data[DOMAIN]["api"]` and awaits an executor job for every charger. When a config entry is set up or unloaded during such a refresh (e.g. at startup with several chargers), the dict changes size and the whole update fails with `RuntimeError: dictionary changed size during iteration` (#119, #72).

## Change

Iterate over a snapshot (`list(goeChargers.items())`). 3 lines.

## Impact for users

No more failed updates when chargers are added or removed. No other change.

## Testing

New test `tests/test_coordinator.py`: a second charger is added while the refresh is waiting for the first one. On `main` the update fails with the RuntimeError, with this change it succeeds.

Fixes #119
Fixes #72
```

---

## PR 9 – `fix/service-handler-name-errors`

**Titel:** `fix: NameErrors in error paths of services and sensor setup`

```markdown
## Problem

- All four services log `Charger with name '{chargerName}' not found!` when the given `charger_name` does not exist. `chargerName` is not defined in that scope for chargers set up in the UI, so instead of logging the error the service call fails with `NameError: cannot access free variable 'chargerName'`. With YAML-configured chargers it logs the wrong name.
- `sensor.py` uses the undefined `__LOGGER` (typo) and the deprecated `Logger.warn()` in an error path.

## Change

Log the requested charger name (or the charger of the current loop iteration) instead; fix the typo and use `Logger.warning()`.

## Impact for users

Calling a service with an unknown charger name now logs a clear error instead of failing with a NameError. Behaviour for valid names is unchanged.

## Testing

New test `tests/test_services.py`: each of the four services is called with an unknown charger name; the error must be logged. On `main` all four raise `NameError`.
```

---

## PR 10 – `fix/cable-lock-mode-string-input`

**Titel:** `fix: cable lock mode 1 ignored when passed as string`

```markdown
## Problem

`set_cable_lock_mode` converts string input (e.g. `"1"` from a template or `input_select`) to an int, but the check for mode 1 compares the raw input instead of the converted value. `"1"` therefore sets mode 0 (locked while car connected) instead of 1 (unlock after charging finished), as documented. Integer input is not affected.

## Change

Compare the converted value. 1 line.

## Impact for users

`"1"` now sets mode 1 as documented. All other values behave as before.

## Testing

New test `tests/test_cable_lock_mode.py`: modes 0, 1 and 2 as int and as string; the request sent to the charger must contain `ust=<mode>`. On `main` the string `"1"` sends `ust=0`.
```

---

## PR 11 – `fix/blocking-call-in-setup`

**Titel:** `fix: avoid blocking HTTP request in the event loop`

```markdown
## Problem

When a single charger is configured in YAML with `host` and an empty `serial`, `async_setup` queries the charger with the synchronous, requests-based library directly in the event loop. This blocks Home Assistant for up to the 5 s request timeout and triggers the "Detected blocking call" warning.

## Change

Run the request in the executor (`hass.async_add_executor_job`). Also replace the deprecated `Logger.warn()` in the same function.

## Impact for users

No change in behaviour, only the event loop is no longer blocked.

## Testing

New test `tests/test_yaml.py`: YAML setup with `host` and empty `serial`; the request to the charger must not run inside the event loop. It fails on `main`.
```
