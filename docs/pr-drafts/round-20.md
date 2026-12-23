# Runde 20

Basis: upstream `main` `709e214` (#176, #178, #180 gemergt).

| Nr. | Repo | Branch | Baut auf | Commit |
|---|---|---|---|---|
| 54 (#179) | integration | `feat/discovery` | `main` `709e214` | `92dc9e1` (neu aufgesetzt, Diff identisch) |
| 57 | integration | `docs/quality-scale` | `feat/discovery` | `40c6c70` |
| 58 | `vistalba/aiogoecharger` | `fix/v1-current-amx` | `main` `e852c0e` | `dd5ef46` (Fix + Release 0.2.1) |
| 59 | integration | `chore/aiogoecharger-0.2.1` | `main` `709e214` | `407d735` |

Tests: Integration 359 auf HA 2025.11 und 2026.10, CI grün (HACS nur Fork). Library 202, 100 % Coverage, ruff, mypy grün; der neue Test schlägt ohne Fix fehl.

Vorgehen:
1. #179 mergen, danach PR 57 eröffnen (auf `main`).
2. PR 58 eröffnen und mergen, GitHub Release `v0.2.1` erstellen (PyPI per Trusted Publishing).
3. Danach bereite ich PR 59 vor (manifest + beide Test-Requirements), Kommentar in #84 nach dem Release.

Direktlink PR 58: https://github.com/vistalba/aiogoecharger/compare/main...fix/v1-current-amx

---

## PR 58 – `fix/v1-current-amx`

**Titel:** `fix: current with the API v1 is amx while it is set`

```markdown
## Problem

With the API v1, `async_set_current` writes `amx` (not written to flash, as go-e recommends for frequent changes), but `ChargerStatus.current` is read from `amp`. Firmware 042 (hardware v2) does not update `amp` when `amx` is written: the charger charges with the new current, but `current` keeps the old value. Reported in cathiele/homeassistant-goecharger#84 (diagnostics: `amp` 16, `amx` 10 after setting 10 A).

Firmware 60.6 (hardware v3/v4) updates `amp` too, so it did not show there.

## Change

- API v1: `current` is `amx` while it is above 0, else `amp`. `amx` is 0 until it is set (firmware 60.6) or missing on old firmware.
- README: table and note on `amx` vs. `amp`.
- Version 0.2.1.

API v2 is unchanged.

## Compatibility

No breaking change. Where `amp` and `amx` are equal or `amx` is 0, `current` is the same as before; it only differs where the old value was wrong.

## Testing

- New parametrized test with the values of #84 (firmware 042), firmware 60.6 (`amx` 0) and without `amx`. It fails without the fix.
- 202 tests, 100 % coverage; ruff and mypy (strict) green.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 59 – `chore/aiogoecharger-0.2.1`

Eröffnen, sobald 0.2.1 auf PyPI ist; vorher ist die CI rot (Paket nicht gefunden) → danach fehlgeschlagene Jobs neu starten. Unabhängig von #179 und PR 57 (kein Konflikt).

Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/aiogoecharger-0.2.1

**Titel:** `chore: update aiogoecharger to 0.2.1`

```markdown
## Problem

With the API v1 the integration sets the max current with `amx` (not written to flash), but showed `amp`. Firmware 042 (hardware v2) does not update `amp` with `amx`: the charger charges with the new current, but `number.goecharger_<name>_max_current` and the sensor `charger_max_current` kept the old value. Reported in #84.

## Change

- `aiogoecharger` 0.2.1 ([release notes](https://github.com/vistalba/aiogoecharger/releases/tag/v0.2.1)): with the API v1 the current is `amx` while it is above 0, else `amp`.
- `manifest.json`, `requirements_test.txt` and `requirements_test_min.txt` updated together.
- New test: a charger like in #84 (`amp` stays 16 when 10 A is set) shows 10 A.

## Compatibility

No breaking change. Chargers that update `amp` with `amx` (hardware v3/v4, firmware 60.x) show the same value as before. API v2 is unchanged.

## Testing

- The new test fails with 0.2.0 and passes with 0.2.1.
- 344 tests on Home Assistant 2025.11 and 2026.10; end-to-end test green, no warnings of the integration in the Home Assistant log.

Fixes #84 once confirmed by the reporter.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
