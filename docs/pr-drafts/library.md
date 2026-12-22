# PR-Entwürfe – Library `cathiele/goecharger`

Unabhängig von der Integration. Beide gleichzeitig eröffnen (= 2 offen).

Direktlinks:
- https://github.com/cathiele/goecharger/compare/main...vistalba:goecharger:ci/modernize-workflow?expand=1
- https://github.com/cathiele/goecharger/compare/main...vistalba:goecharger:fix/nrg-float-values?expand=1

Hinweis: Damit die Integration vom Fix profitiert, braucht es später ein Library-Release durch den Maintainer und danach einen kleinen PR in der Integration (Versions-Pin). Das ist bei jedem Library-Fix so.

---

## PR L1 – `ci/modernize-workflow`

**Titel**

```
ci: run the test workflow again and test current Python versions
```

**Beschreibung**

```markdown
## Problem

The workflow `Python application` only triggers on `master`, but the default branch is `main`, so the tests never run for pushes or pull requests. It also uses Python 3.8 (end of life) and `actions/checkout@v2` / `actions/setup-python@v1`.

## Change

- Trigger on `main` for pushes and pull requests.
- Test on Python 3.10, 3.11, 3.12 and 3.13.
- `actions/checkout` v2 → v7, `actions/setup-python` v1 → v7.
- `requirements.txt`: `requests` 2.22.0 → 2.31.0. requests 2.22 pulls in urllib3 1.25, which cannot be imported on Python ≥ 3.12, so the tests fail before they start. This is the same line as in dependabot PR #15; both can be merged in any order without conflict, #15 can be closed afterwards.

No library code changes. `setup.py` (unpinned `requests`), `publish.sh` and the release process stay unchanged.

## Testing

`nose2` passes locally on Python 3.10, 3.12 and 3.13 with these requirements.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR L2 – `fix/nrg-float-values`

**Titel**

```
fix: keep decimals of voltage, current, power and power factor values
```

**Beschreibung**

```markdown
## Problem

The values of the `nrg` array are converted with `int()`. Older firmwares send integers there, but newer firmwares send floats for voltages and power factors. Example from a hardware v3 charger with firmware 60.6:

| Value | Charger sends | Library returns today |
|---|---|---|
| Voltage L1 | `234.3600006` | `234` |
| Voltage N | `2.789999962` | `2` |
| Power factor L1 | `94.92147064` | `94` |

So Home Assistant shows truncated voltages and power factors.

## Change

Convert the `nrg` values with `float()` and round to 3 decimals instead of truncating them with `int()`. The scaling stays the same (currents 0.1 A, power 0.1 kW, total power 0.01 kW).

## Compatibility

For integer input (older firmwares) the result is identical to before, including the type: voltages and power factors stay `int`, currents and power stay `float`. I checked this against the old implementation for all integers from 0 to 200 000 and 20 000 random values: no difference.

## Testing

New tests in `tests/test_goecharger_mapper.py`:
- integer input (older firmware): same values and types as before
- float input (firmware 60.6, idle)
- values recorded while charging on hardware v3 / firmware 60.6. They also confirm the existing scaling: 234.36 V × 5.8 A × 0.949 ≈ 1.3 kW, which matches `p_l1` = 1.3 and `p_all` = 1.31.

All existing tests pass unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## L3 – `fix/missing-temperature-values`

**Title:** `fix: report temperatures as unknown when the charger does not send them`

```markdown
## Problem

Firmware 060.x on hardware v3 sends neither `tmp` nor `tma` in the API v1 `/status` response. The mapper falls back to `0` in that case, so Home Assistant shows a charger temperature of 0 °C (and 0.0 °C for `charger_temp0`–`charger_temp3`), which is wrong.

Older firmwares only send `tmp`; for them `charger_temp0`–`charger_temp3` were also reported as `0.0` although no per-sensor values exist.

## Change

- Status without `tmp` and `tma`: `charger_temp` and `charger_temp0`–`charger_temp3` are `None`.
- Status with only `tmp` (old firmware): `charger_temp` unchanged, `charger_temp0`–`charger_temp3` are `None`.
- Status with `tma`: unchanged.
- Empty status (charger not reachable): unchanged (`0` / `0.0`), so the existing tests and the unreachable path behave as before.

In Home Assistant a `None` value is shown as "unknown" instead of a wrong 0 °C.

## Testing

New tests in `tests/test_goecharger_mapper.py` for all four cases. All existing tests pass unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## L4 – `fix/null-temperature-values`

Basis: `cathiele/goecharger` `main` `76723c9` (Version 0.2.0). Ein Commit `fd1461e`.

Direktlink:
`https://github.com/cathiele/goecharger/compare/main...vistalba:goecharger:fix/null-temperature-values?expand=1`

**Title:** `fix: do not fail when a temperature sensor sends null`

```markdown
## Problem

Some chargers send `null` for a single sensor in `tma`, e.g. `[30.5, null, 31.0, null]`. `float(None)` raises a `TypeError`, so the whole status cannot be read, and Home Assistant logs "Unexpected error fetching goecharger data" (cathiele/homeassistant-goecharger#60).

## Change

- A sensor that sends `null` is `None` (`charger_temp0`–`charger_temp3`).
- `charger_temp` is the mean of the sensors with a value; `None` if all are `null`.
- Status without `null` in `tma`: unchanged.

In Home Assistant a `None` value is shown as "unknown".

## Testing

New tests in `tests/test_goecharger_mapper.py` for a single `null`, all `null`, and two sensors without `null` (same values as before). All existing tests pass unchanged, flake8 as in the CI workflow.

## Release

Version 0.2.0 is tagged but not on PyPI yet (https://pypi.org/project/goecharger/ shows 0.1.0). Could you publish a release with this fix, e.g. 0.2.1? The Home Assistant integration installs the library from PyPI.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
