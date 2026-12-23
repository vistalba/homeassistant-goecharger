# Runde 21

Basis: upstream `main` `e871959` (#179, #181 gemergt).

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| #182 | `chore/aiogoecharger-0.2.1` | `main` `709e214` | `6ca2109` (+ E2E-Test FW 042) |
| 60 | `chore/mypy-ci` | `main` `e871959` | `936e8a3` |
| 61 | `chore/typing-coordinator` | PR 60 | `1b902f0` |
| 62 | `chore/typing-repairs` | PR 61 | `3474048` |

Tests: 359 auf HA 2025.11 und 2026.10, mypy grün, CI grün (HACS nur Fork). Kein Konflikt zwischen #182 und PR 60.

Direktlink PR 60: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/mypy-ci

---

## Zusatz für #182 (Abschnitt Testing ergänzen)

```markdown
- End-to-end test: the simulator can behave like firmware 042 (`amx` separate, `amp` stays). Setting 10 A and 16 A: with 0.2.0 the number and sensor keep 16 A (as in #84), with 0.2.1 they show the current the car draws.
```

---

## PR 60 – `chore/mypy-ci`

**Titel:** `chore: type check with mypy, first modules strict`

```markdown
## Problem

The quality scale rule `strict-typing` (Platinum) is the last open rule in `quality_scale.yaml`. Nothing checks the type annotations, so wrong or missing types go unnoticed.

## Change

- `mypy.ini`: strict mypy for the modules listed in `files`. Further modules are added in their own PRs once their types are complete; `strict-typing` stays `todo` until all modules are listed.
- New CI job "Type check (mypy)" with the latest Home Assistant (as Home Assistant core checks its integrations). `requirements_mypy.txt` pins mypy.
- First modules: `button`, `const`, `diagnostics`, `entity`, `select`, `status`, `v2`. Only type annotations, e.g. `CoordinatorEntity[GoeChargerCoordinator]`, `dict[str, Any]` and the platform setup signatures.

## Compatibility

No change of behaviour; type annotations only.

## Testing

- `python -m mypy`: no issues (Home Assistant 2025.11 and 2026.10).
- 359 tests on Home Assistant 2025.11 and 2026.10; end-to-end test green.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 61 – `chore/typing-coordinator`

Nach dem Merge von PR 60 eröffnen. Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/typing-coordinator

**Titel:** `chore: strict types in coordinator.py`

```markdown
## Problem

`coordinator.py` is not yet checked strictly by mypy (quality scale rule `strict-typing`).

## Change

- Type annotations in `coordinator.py`; added to `files` in `mypy.ini`.
- The recording client passes the attributes of the library through (`__getattr__`), so they stay `Any`.

## Compatibility

No change of behaviour; type annotations only.

## Testing

- `python -m mypy`: no issues.
- 359 tests on Home Assistant 2025.11 and 2026.10; end-to-end test green.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 62 – `chore/typing-repairs`

Nach dem Merge von PR 61 eröffnen. Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/typing-repairs

**Titel:** `chore: strict types in repairs.py`

```markdown
## Problem

`repairs.py` is not yet checked strictly by mypy (quality scale rule `strict-typing`). Its steps were annotated with `FlowResult`; Home Assistant uses `RepairsFlowResult` for repair flows.

## Change

- Type annotations in `repairs.py`; added to `files` in `mypy.ini`.
- `RepairsFlowResult` is imported for the type check only (`TYPE_CHECKING`): Home Assistant 2025.11 does not have it.

## Compatibility

No change of behaviour; type annotations only. Works on Home Assistant 2025.11 (annotations are not evaluated at runtime).

## Testing

- `python -m mypy`: no issues.
- 359 tests on Home Assistant 2025.11 and 2026.10; end-to-end test green.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## Antwort auf Issue #40

```markdown
Status update: the integration supports the API v2 since 0.32.0, alongside the API v1 for older chargers. The API is chosen automatically or set in the settings ("Reconfigure"). With the API v2:

- Model and variant (11/22 kW), restart button
- Phase switching (automatic, 1 phase, 3 phases) and the active phases
- Force charging (neutral/off/on) and the reason why the charger charges or not
- Charging mode (default, eco, next trip), eco max price, PV surplus (on/off, starting power)
- Allowed current, average power, charging duration, energy of the session by source, cable lock status, Wi-Fi signal, grid frequency

Still open from this thread:
- Next trip details (`atp`: needed and remaining time) and setting the departure time and energy – requested by @NatroNx
- Sending PV/home battery data to the charger for PV surplus charging (`ids`)

Since the API v2 itself is supported, I'm closing this issue. The open points get their own issues; please comment there if you need them.
```

Vor dem Schliessen: die beiden neuen Issues (Next Trip, PV-Daten) eröffnen und im Kommentar verlinken.

---

## Antwort auf Issue #40 – Variante «offen lassen» (bevorzugt)

```markdown
Status update: the integration supports the API v2 since 0.32.0, alongside the API v1 for older chargers. The API is chosen automatically or set in the settings ("Reconfigure"). With the API v2:

- Model and variant (11/22 kW), restart button
- Phase switching (automatic, 1 phase, 3 phases) and the active phases
- Force charging (neutral/off/on) and the reason why the charger charges or not
- Charging mode (default, eco, next trip), eco max price, PV surplus (on/off, starting power)
- Allowed current, average power, charging duration, energy of the session by source, cable lock status, Wi-Fi signal, grid frequency

Still open, so I keep this issue open:
- Next trip: departure time and energy (`att`, `ate`), and the plan of the charger (`atp`) – requested by @NatroNx
- Sending the power of the grid, PV and home battery to the charger for PV surplus charging (`ids`)
```
