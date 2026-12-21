# Runde 8 – Mindestversion Home Assistant + Tests

Vor #139 mergen lassen: #139 nutzt `EntityCategory` aus `homeassistant.const` ohne Fallback (erst ab neueren HA-Versionen vorhanden). #138 ist unabhängig.

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/raise-minimum-ha-version?expand=1`

---

## PR 19 – `chore/raise-minimum-ha-version`

**Titel:** `chore: raise minimum Home Assistant version to 2025.11 and test it`

```markdown
## Problem

`hacs.json` declares Home Assistant 2022.11 as minimum version. That version is four years old, and the integration no longer works with it: e.g. the config flow uses `add_suggested_values_to_schema` and the services use `ServiceValidationError` (2023.11). The tests only run against one, current Home Assistant version, so nothing checks the declared minimum.

## Change

- `hacs.json`: minimum version 2022.11.0 → **2025.11.0** (one year).
- The test workflow runs against two versions:
  - **Home Assistant 2025.11.0** (minimum): new `requirements_test_min.txt` with `pytest-homeassistant-custom-component==0.13.294`
  - **Home Assistant 2026.2** (current): `requirements_test.txt` as before
- Removes the import fallback for `ServiceValidationError`.

When the minimum version is raised in the future, `hacs.json` and `requirements_test_min.txt` are changed together.

`requirements_test_min.txt` also pins `pycares<5`: aiodns of Home Assistant 2025.11 does not work with pycares 5, which pip would otherwise install.

## Compatibility

Users on Home Assistant older than 2025.11 keep their installed version of the integration; HACS only stops offering updates to them. Nothing changes for anyone else.

## Testing

All tests pass on Home Assistant 2025.11.0 and 2026.2.3 (also together with #138 and #139).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
