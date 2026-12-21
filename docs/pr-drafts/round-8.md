# Runde 8 – Mindestversion Home Assistant

Zuerst eröffnen und mergen lassen. Danach entferne ich die Kompatibilitäts-Fallbacks aus #135, #137 und #139 (Rebase).

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/raise-minimum-ha-version?expand=1`

---

## PR 19 – `chore/raise-minimum-ha-version`

**Titel:** `chore: raise minimum Home Assistant version to 2025.1`

```markdown
## Problem

`hacs.json` declares Home Assistant 2022.11 as minimum version. That version is four years old. Supporting it means compatibility code for APIs that every current Home Assistant version has, e.g. `ServiceValidationError` (2023.11), `EntityCategory` in `homeassistant.const`, `add_suggested_values_to_schema` in config flows or `runtime_data` for config entries (2024.6).

## Change

Minimum version in `hacs.json`: 2022.11.0 → 2025.1.0.

2025.1 is the version that required the fix in v0.26.0 (#102, #103). It provides everything the integration needs for the next steps:
- `ServiceValidationError` and exception translations
- `EntityCategory` in `homeassistant.const`
- `add_suggested_values_to_schema`
- `runtime_data` for config entries
- the config entry parameter of `DataUpdateCoordinator`
- `serial_number` in the device info

Once merged, the compatibility code in #135, #137 and #139 can be removed.

## Compatibility

Users on Home Assistant older than 2025.1 keep their installed version of the integration; HACS only stops offering updates to them. Nothing changes for anyone else.

## Testing

Only `hacs.json` changes; the HACS validation workflow checks it.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
