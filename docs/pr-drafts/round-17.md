# Runde 17 – API v2 und Funktionen der API v2 (PR 36–42, Kette)

Basis: PR 32 `feat/aiogoecharger` (#156, `49b6a40`). Kette mit einem Commit pro Branch: Jeder Branch baut auf dem vorherigen auf, weil alle dieselben Dateien anfassen (`select.py`, Übersetzungen, README). So muss cathiele beim Mergen keine Konflikte lösen.

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 36 | `feat/api-v2` | 32 | `2eefb4d` |
| 37 | `feat/detect-max-current` | 36 | `8083304` |
| 38 | `test/end-to-end` | 37 | `55311ce` |
| 39 | `feat/device-model-restart` | 38 | `70f636f` |
| 40 | `feat/phase-switching` | 39 | `255f2a2` |
| 41 | `feat/force-charging` | 40 | `a472ce9` |
| 42 | `feat/charging-reason` | 41 | `f3cc2eb` |

Tests: Unit-Tests auf jedem Branch grün auf HA 2025.11 und 2026.10 (253 / 257 / 257 / 260 / 269 / 278 / 282). End-to-end-Test ab PR 38 in GitHub Actions auf beiden HA-Versionen. Ruff: keine neuen Meldungen gegenüber der Basis. Der Test-Branch `test/aiogoecharger-v2` hat denselben Code wie PR 42 (nur die Test-Version im Manifest).

**Status: #156 gemergt (`ed3618d`), cathiele wählt Option 2 (Co-Maintainer der Library). Kette auf neues main gesetzt. #157 bereit für Review, Rest Draft.**

**Vorgehen:**
1. Erst eröffnen, wenn cathiele in #156 geantwortet hat und den Weg mit `aiogoecharger` will. Sagt er nein, bleibt das alles in deinem Fork.
2. Dann der Reihe nach, höchstens 2 gleichzeitig offen. Solange der vorherige PR nicht gemergt ist, zeigt der Diff auch dessen Commits: oben im Text steht «only the last commit is new». Nach jedem Merge rebase ich den Rest.

Direktlink-Muster:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:<branch>?expand=1`

---

## PR 36 – `feat/api-v2`

**Titel:** `feat: API v2 of the charger, chosen per charger`

```markdown
> Depends on #156 – only the last commit is new.

## Problem

The integration only uses the local HTTP API v1. Chargers with firmware 60.x send no temperatures via the API v1 (sensors unknown), and functions such as phase switching only exist in the API v2 (#49, #40).

## Change

- New setting **API of the charger** (add and reconfigure): *Automatic* (API v2 if the charger has it, otherwise API v1), *API v1* or *API v2*. Each charger has its own setting, so an old charger with API v1 and a new one with API v2 work at the same time.
- API v2: temperatures also with firmware 60.x, values with more decimals (A, W instead of 0.1 A, 0.1 kW).
- API v2 has no stop mode (it stops by kWh when a charge limit is set): the select `stop_mode` is not created and is removed after a change to API v2.
- Repairs:
  - *The charger also has the API v2*: for chargers added before this setting; fix flow *Automatic* or *Keep the API v1*.
  - *The API … does not answer*: the chosen API is disabled in the go-e app but the other one answers; disappears when it answers again, fix flow to switch.
- Config flow: error *API not supported* when the chosen API does not answer but the other one does.
- Diagnostics: API in use; the raw status of the API v2 is anonymized (Wi-Fi incl. MAC addresses, cards, cloud URLs, serial number).
- README: API v1 and API v2, charge limit with both APIs, repairs.

## Compatibility

- Existing chargers (UI and YAML) keep the API v1: entity IDs, states and services stay the same. The repair only suggests the API v2.
- New chargers use *Automatic*. With the API v2 the stop mode select is missing (see above).

## Testing

- New `tests/test_api_version.py`: two chargers with different APIs, every setting, forced API not answering (config flow and repair), repairs and fix flows, legacy entries, YAML import, a recorded API v2 status (hardware v4, firmware 60.6).
- 253 tests pass on HA 2025.11 and 2026.10.
- Tested on a real charger (hardware v4, firmware 60.6) with API v1 and v2.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 37 – `feat/detect-max-current`

**Titel:** `feat: highest current from the charger with the API v2`

```markdown
> Depends on #<PR 36> – only the last commit is new.

## Problem

The charger is an 11 kW (16 A) or a 22 kW (32 A) model. The user has to choose this in the setting *Highest current of the charger*; the default 32 A lets an 11 kW charger be set to more than 16 A.

## Change

- The API v2 reports the variant (`var`: 11 or 22). The number entities then offer at most 16 A or 32 A, whatever the setting says.
- The setting is only used with the API v1, which does not report it. Texts and README say so.
- Diagnostics show the variant.

## Compatibility

API v1: unchanged. API v2: the upper limit of the number entities follows the charger; a value above it was not possible on the charger anyway.

## Testing

- Variant × setting × API in `tests/test_api_version.py` (11 kW with setting 32 A → 16 A, 22 kW with setting 16 A → 32 A, API v1 uses the setting).
- 257 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 38 – `test/end-to-end`

**Titel:** `test: end-to-end test with Home Assistant and simulated chargers`

```markdown
> Depends on #<PR 37> – only the last commit is new.

## Problem

The unit tests replace Home Assistant's HTTP session. Bugs between the config flow, the coordinator, the entities and the UI (e.g. #154 and #155) only show up in a running Home Assistant.

## Change

- `e2e/run.sh` starts a real Home Assistant with this integration and two simulated chargers: `go-e-apiv1` (API v1 only) and `go-e-apiv2` (API v1 and v2). `e2e/sim.py` behaves like a charger: current, phases, power, charge limit, cable lock, settings it refuses, offline.
- `e2e/scenarios.py` (about 400 checks): add and remove with every API setting, reconfigure, repairs, charging on 1 and 3 phases, 6 → 10 → 16 A and the limits, allow charging, cable lock, charge limit, unplugging, actions, a refused setting, the same values with both APIs, 11/22 kW, offline while running and at the start, a restart of Home Assistant, no requests after removal.
- A test helper (`e2e/custom_components/e2e_helper`, not part of the integration) reads the status at once instead of waiting for the next poll. It calls the same refresh as the poll timer; some checks wait for the poll on purpose (charger back after being offline, after a restart of Home Assistant).
- Workflow `e2e.yaml`: HA 2025.11 (minimum) and latest, installed with uv (cached); uploads the log of Home Assistant on failure.

## Compatibility

Tests only, no change to the integration.

## Testing

Runs in about 2 minutes per Home Assistant version (both in parallel), green on 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 39 – `feat/device-model-restart`

**Titel:** `feat: device model and restart button with the API v2`

```markdown
> Depends on #<PR 38> – only the last commit is new.

## Problem

The device always shows the model "HOME", and the charger cannot be restarted from Home Assistant (#40).

## Change

- Device model from the API v2, e.g. "go-eCharger V4 11 kW" (`typ`, `var`). With the API v1 it stays "HOME".
- Button `button.goecharger_<name>_restart` (`rst`), API v2 only; removed when the API v1 is used.

## Compatibility

New entity with the API v2 only. Nothing changes with the API v1.

## Testing

- `tests/test_device_model_restart.py`; end-to-end: model, restart (the simulated charger is unavailable for 3 s), no repair afterwards.
- 260 tests pass on HA 2025.11 and 2026.10.

Refs #40

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 40 – `feat/phase-switching`

**Titel:** `feat: phase switching with the API v2`

```markdown
> Depends on #<PR 39> – only the last commit is new.

## Problem

Switching between 1 and 3 phases is not possible from Home Assistant (#49). With 1 phase, solar charging can start at 1.4 kW instead of 4.1 kW.

## Change

- Select `select.goecharger_<name>_phase_mode`: `auto`, `one`, `three` (`psm`).
- Only with the API v2 and if the charger reports `psm`; removed when the API v1 is used.
- README: entity and a hint in the solar surplus example.

## Compatibility

New entity with the API v2 only.

## Testing

- `tests/test_phase_switching.py`; end-to-end: 1 phase (L2 without current, power of 1 phase), 3 phases, forced 3 phases ignores a car on 1 phase, automatic follows the charger.
- 269 tests pass on HA 2025.11 and 2026.10.

Fixes #49

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 41 – `feat/force-charging`

**Titel:** `feat: force charging with the API v2`

```markdown
> Depends on #<PR 40> – only the last commit is new.

## Problem

With the API v2 the switch *Allow charging* sets the force state to *off* or *neutral* (the charger logic decides). Forcing charging *on*, e.g. against the schedule or the eco mode, is not possible.

## Change

Select `select.goecharger_<name>_force_state`: `neutral`, `off`, `on` (`frc`). API v2 only. The switch keeps working and is shown in the select (off / neutral).

## Compatibility

New entity with the API v2 only. The switch is unchanged.

## Testing

- `tests/test_force_charging.py`; end-to-end: off stops charging, on charges, switch off/on sets off/neutral.
- 278 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 42 – `feat/charging-reason`

**Titel:** `feat: charging reason with the API v2`

```markdown
> Depends on #<PR 41> – only the last commit is new.

## Problem

When the car does not charge, Home Assistant does not show why (schedule, charge limit reached, forced off, too hot, …).

## Change

Sensor `sensor.goecharger_<name>_charging_reason` (`modelStatus`, device class enum): 34 reasons from the go-e API documentation, translated into English and German. A reason of a newer firmware is shown as unknown. API v2 only.

## Compatibility

New entity with the API v2 only.

## Testing

- `tests/test_charging_reason.py`; end-to-end: default, forced off, back to default.
- 282 tests pass on HA 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
