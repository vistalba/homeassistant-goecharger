# Round 13

## Library – `cathiele/goecharger`: `fix/null-temperature-values`

**Title:** Do not fail when a temperature sensor sends null

**Description:**

```markdown
## Summary
Some chargers send `null` for a single sensor in `tma`, e.g. `[30.5, null, 31.0, null]`. `float(None)` raised a `TypeError`, so the whole status could not be read and Home Assistant logged "Unexpected error fetching goecharger data" (cathiele/homeassistant-goecharger#60).

Now:
- a sensor that sends `null` is `None` (`charger_temp0` … `charger_temp3`)
- `charger_temp` is the mean of the sensors with a value, `None` if all are `null`
- answers without `null` give exactly the same values as before (test `test_map_temperatures_two_sensors_unchanged`)

## Tests
- 3 new mapper tests; all 75 tests pass, flake8 as in the CI workflow

## Release
Version 0.2.0 is tagged but not on PyPI yet (https://pypi.org/project/goecharger/ shows 0.1.0). Could you publish a release with this fix (e.g. 0.2.1)? The Home Assistant integration installs the library from PyPI.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

## 31 – Integration: `chore/goecharger-0.2.0`

Open only after the library is on PyPI. If the release is 0.2.1 (with the fix above), the pin is changed to `goecharger==0.2.1` first and the PR closes #60.

**Title:** Update goecharger to 0.2.0

**Description:**

```markdown
## Summary
goecharger 0.2.0 contains cathiele/goecharger#20 and #21:
- voltage, current, power and power factor keep the decimals that firmware 60.x sends (before: cut off, e.g. 234 V instead of 234.36 V)
- temperatures the charger does not send are unknown instead of 0 °C (firmware 60.x on hardware v3/v4 sends none via API v1)

The README lists the missing temperatures under "Known limitations".

## No breaking change
Entity IDs, units and state classes stay the same; only the values are more precise, and a temperature that was a wrong 0 °C is now unknown.

## Tests
- `test_charging_single_phase` checks the decimals and the unknown temperature with the recorded firmware 60.6 data
- 198 tests pass on HA 2025.11 and 2026.10

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
