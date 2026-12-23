# Runde 19

Basis: upstream `main` `d8afd67` (Release 0.32.0).

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 53 | `feat/options-flow` | `main` `d8afd67` | `4029850` |

Tests: 330 Unit-Tests grün auf HA 2025.11 und 2026.10 (vorher 324; 6 neu, 3 angepasst). E2E auf beiden Versionen grün (83 + 376 + 4 + 9 + 12 Checks), HA-Log ohne Fehler der Integration. Ruff: keine neuen Meldungen.

Vorgehen: PR eröffnen, sobald du willst (unabhängig von AGENTS.md).

Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/options-flow

---

## PR 53 – `feat/options-flow`

**Titel:** `feat: options for poll interval, correction factor and highest current`

```markdown
## Problem

Poll interval, correction factor and highest current can only be changed with "Reconfigure", which also asks for the address and the API and checks the charger again. Home Assistant separates these: "Reconfigure" for how the device is reached, options ("Configure") for settings.

## Change

- New options (⚙ **Configure**): poll interval, correction factor and highest current. The charger is reloaded with the new settings (`OptionsFlowWithReload`); the charger is not queried for this.
- **Reconfigure** keeps the address and the API.
- The settings from the setup stay valid until the options are changed (options win over the setup data). Nothing is migrated.
- Diagnostics show the options.
- README and translations (en, de) updated.

## Compatibility

No breaking change: existing entries keep their settings and entity IDs. Only the place in the UI moves: the three settings are now under "Configure" instead of "Reconfigure". The initial setup is unchanged.

## Testing

- New `tests/test_options_flow.py`: form shows the current settings, saving reloads with the new poll interval, correction factor and limit, options win over the setup, minimum interval, diagnostics.
- `tests/test_config_flow.py`: reconfigure tests adjusted (only address and API).
- End-to-end test: options flow via the REST API (form values, poll interval 15 s in the diagnostics, corrected energy × 1.5, limit 32 A / 16 A); reconfigure only for the API.
- 330 tests on Home Assistant 2025.11 and 2026.10, end-to-end test on both; no errors of the integration in the Home Assistant log.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
