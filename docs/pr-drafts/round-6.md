# Runde 6 – Config-Flow, Device-Info, Services (Integration)

Alle drei bauen auf #133 auf (enthalten dessen Commit), sind aber untereinander unabhängig und konfliktfrei (zusammen 68 Tests grün).
Als **Draft** eröffnen; nach dem Merge von #133 rebase ich, dann «Ready for review».

Direktlinks:
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/config-flow-validation?expand=1`
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:refactor/base-entity-device-info?expand=1`
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/service-validation?expand=1`

---

## PR 14 – `feat/config-flow-validation`

**Titel:** `feat: check the charger in the config flow`

```markdown
> Depends on #133 – this PR contains its commit. Only the last commit is new. I will rebase once #133 is merged.

## Problem

- The config flow creates an entry for any address, even if no charger answers there. Typos are only noticed later through unavailable entities.
- The same charger can be added twice.
- Two entries with the same name overwrite each other internally (the name is the key for the charger and part of the entity IDs).
- The fields of the setup form have no description.

## Change

- The config flow reads the charger's status before creating the entry. If it cannot be reached, the form is shown again with an error ("Unable to connect to the charger. Check the address and that the local HTTP API (API v1) is enabled.").
- The charger's serial number is used as the entry's unique ID, so the same charger cannot be added twice (`already_configured`).
- A name that is already used by another entry is rejected.
- Existing entries get the serial number as unique ID at startup, unless another entry already uses it. Nothing else changes for them.
- Field descriptions (`data_description`) and error texts in English and German.

## Compatibility

No changes to entity IDs, unique IDs of entities, devices or stored entry data. Existing entries, including duplicates, keep working.

## Testing

`tests/test_config_flow.py`: successful setup with unique ID, connection error / timeout / invalid response (and recovery), already configured charger, duplicate name, unique ID for existing entries, existing duplicate entries keep working. The new tests fail on `main`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 15 – `refactor/base-entity-device-info`

**Titel:** `refactor: base entity with firmware and link in device info`

```markdown
> Depends on #133 – this PR contains its commit. Only the last commit is new. I will rebase once #133 is merged.

## Problem

The device page shows neither the firmware version nor a link to the charger. Sensors and the switch each have their own copy of the device info and availability code.

## Change

- New `entity.py` with `GoeChargerEntity`, the base class of sensors and the switch: device info and availability in one place.
- The device shows the firmware version (`sw_version`) and a link to the charger's web interface (`configuration_url`).

## Compatibility

The device identifier, name, manufacturer and model are unchanged, so existing devices are updated in place. No changes to entities.

The serial number could also be shown on the device page (`serial_number`), but that needs Home Assistant 2023.11 or newer. I left it out until the minimum version is decided (see roadmap issue).

## Testing

`tests/test_device.py`: firmware, link, name and that sensors and the switch belong to the same device. Fails on `main`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 16 – `feat/service-validation`

**Titel:** `feat: report invalid service calls to the caller`

```markdown
> Depends on #133 – this PR contains its commit. Only the last commit is new. I will rebase once #133 is merged.

## Problem

When a service call cannot be executed, the caller does not notice:
- An unknown charger name or an invalid value is only written to the log; the call "succeeds" and nothing happens.
- An entity ID that does not exist raises `AttributeError: 'NoneType' object has no attribute 'state'`.
- The state of a number entity (`"16.0"`) raises `ValueError` for the current settings.
- A charge limit passed as string (`"2.5"`, as shown in the service description) is rejected.
- Connection errors show a raw `requests` exception.

## Change

- Unknown charger, invalid value, missing entity or an entity without a numeric state: `ServiceValidationError` with a clear message. The UI shows it, scripts and automations stop with that message.
- Charger not reachable: `HomeAssistantError` naming the charger.
- Decimal strings are accepted (`"2.5"` for the charge limit, `"16.0"` for currents and cable lock mode).
- The four handlers share the value parsing and the "one or all chargers" logic instead of four copies.

## Compatibility

Valid calls behave exactly as before, including the limits (6–32 A, charge limit ≥ 0) and "no charger name = all chargers".

Calls that did nothing before (unknown charger, invalid value) now return an error instead of only logging it. This is the behaviour Home Assistant expects from actions (quality scale rule `action-exceptions`). An automation with such a call did not work before either; it now shows why.

## Testing

`tests/test_services.py`: all services for one and for all chargers, values as number, string, decimal string and entity state, limits, unknown charger, invalid values, unreachable charger. The new tests fail on `main`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
