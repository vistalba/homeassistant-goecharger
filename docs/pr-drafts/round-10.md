# Runde 10 – Number- und Select-Entitäten (Integration)

Baut auf #142 (runtime_data) und damit auf #140 auf. Konfliktfrei zu #141 und #143; alles zusammen 122 Tests grün auf HA 2025.11 und 2026.10.
Als **Draft** eröffnen; nach dem Merge von #140 und #142 rebase ich. Falls #143 vorher gemergt ist, stelle ich die neue Fehlermeldung beim Rebase auf dessen Übersetzung um.

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/number-select-entities?expand=1`

---

## PR 23 – `feat/number-select-entities`

**Titel:** `feat: add number and select entities for the charger settings`

```markdown
> Depends on #142 – this PR contains its two commits. Only the last commit is new. I will rebase once #142 is merged.

## Problem

Max current, absolute max current, charge limit and cable lock mode can only be changed with services. To change them on a dashboard, users need helpers and four automations (see the example in the README), and several issues ask for a simpler way (#32, #57, #59).

## Change

New entities for each charger (UI and YAML):

| Entity | Type | Writes | Range |
|---|---|---|---|
| `number.goecharger_<name>_max_current` | number (slider) | `amx` (temporary, no flash write – same as `set_max_current`) | 6 A up to the lowest of: absolute max current, cable coding (`cbl`), 16 A with the 16 A adapter |
| `number.goecharger_<name>_absolute_max_current` | number, configuration | `ama` | 6–16 A; 6–32 A if the charger already reports more than 16 A |
| `number.goecharger_<name>_charge_limit` | number | `dwo` | 0–100 kWh in 0.1 kWh steps, 0 = no limit |
| `select.goecharger_<name>_cable_lock_mode` | select, configuration | `ust` | locked while a car is connected / unlock when charging is finished / always locked |

- The values shown come from the charger's status, like the existing sensors.
- The select options are translated (English, German).
- Writes are listed in the diagnostics (`last_writes`), like the services.
- A connection error is reported to the caller (`HomeAssistantError`).

### Current limits

The entities should not offer currents a charger does not support (e.g. 17–32 A on an 11 kW model). API v1 does not report whether a charger is an 11 kW (16 A) or a 22 kW (32 A) model, so:

- **Absolute max current:** up to 16 A. Up to 32 A only if the charger already reports an absolute max current above 16 A, which only a 22 kW model can. A 22 kW charger that is currently set to 16 A or less can be raised above 16 A once with the existing `set_absolute_max_current` service (unchanged, still 6–32 A).
- **Max current:** up to the absolute max current, the current coding of the connected cable and 16 A when the 16 A adapter is connected, whichever is lowest.

Values above the limit are rejected by Home Assistant before anything is sent to the charger.

## Compatibility

Only adds entities. The services, sensors and the switch are unchanged, existing automations and dashboards keep working.

Known limitation, same as the `set_max_current` service: on hardware v2 with firmware 042 the charger may not report the temporary max current in its status (#84), so the max current entity can show the previous value there.

## Testing

`tests/test_number_select.py`:
- values and limits from recorded charger data
- current limits for 16 A and 32 A chargers, cable coding and adapter; values above the limit are rejected without a write
- each number and each select option writes the expected parameter (`amx`, `ama`, `dwo`, `ust`)
- entity categories and unique IDs
- connection error
- chargers from `configuration.yaml`
- texts for all select options in English and German

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
