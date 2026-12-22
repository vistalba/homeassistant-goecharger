# Runde 12 – Gold: entity-disabled-by-default (PR 30)

Basis: Upstream-`main` `8635ffe` (#150, Release 0.30.0). Ein Commit.

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 30 | `feat/disabled-by-default` | `main` | `e3f0f69` |

Tests: 198 grün auf HA 2025.11 und 2026.10.

✅ Gemergt als #151.

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/disabled-by-default?expand=1`

---

## PR 30 – `feat/disabled-by-default`

**Titel:** `feat: disable rarely needed diagnostic sensors by default`

```markdown
## Problem

Every charger creates many technical sensors that most users never look at (quality scale rule *entity-disabled-by-default*, Gold). They fill the device page and the recorder.

## Change

For **new** chargers, these sensors are created disabled:
- phases before and after the contactor (`pre_contactor_l1` … `post_contactor_l3`)
- single temperatures `charger_temp0` … `charger_temp3` (`charger_temp` stays enabled)
- `firmware`, `serial_number` (both also shown in the device info)
- `wifi_ssid`, `wifi_enabled`, `timezone_offset`, `timezone_dst_offset`

They can be enabled on the device page. The README says so.

## Compatibility

Home Assistant only uses the default when an entity is created. Entities that already exist (set up in the UI or imported from `configuration.yaml`) keep their state.

## Testing

- `test_disabled_by_default`: the listed sensors are disabled and have no state, the others stay enabled.
- `test_existing_entities_stay_enabled`: registry entries from before stay enabled.
- New fixture `entity_registry_enabled_by_default` (as in HA core) for the tests that read disabled sensors.
- 198 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
