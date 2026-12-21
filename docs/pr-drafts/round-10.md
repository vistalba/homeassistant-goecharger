# Runde 10 – Number- und Select-Entitäten (Integration)

Basiert auf main `54651b7` (#142 gemergt), 2 Commits. Konfliktfrei zu #143; zusammen 125 Tests grün auf HA 2025.11 und 2026.10.
Falls #143 vorher gemergt ist, stelle ich die neue Fehlermeldung beim Rebase auf dessen Übersetzung um.

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/number-select-entities?expand=1`

---

## PR 23 – `feat/number-select-entities`

**Titel:** `feat: add number and select entities for the charger settings`

```markdown
## Problem

Max current, absolute max current, charge limit and cable lock mode can only be changed with services. To change them on a dashboard, users need helpers and four automations (see the example in the README), and several issues ask for a simpler way (#32, #57, #59).

## Change

**1. Number and select entities** for each charger (UI and YAML):

| Entity | Type | Writes | Range |
|---|---|---|---|
| `number.goecharger_<name>_max_current` | number (slider) | `amx` (temporary, no flash write – same as `set_max_current`) | 6 A up to the lowest of: absolute max current, cable coding (`cbl`), 16 A with the 16 A adapter, highest current of the charger |
| `number.goecharger_<name>_absolute_max_current` | number, configuration | `ama` | 6 A up to the highest current of the charger |
| `number.goecharger_<name>_charge_limit` | number | `dwo` | 0–100 kWh in 0.1 kWh steps, 0 = no limit |
| `select.goecharger_<name>_cable_lock_mode` | select, configuration | `ust` | locked while a car is connected / unlock when charging is finished / always locked |

- The values shown come from the charger's status, like the existing sensors.
- The select options are translated (English, German).
- Writes are listed in the diagnostics (`last_writes`), like the services.
- A connection error is reported to the caller (`HomeAssistantError`).
- Values above the limit are rejected by Home Assistant before anything is sent to the charger.

**2. Highest current of the charger (16 A / 32 A)**

API v1 does not report whether a charger is an 11 kW (16 A) or a 22 kW (32 A) model, and guessing it from the current settings is not reliable. So it is a setting:
- new field when adding a charger: *16 A (11 kW)* or *32 A (22 kW)*, default 32 A
- new **Reconfigure** step to change it later, together with the address, poll interval and correction factor (not the name, it is part of the entity IDs). It checks the charger and refuses a different charger (other serial number).

README: new "Settings" section with the entities and the 16/32 A setting. The example with `input_number`/`input_select` helpers and four automations is replaced by the new entities in the card example.

## Compatibility

Only adds entities and an optional setting.
- Existing entries and chargers from `configuration.yaml` keep 32 A, as today.
- The services, sensors and the switch are unchanged (the services still accept 6–32 A), existing automations and dashboards keep working.

Known limitation, same as the `set_max_current` service: on hardware v2 with firmware 042 the charger may not report the temporary max current in its status (#84), so the max current entity can show the previous value there.

## Testing

- `tests/test_number_select.py`: values and limits from recorded charger data; limits for cable coding, adapter and the 16/32 A setting; values above the limit are rejected without a write; each number and select option writes the expected parameter (`amx`, `ama`, `dwo`, `ust`); entity categories and unique IDs; connection error; chargers from `configuration.yaml`; texts for all select options in English and German
- `tests/test_config_flow.py`: 16/32 A setting when adding a charger; reconfigure (new address and settings, reload, current values in the form, cannot connect, other charger, entries without unique ID)

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
