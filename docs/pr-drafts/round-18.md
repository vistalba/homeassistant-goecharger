# Runde 18 – Dependabot, Library 0.2.0 und weitere Funktionen der API v2 (PR 43–52)

Basis: upstream `main` `c9aa98a` (#162 gemergt). PR 44–52 sind eine Kette auf PR 42 (#163), ein Commit pro Branch. PR 43 (Dependabot) ist unabhängig.

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 43 | `chore/dependabot` | main | `ab4b79f` |
| 44 | `fix/charging-reasons-fw60.4` | 42 (#163) | `0369bf0` |
| 45 | `chore/aiogoecharger-0.2.0` | 44 | `3d0557f` |
| 46 | `feat/charging-mode` | 45 | `02e3acc` |
| 47 | `feat/eco-max-price` | 46 | `60371e9` |
| 48 | `feat/pv-surplus` | 47 | `033ad5f` |
| 49 | `feat/charging-details` | 48 | `582b673` |
| 50 | `feat/energy-by-source` | 49 | `2099aea` |
| 51 | `feat/cable-lock-status` | 50 | `c38c212` |
| 52 | `feat/wifi-signal-grid-frequency` | 51 | `b3dc70c` |

Library `vistalba/aiogoecharger`: Branch `feat/v2-modes-and-sensors` (`88e6978`), Version 0.2.0.

**Hardware-Test:** Test-Branch auf echtem Charger (V4, 11 kW, FW 60.6) erfolgreich; Diagnose zeigt alle neuen Werte plausibel, keine persönlichen Daten.

**Tests:**
- Unit-Tests auf jedem Branch grün mit HA 2025.11 und 2026.10: 283 / 283 / 292 / 299 / 305 / 308 / 312 / 320 / 324.
- E2E lokal auf beiden HA-Versionen: 83 + 371 + 4 + 0 + 9 + 12 Prüfungen, alle grün. Im HA-Log keine Fehler oder Warnungen der Integration.
- Ruff: keine neuen Meldungen.
- Library: 416 Tests, 100 % Abdeckung, ruff, mypy strict, Python 3.13/3.14, aiohttp 3.10.11 und latest, Build + twine.
- Der Test-Branch `test/aiogoecharger-v2` hat denselben Code wie PR 52, mit der Library direkt aus Git (bis 0.2.0 auf PyPI ist).

**Vorgehen:**
1. PR 43 jederzeit (unabhängig).
2. Library: PR `feat/v2-modes-and-sensors` → `main` in `vistalba/aiogoecharger` eröffnen und mergen, dann Release `v0.2.0` (Release Notes unten). Erst dann sind PR 45–52 in der CI grün.
3. PR 44–52 erst eröffnen, wenn #160–#163 gemergt sind, der Reihe nach. Nach jedem Merge setze ich den Rest neu auf.

Direktlink-Muster:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:<branch>?expand=1`

---

## PR 43 – `chore/dependabot`

**Titel:** `chore: Dependabot for the GitHub Actions`

```markdown
## Problem

The GitHub Actions in the workflows are updated by hand.

## Change

`.github/dependabot.yml`: once a month Dependabot opens one pull request with all new versions of the GitHub Actions used in the workflows.

Python packages are not included on purpose:
- `requirements_test_min.txt` keeps the lowest supported Home Assistant (2025.11).
- `aiogoecharger` must change in `manifest.json` and the test requirements together; Dependabot does not read `manifest.json`.

## Compatibility

No change to the integration.

## Testing

Configuration checked against the Dependabot schema (YAML, `package-ecosystem: github-actions`, `groups`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 44 – `fix/charging-reasons-fw60.4`

**Titel:** `fix: charging reasons of firmware 60.4`

```markdown
> Depends on #163 – only the last commit is new.

## Problem

Firmware 60.4 added six charging reasons (`modelStatus` 36–41). The sensor `charging_reason` shows them as unknown.

## Change

New reasons, in English and German: floor detected, OCPP inoperable, undervoltage control, setpoint is zero, starting up, failsafe limit. Source: `API_KEYS_FIRMWARE/apikeys_Firmware_60.4_sorted.md` of the go-e API v2.

## Compatibility

Only new states of the sensor.

## Testing

- `tests/test_charging_reason.py`: 40 reasons, a reason of firmware 60.4. End-to-end: 40 options.
- 283 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 45 – `chore/aiogoecharger-0.2.0`

**Titel:** `chore: update aiogoecharger to 0.2.0`

```markdown
> Depends on #<PR 44> – only the last commit is new.

## Problem

The following PRs need values and settings of the API v2 that `aiogoecharger` 0.1.0 does not read.

## Change

`aiogoecharger` 0.2.0 in `manifest.json` and both test requirement files. New in the library (API v2): charging mode, eco price, PV surplus settings, charging duration, average power, grid frequency, energy by source, state of the cable lock. Release notes: https://github.com/vistalba/aiogoecharger/releases/tag/v0.2.0

## Compatibility

Existing values are unchanged.

## Testing

283 tests pass on HA 2025.11 and 2026.10; end-to-end test green.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 46 – `feat/charging-mode`

**Titel:** `feat: charging mode with the API v2`

```markdown
> Depends on #<PR 45> – only the last commit is new.

## Problem

The charging mode of the go-e app (default, eco, next trip) cannot be changed from Home Assistant, e.g. to switch to eco mode at night.

## Change

Select `select.goecharger_<name>_charging_mode` (`lmo`): `default`, `eco`, `next_trip`. API v2 only, if the charger reports the mode; removed when the API v1 is used. Translations, icons, README.

## Compatibility

New entity with the API v2 only.

## Testing

- `tests/test_charging_mode.py`: every option, unknown mode, older firmware without the value, API v1. End-to-end: each option written and shown at once, unknown option refused.
- 292 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 47 – `feat/eco-max-price`

**Titel:** `feat: highest price of the eco mode with the API v2`

```markdown
> Depends on #<PR 46> – only the last commit is new.

## Problem

In eco mode the charger charges below a set electricity price. This price cannot be changed from Home Assistant.

## Change

- Number `number.goecharger_<name>_eco_max_price` (`awp`) in ct/kWh, -100 to 100 (prices can be negative). API v2 only, if the charger reports it; removed when the API v1 is used.
- Numbers can now be API v2 only (same as the selects).

## Compatibility

New entity with the API v2 only. The existing numbers are unchanged.

## Testing

- `tests/test_eco_max_price.py`: state, set (also negative), out of range, older firmware, API v1. End-to-end: set, shown at once, 500 ct/kWh refused.
- 299 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 48 – `feat/pv-surplus`

**Titel:** `feat: PV surplus settings of the eco mode with the API v2`

```markdown
> Depends on #<PR 47> – only the last commit is new.

## Problem

Whether the eco mode charges with PV surplus, and from which surplus, can only be set in the go-e app.

## Change

- Switch `switch.goecharger_<name>_use_pv_surplus` (`fup`).
- Number `number.goecharger_<name>_pv_starting_power` (`fst`) in W, 0 to 22,000.
- API v2 only, if the charger reports them; removed when the API v1 is used.

The charger needs the PV data itself (go-e Controller or a supported inverter); sending PV data from Home Assistant (`ids`) is not part of this PR.

## Compatibility

New entities with the API v2 only. The switch "Allow charging" is unchanged.

## Testing

- `tests/test_pv_surplus.py`: state, on/off, starting power, older firmware, API v1. End-to-end: switch and number written and shown at once, negative power refused.
- 305 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 49 – `feat/charging-details`

**Titel:** `feat: allowed current, charging duration and average power with the API v2`

```markdown
> Depends on #<PR 48> – only the last commit is new.

## Problem

Home Assistant does not show with which current the car may charge after all limits, how long it has been charging, or a smoothed power.

## Change

Sensors (API v2 only, removed when the API v1 is used):
- `allowed_current` (`acu`, A)
- `charging_duration` (`cdi`, s): the current charging, or the last one when not charging
- `power_average` (`tpa`, W, 30 s average, with statistics)

## Compatibility

New entities with the API v2 only.

## Testing

- `tests/test_charging_details.py`: values, last charging, API v1. End-to-end: allowed current while charging, average power = power of 3 phases, duration goes up while charging and stays after stopping.
- 308 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 50 – `feat/energy-by-source`

**Titel:** `feat: energy of the session by source with the API v2`

```markdown
> Depends on #<PR 49> – only the last commit is new.

## Problem

With PV data, the charger splits the energy of a session into PV, grid, battery and other. Home Assistant does not show it.

## Change

Sensors `session_energy_solar`, `session_energy_grid`, `session_energy_battery`, `session_energy_other` (`whs`, `whg`, `whb`, `who`) in kWh, state class `total_increasing` like the energy of the session. API v2 only; removed when the API v1 is used.

## Compatibility

New entities with the API v2 only.

## Testing

- `tests/test_energy_by_source.py`: no PV data (all "other"), split, older firmware, API v1. End-to-end: "other" equals the energy of the session.
- 312 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 51 – `feat/cable-lock-status`

**Titel:** `feat: state of the cable lock with the API v2`

```markdown
> Depends on #<PR 50> – only the last commit is new.

## Problem

The select `cable_lock_mode` shows the setting, not whether the cable is locked now or whether locking failed.

## Change

Sensor `sensor.goecharger_<name>_cable_lock_status` (`cus`, device class enum): `unlocked`, `locked`, `unlock_failed`, `lock_failed`, `unlocked_power_outage`. API v2 only; removed when the API v1 is used.

## Compatibility

New entity with the API v2 only.

## Testing

- `tests/test_cable_lock_status.py`: every state, unknown codes, API v1. End-to-end: locked, unplugged → unlocked, plugged in → locked.
- 320 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 52 – `feat/wifi-signal-grid-frequency`

**Titel:** `feat: Wi-Fi signal and grid frequency with the API v2`

```markdown
> Depends on #<PR 51> – only the last commit is new.

## Problem

A weak Wi-Fi signal is a common cause of an unavailable charger, and the charger also measures the grid frequency. Neither is shown.

## Change

Diagnostic sensors `wifi_signal` (`rssi`, dBm) and `grid_frequency` (`fhz`, Hz; unknown when the charger sends 0). Disabled for new chargers. API v2 only; removed when the API v1 is used.

## Compatibility

New entities with the API v2 only, disabled by default.

## Testing

- `tests/test_wifi_signal_grid_frequency.py`: disabled diagnostic entities, values, 0 Hz, API v1. End-to-end: diagnostic and disabled.
- 324 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## Library – `vistalba/aiogoecharger`: `feat/v2-modes-and-sensors`

**Titel:** `feat: charging mode, eco and PV settings, more values of the API v2`

```markdown
## Problem

The integration needs more values and settings of the API v2.

## Change

New in `ChargerStatus` (API v2; `None` with older firmware or API v1):

| Field | Key |
|---|---|
| `logic_mode` (`LogicMode`: default, eco, next trip) | `lmo` |
| `eco_max_price` (ct/kWh) | `awp` |
| `use_pv_surplus`, `pv_starting_power` (W) | `fup`, `fst` |
| `charging_duration` (s, current or last charging) | `cdi` |
| `power_average` (W, 30 s) | `tpa` |
| `grid_frequency` (Hz, `None` for 0) | `fhz` |
| `session_energy_solar`, `_grid`, `_battery`, `_other` (kWh) | `whs`, `whg`, `whb`, `who` |
| `cable_unlock_status` (`CableUnlockStatus`) | `cus` |

New setters (API v2 only): `async_set_logic_mode`, `async_set_eco_max_price`, `async_set_use_pv_surplus`, `async_set_pv_starting_power`. Version 0.2.0.

## Compatibility

Only additions; existing fields and methods are unchanged.

## Testing

416 tests, 100 % coverage, ruff, mypy (strict), Python 3.13 and 3.14, aiohttp 3.10.11 and latest; build and `twine check` pass. Parsed against the recordings of a real charger (firmware 60.6).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

### Release Notes v0.2.0

```markdown
## What's new

New values and settings of the API v2. All additions; nothing changes for existing code.

### Status (`ChargerStatus`)
- `logic_mode` – charging mode: default, eco, next trip (`lmo`)
- `eco_max_price` – eco mode charges below this price in ct/kWh (`awp`)
- `use_pv_surplus`, `pv_starting_power` – PV surplus settings (`fup`, `fst`)
- `charging_duration` – duration of the current or last charging in s (`cdi`)
- `power_average` – power averaged over 30 s in W (`tpa`)
- `grid_frequency` – grid frequency in Hz (`fhz`)
- `session_energy_solar`, `_grid`, `_battery`, `_other` – energy of the session by source in kWh (`whs`, `whg`, `whb`, `who`)
- `cable_unlock_status` – state of the cable lock (`cus`)

### Settings
- `async_set_logic_mode(LogicMode)`
- `async_set_eco_max_price(ct_per_kwh)`
- `async_set_use_pv_surplus(bool)`
- `async_set_pv_starting_power(watts)`

New enums: `LogicMode`, `CableUnlockStatus`.
```

---

## Library – `vistalba/aiogoecharger`: `chore/remove-parity-test`

**Status: ✅ erledigt, #6 geschlossen.**

Ersetzt den Dependabot-PR #6 (goecharger 0.0.16 → 0.1.0): #6 **ohne Merge schliessen**, mit Kommentar «Replaced by #<PR>: the parity test and goecharger are removed.» Unabhängig von `feat/v2-modes-and-sensors` (kein Konflikt), Commit `aacd4e2`, Basis `main`.

**Titel:** `chore: remove the parity test with the old library goecharger`

```markdown
Replaces #6.

## Problem

`tests/test_parity.py` compares every result with the old library `goecharger` 0.0.16. It was the safety net for the switch of the integration to `aiogoecharger`, which is done (cathiele/homeassistant-goecharger#156). It compares with an outdated version (the integration last used 0.2.1, and checks its values against it itself), keeps `goecharger` and `requests` as development dependencies, and makes Dependabot propose updates of a library that is not used (#6).

## Change

- Remove `tests/test_parity.py` and `tests/legacy.py`.
- Remove `goecharger` and `requests` from the development dependencies, and the mypy override for `goecharger`.
- What the parity test checked is now tested on its own in `tests/test_client.py`:
  - every request of the API v1, byte by byte (29 cases, with the intentional fixes: `lse` instead of `r2x`, charge limit rounded instead of cut off)
  - values out of range raise `ValueError` and send nothing
- README: the list of intentional differences to `goecharger` stays.

## Compatibility

Tests and development dependencies only; the published package does not change.

## Testing

198 tests, 100 % coverage, ruff, mypy (strict); Python 3.13 and 3.14, aiohttp 3.10.11 and latest.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## AGENTS.md

Je ein Branch pro Repo, unabhängig von allen anderen PRs. `CLAUDE.md` enthält nur `@AGENTS.md` (Claude Code liest sonst AGENTS.md nicht automatisch).

| Repo | Branch | Baut auf | Commit |
|---|---|---|---|
| `cathiele/homeassistant-goecharger` | `docs/agents-md` | `main` `d8afd67` | `eaad519` (3 Commits) |
| `vistalba/aiogoecharger` | `docs/agents-md` | `main` `e852c0e` | `8f5915c` (3 Commits) |

Integration: Direktlink https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:docs/agents-md
Library: https://github.com/vistalba/aiogoecharger/compare/main...docs/agents-md

**Titel (beide):** `docs: AGENTS.md with the principles of this repository`

### Integration

```markdown
## Problem

The repository has no written principles. AI coding agents and new contributors have to guess the conventions: which Home Assistant versions are supported, how breaking changes are handled, how to test, and where the references are.

## Change

- `AGENTS.md` (format of [agents.md](https://agents.md/)):
  - references: Quality Scale, Home Assistant integration skill, developer docs, go-e API v1 and v2
  - commands: set up, unit tests, lint, end-to-end test
  - principles: no breaking changes without explicit approval, supported Home Assistant versions (from `hacs.json` to the latest), no drive-by fixes, settings in options vs. reconfigure, docs follow the code
  - code: short comments, small `try` blocks, no `# pragma: no cover`
  - security and privacy: no personal data, recorded test data, redacted diagnostics, checked input
  - testing: test in Home Assistant and read the log, a test that fails without the change, never weaken tests, edge cases, coverage, `quality_scale.yaml`
  - contributions: AI agents prepare, a human sends; branches, PR format, chains
- `CLAUDE.md`: points to `AGENTS.md` (Claude Code does not read `AGENTS.md` by itself).

## Compatibility

Documentation only; no code changes.

## Testing

Not applicable. The commands and paths in `AGENTS.md` match the current repository and the CI.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

### Library

```markdown
## Problem

The repository has no written principles. AI coding agents and new contributors have to guess the conventions: typed results, supported versions, how breaking changes and releases are handled.

## Change

- `AGENTS.md` (format of [agents.md](https://agents.md/)):
  - references: go-e API v1 and v2, Quality Scale rules for libraries, Home Assistant integration skill
  - commands as in CI: set up, format, lint, mypy, tests, build
  - principles: typed results, no breaking changes without a major/minor bump, supported versions follow Home Assistant, no drive-by fixes, docs follow the code
  - code: short comments, small `try` blocks, no `# pragma: no cover`
  - security and privacy: no personal data, recorded fixtures, values checked before they are sent
  - testing: 100 % coverage, a test that fails without the change, never weaken tests, edge cases
  - release and contributions: AI agents prepare, a human sends
- `CLAUDE.md`: points to `AGENTS.md`.

## Compatibility

Documentation only; the published package does not change.

## Testing

Not applicable. The commands in `AGENTS.md` match `pyproject.toml` and the CI.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## Stand 2026-12-22 abends: #173 enthält die ganze Kette

cathiele hat #173 (Kettenende) als Squash gemergt. Weil jeder Branch der Kette auf dem vorherigen aufbaut, enthält dieser eine Commit `c725d94` alle Änderungen von #163–#173. Upstream `main` ist identisch mit `feat/wifi-signal-grid-frequency`. #163, #165–#172 sind dadurch erledigt, aber noch offen: **schliessen (nicht mergen)** mit diesem Kommentar:

```markdown
Included in #173: it was the last PR of the chain and contained this change, so it is in `main` now (c725d94).

---
_Generated by [Claude Code](https://claude.ai/code)_
```
