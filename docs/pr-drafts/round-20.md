# Runde 20

Basis: upstream `main` `709e214` (#176, #178, #180 gemergt).

| Nr. | Repo | Branch | Baut auf | Commit |
|---|---|---|---|---|
| 54 (#179) | integration | `feat/discovery` | `main` `709e214` | `92dc9e1` (neu aufgesetzt, Diff identisch) |
| 57 | integration | `docs/quality-scale` | `feat/discovery` | `40c6c70` |
| 58 | `vistalba/aiogoecharger` | `fix/v1-current-amx` | `main` `e852c0e` | `dd5ef46` (Fix + Release 0.2.1) |
| 59 | integration | `chore/aiogoecharger-0.2.1` | `main` | folgt nach dem Release |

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
