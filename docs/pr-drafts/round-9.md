# Runde 9 – Seriennummer, runtime_data, übersetzte Fehler (Integration)

Alle drei bauen auf #140 auf (enthalten dessen 3 Commits). Untereinander unabhängig und konfliktfrei; zusammen 88 Tests grün auf HA 2025.11 und 2026.10.
Als **Draft** eröffnen; nach dem Merge von #140 rebase ich, dann «Ready for review».

Direktlinks:
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/device-serial-number?expand=1`
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:refactor/runtime-data?expand=1`
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/exception-translations?expand=1`

---

## PR 20 – `feat/device-serial-number`

**Titel:** `feat: show the serial number on the device page`

```markdown
> Depends on #140 (minimum Home Assistant version) – this PR contains its commits. Only the last commit is new. I will rebase once #140 is merged.

## Change

The device page shows the charger's serial number (`serial_number` in the device info, available since the minimum version set in #140).

## Compatibility

Only adds information to the device. No changes to entities.

## Testing

`tests/test_device.py` checks the serial number (anonymized as `000000` in the recorded fixture). Fails without the change.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 21 – `refactor/runtime-data`

**Titel:** `refactor: keep the coordinator in the config entry`

```markdown
> Depends on #140 (minimum Home Assistant version) – this PR contains its commits. Only the last two commits are new. I will rebase once #140 is merged.

## Problem

- Chargers set up in the UI keep their coordinator and library client in `hass.data`, and `async_unload_entry` has to remove them by hand. Home Assistant recommends `config_entry.runtime_data` (quality scale rule `runtime-data`).
- The coordinator gets its config entry from a context variable. Home Assistant asks integrations to pass it explicitly (it will be required for core integrations from 2026.8).

## Change

Two commits:

1. **refactor: keep the coordinator in the config entry (runtime_data)**
   - Typed `GoeChargerConfigEntry = ConfigEntry[GoeChargerCoordinator]`; the coordinator is stored in `runtime_data` and removed by Home Assistant on unload.
   - Chargers from `configuration.yaml` stay in `hass.data` (they have no config entry).
   - `async_get_coordinators()` returns the coordinators of all chargers (YAML and UI) by name; the services use it. The separate `hass.data[DOMAIN]["api"]` dictionary is gone, the library client is `coordinator.api`.
2. **refactor: pass the config entry to the data update coordinator** – `config_entry=entry` for UI chargers, `None` for YAML chargers.

## Compatibility

No changes to entities, services or configuration. Services without `charger_name` still update all chargers, from YAML and from the UI.

## Testing

- Existing tests adapted to `runtime_data`.
- New: a service call without charger name updates a YAML charger and a UI charger.
- The coordinator of a UI charger has its config entry, a YAML charger's has none.
- Both commits pass all tests on Home Assistant 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 22 – `feat/exception-translations`

**Titel:** `feat: translate error messages`

```markdown
> Depends on #140 (minimum Home Assistant version) – this PR contains its commits. Only the last commit is new. I will rebase once #140 is merged.

## Problem

The error messages of the services (unknown charger, invalid value, charger not reachable) and of the status update are fixed English strings. Home Assistant shows translated messages when exceptions use translation keys (quality scale rule `exception-translations`).

## Change

- Services: `ServiceValidationError` / `HomeAssistantError` with `translation_domain`, `translation_key` and `translation_placeholders` for: invalid value, entity not found, invalid entity state, charger not found, update failed.
- Status update: `UpdateFailed` with translation keys for communication errors and missing status.
- English and German texts in `translations/en.json` and `translations/de.json` (`exceptions` section). The English texts are the same as the current messages.

## Compatibility

Same messages in English; German users see German messages. No other changes.

## Testing

- Existing tests check the messages and still pass unchanged.
- `tests/test_services.py` checks translation domain and key of an error.
- New `tests/test_translations.py`: every `translation_key` used in the code has an English text, and the German texts have the same keys and placeholders.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
