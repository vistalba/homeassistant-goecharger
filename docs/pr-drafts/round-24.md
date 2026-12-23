# Runde 24 – Next Trip (Issue #40)

Basis: Library `main` `459d39c` (0.2.1), Integration upstream `main` `c2e5752`.

| Nr. | Repo | Branch | Baut auf | Commit |
|---|---|---|---|---|
| 69 | Library | `feat/next-trip` | `main` | `00f9a35` |
| 70 | Library | `chore/release-0.2.2` | PR 69 | `095fd02` (nur Version) |
| 71 | Integration | `feat/next-trip` | `main` `c2e5752` | `07c153b` (2 Commits, Namen «Daily Trip») |
| 72 | Integration | `fix/daily-trip-name` | `main` `c2e5752` | `d90e8e9` (unabhängig von 71) |

Tests:
- Library: 216 Tests, Abdeckung 100 %, mypy und ruff grün.
- Integration: 369 Tests auf HA 2026.6.0 und 2026.10 (lokal mit der Library vom Branch), mypy grün.
- E2E lokal auf 2026.6.0 und 2026.10 komplett grün (neu: «API v2: next trip», 11 Checks); HA-Log ohne Warnungen der Integration.
- Hardware nicht getestet. `att`/`ate` sind beim Charger R/W laut API-Doku; Werte aus der Aufnahme (06:00, 18 kWh) stimmen.

Stand: PR 69 und 70 als Library-PR #11 gemergt; Release 0.2.2 auf PyPI fehlt noch.

Vorgehen:
1. PR 69 eröffnen und mergen.
2. PR 70 mergen, Release 0.2.2 auf PyPI.
3. PR 71 eröffnen (CI braucht 0.2.2 von PyPI, vorher rot).
4. Danach Kommentar in #40 (unten).

Direktlinks:
- PR 69: https://github.com/vistalba/aiogoecharger/compare/main...feat/next-trip
- PR 70: https://github.com/vistalba/aiogoecharger/compare/main...chore/release-0.2.2
- PR 71: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/next-trip
- PR 72: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/daily-trip-name

---

## PR 69 – Library `feat/next-trip`

**Titel:** `feat: next trip departure time and energy (att, ate)`

```markdown
## Problem

The charging mode "next trip" (`lmo` 5) charges an energy until a departure time. The library could set the mode, but not the departure time and the energy (issue cathiele/homeassistant-goecharger#40).

## Change

- `ChargerStatus.next_trip_time` (`datetime.time`, from `att`: seconds since the start of the day, local time of the charger) and `next_trip_energy` (kWh, from `ate`: Wh).
- `async_set_next_trip_time(datetime.time)` and `async_set_next_trip_energy(kWh)`, API v2 only (`GoeChargerNotSupportedError` with API v1).
- An `att` outside 0 to 86399 is reported as `None`; a negative or non-finite energy and a departure that is not a `datetime.time` are refused before the request.
- README: both tables.

## Compatibility

New fields and methods only; `att` and `ate` are added to the status filter.

## Testing

- Parsing (recorded status: 06:00, 18 kWh; edge values), setters (query and state of the fake charger), API v1 refused, invalid values.
- 216 tests, coverage 100 %, mypy and ruff clean.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

## PR 70 – Library `chore/release-0.2.2`

**Titel:** `chore: release 0.2.2`

```markdown
## Change

Version 0.2.2: next trip departure time and energy (#PR69).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

Release Notes 0.2.2:

```markdown
## What's new

- Next trip mode: `ChargerStatus.next_trip_time` and `next_trip_energy`, `async_set_next_trip_time()` and `async_set_next_trip_energy()` (API v2).
```

## PR 71 – Integration `feat/next-trip`

**Titel:** `feat: next trip departure time and energy (API v2)`

```markdown
## Problem

The charging mode "next trip" can be selected in Home Assistant, but the departure time and the energy could only be set in the go-e app (#40).

## Change

- New `time` platform: `time.goecharger_<name>_next_trip_time` (departure, `att`).
- `number.goecharger_<name>_next_trip_energy` in kWh (0 to 100, 0.1 steps, `ate`).
- Both only with the API v2 and if the charger reports the values; removed when the API changes to v1, like the other settings of the API v2.
- Names as in the go-e app: "Daily Trip: departure" and "Daily Trip: energy" (de: "Daily Trip: Abfahrt", "Daily Trip: Energie"). Translations (en, de), icons, README.
- aiogoecharger 0.2.2.
- End-to-end test: the simulator has `att` and `ate`; new scenario "API v2: next trip".

## Compatibility

New entities only. Chargers with API v1 and chargers from `configuration.yaml` get none.

## Testing

- `tests/test_next_trip.py`: state, set time and energy, out of range, not reported, API v1 and change of the API.
- 369 tests on Home Assistant 2026.6.0 and 2026.10; mypy clean.
- End-to-end test on Home Assistant 2026.6.0 and 2026.10: green, no warnings of the integration in the log.
- Not tested with a real charger.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

## PR 72 – Integration `fix/daily-trip-name`

**Titel:** `fix: name the charging mode next trip like the go-e app (Daily Trip)`

```markdown
## Problem

The go-e app calls the charging mode "Daily Trip". The select `charging_mode` showed "Next trip" ("Nächste Fahrt"), which is hard to find in the app.

## Change

The option `next_trip` of `select.goecharger_<name>_charging_mode` is shown as "Daily Trip" (en, de).

## Compatibility

Only the shown name changes. The option key `next_trip`, the entity ID and automations stay the same.

## Testing

360 tests pass.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

## Kommentar #40 (nach dem Release der Integration)

```markdown
Next trip: the departure time and the energy can now be set in Home Assistant (`time.goecharger_<name>_next_trip_time`, `number.goecharger_<name>_next_trip_energy`, API v2), see #PR71.

Still open from this issue: sending PV and home battery data to the charger (`ids`).

---
_Generated by [Claude Code](https://claude.ai/code)_
```
