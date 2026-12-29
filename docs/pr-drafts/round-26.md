# Runde 26 – pytest-homeassistant (HA 2026.11+) und Folgen

Basis: upstream `main` `2ff9fd4`.

| Nr. | Repo | Branch | Baut auf | Commits |
|---|---|---|---|---|
| 77 | Integration | `chore/pytest-homeassistant` | `main` `2ff9fd4` | `2ef9ad0` DeviceInfo, `861315f` Testpaket, `177f307` E2E-Alter, `2d0381c` E2E im venv |
| 78 | Integration | `fix/repair-menu-step-id` | PR 77 (`2d0381c`) | `fcb0b62` |

Tests:
- 395 Tests (PR 78: 396) auf HA 2026.6.0 (altes Paket) und 2026.12.4 (pytest-homeassistant), mypy grün auf 2026.12.4.
- E2E auf 2026.12.4 komplett grün. HA-Log: nach PR 78 nur die erwartete PV-Warnung.

Vorgehen:
1. PR 77 eröffnen und mergen (Squash).
2. PR 78 nach dem Merge von PR 77 auf `main` rebasen (ich mache das), dann eröffnen.

Direktlinks:
- PR 77: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/pytest-homeassistant
- PR 78 (erst nach PR 77): https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/repair-menu-step-id

---

## PR 77 – `chore/pytest-homeassistant`

**Titel:** `chore: test with pytest-homeassistant on the latest Home Assistant`

```markdown
## Problem

`requirements_test.txt` installs the newest `pytest-homeassistant-custom-component`, but that package stopped at Home Assistant 2026.10.4. Since 2026.11 the test package is [`pytest-homeassistant`](https://pypi.org/project/pytest-homeassistant/) (module `pytest_homeassistant`). So the tests, mypy and the end-to-end test "against the latest Home Assistant" ran on 2026.10.4, not on 2026.12.

With 2026.12, mypy finds one error: `DeviceInfo` is a dataclass now, and the entity assigns a plain dict.

## Change

- `requirements_test.txt`: `pytest-homeassistant`. `requirements_test_min.txt` keeps `pytest-homeassistant-custom-component` for Home Assistant 2026.6 (the new package starts with 2026.11; both must not be installed together).
- `tests/ha_test.py` imports `MockConfigEntry`, `async_fire_time_changed` and `get_diagnostics_for_config_entry` from the installed package. The tests import them from there; no other change of the tests.
- `pytest.ini`: `-p no:respx`, as required by `pytest-homeassistant` (Home Assistant installs its httpx alias before respx is imported).
- E2E workflow: Home Assistant is installed in a virtual environment. Since 2026.12 it does not start outside one ("Home Assistant must be run in a Python virtual environment or a container."), so the end-to-end test never started on the latest version.
- E2E: the simulator reports the real age of the PV data. Its `rbt` runs faster than real time, so the check "age at most 10 s" depended on the timing and failed on the CI.
- `entity.py`: the device info is built with `DeviceInfo(...)`, which is a TypedDict before 2026.12 and a dataclass since. The device stays the same.

## Compatibility

No change for users: the device info has the same values. Test setup only otherwise.

## Testing

- 395 tests on Home Assistant 2026.6.0 (old package) and 2026.12.4 (new package).
- mypy clean on 2026.12.4.
- End-to-end test on 2026.12.4: all steps passed.
```

---

## PR 78 – `fix/repair-menu-step-id`

**Titel:** `fix: the repair menu passes its step`

```markdown
## Problem

With Home Assistant 2026.12 the log shows:

> Detected that custom integration 'goecharger' calls async_show_menu without passing a step_id at custom_components/goecharger/repairs.py, line 29 [...] This will stop working in Home Assistant 2027.5.0

The repair "choose the API of the charger" would break with 2027.5.

## Change

`async_show_menu(step_id="init", ...)` in the repair flow.

## Compatibility

No change for users: the menu and its texts stay the same. `step_id` is accepted by all supported versions.

## Testing

- New test: the repair menu logs no warning about a missing `step_id`. It fails without the fix on Home Assistant 2026.12.4.
- 396 tests on 2026.6.0 and 2026.12.4, mypy clean.
- End-to-end test on 2026.12.4: all steps passed; the warning is gone from the log.
```
