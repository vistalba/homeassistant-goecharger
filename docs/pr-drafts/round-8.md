# Runde 8 – Mindestversion Home Assistant + Tests

Vor #138 und #139 mergen lassen. Danach rebase ich beide (sie brauchen den Test-Fix für HA latest; #139 nutzt `EntityCategory` aus `homeassistant.const` ohne Fallback).

Direktlink:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/raise-minimum-ha-version?expand=1`

---

## PR 19 – `chore/raise-minimum-ha-version`

**Titel:** `chore: raise minimum Home Assistant version to 2025.11 and test it`

```markdown
## Problem

- `hacs.json` declares Home Assistant 2022.11 as minimum version. That version is four years old and no longer receives security fixes, and the integration does not work with it anymore: e.g. the config flow uses `add_suggested_values_to_schema` and the services use `ServiceValidationError` (2023.11).
- The tests only run against Home Assistant 2026.2 (pinned). Neither the declared minimum nor current releases are tested. On Home Assistant 2026.10, `tests/test_device.py` fails because `device_registry.async_get_device` is no longer allowed.

## Change

- `hacs.json`: minimum version 2022.11.0 → **2025.11.0** (one year).
- The test workflow runs two jobs:
  - **Home Assistant 2025.11 (minimum)**, Python 3.13: new `requirements_test_min.txt` with `pytest-homeassistant-custom-component==0.13.294`
  - **Home Assistant latest**, Python 3.14: `requirements_test.txt` without version pin, so the newest test package is used (Home Assistant 2026.3 and newer require Python 3.14)
- Dependencies are installed with the `package_constraints.txt` of the installed Home Assistant release, so the tests use the same library versions as Home Assistant (without it, e.g. a too new `habluetooth` breaks the test setup).
- `tests/test_device.py` finds the device through the entity registry instead of `async_get_device`.
- Removes the import fallback for `ServiceValidationError`.

When the minimum version is raised in the future, `hacs.json`, `requirements_test_min.txt` and the job name are changed together.

`requirements_test_min.txt` also pins `pycares<5`: aiodns of Home Assistant 2025.11 does not work with pycares 5, and the constraints of that release do not pin it.

## Compatibility

Users on Home Assistant older than 2025.11 keep their installed version of the integration; HACS only stops offering updates to them. Nothing changes for anyone else.

## Testing

Both jobs simulated from scratch: all tests pass on Home Assistant 2025.11.0 (Python 3.13) and 2026.10.4 (Python 3.14), also together with #138 and #139.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
