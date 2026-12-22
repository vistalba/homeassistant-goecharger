# Round 12

## 30 – `feat/disabled-by-default`

**Title:** Disable rarely needed diagnostic sensors by default

**Description:**

```markdown
## Summary
Quality scale rule `entity-disabled-by-default`: for **new** chargers, these sensors are created disabled:
- phases before and after the contactor (`pre_contactor_l1` … `post_contactor_l3`)
- single temperatures `charger_temp0` … `charger_temp3` (`charger_temp` stays enabled)
- `firmware`, `serial_number` (both also shown in the device info)
- `wifi_ssid`, `wifi_enabled`, `timezone_offset`, `timezone_dst_offset`

They can be enabled on the device page. The README says so.

## No breaking change
Home Assistant only uses the default when an entity is created. Entities that already exist (UI or imported from `configuration.yaml`) keep their state – covered by `test_existing_entities_stay_enabled`.

## Tests
- `test_disabled_by_default`: the listed sensors are disabled and have no state, the others stay enabled
- `test_existing_entities_stay_enabled`: registry entries from before stay enabled
- New fixture `entity_registry_enabled_by_default` (as in HA core) for tests that read disabled sensors
- 198 tests pass on HA 2025.11 and 2026.10

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
