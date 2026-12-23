# Runde 19

Basis: upstream `main` `d8afd67` (Release 0.32.0).

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 53 | `feat/options-flow` | `main` `d8afd67` | `4029850` |
| 54 | `feat/discovery` | PR 53 | `77552f1` |

Test-Branch für den echten Charger: `test/discovery` (`43fba2e`) = PR 54 mit Version `0.32.0-test.discovery`.

Tests: 330 Unit-Tests grün auf HA 2025.11 und 2026.10 (vorher 324; 6 neu, 3 angepasst). E2E auf beiden Versionen grün (83 + 376 + 4 + 9 + 12 Checks), HA-Log ohne Fehler der Integration. Ruff: keine neuen Meldungen.

Vorgehen: PR 53 eröffnen; PR 54 erst nach dem Merge von PR 53 (Kette: beide ändern `config_flow.py`, Übersetzungen, README, E2E). Discovery-Tests: 344 Unit-Tests (14 neu), E2E +19 Checks.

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

---

## PR 54 – `feat/discovery`

Direktlink (nach Merge von PR 53): https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/discovery

**Titel:** `feat: find chargers in the network (zeroconf)`

```markdown
## Problem

A charger has to be added by entering its IP address or hostname. If the IP address changes (DHCP), the charger becomes unavailable until it is reconfigured.

## Change

- Chargers announce themselves via mDNS as `_http._tcp` with the properties `serial`, `friendly_name` and `manufacturer=go-e` (recorded from a charger with firmware 60.6). `manifest.json` matches these (`zeroconf`).
- A found charger is shown in Devices & services ("Discovered") with its name from the go-e app. The user enters the name used in the entity IDs (suggested: the name from the go-e app); the other settings use their defaults (API automatic) and can be changed in the options. The charger is checked as in the manual setup; the serial number of the API is the unique ID.
- A charger that is set up already is not offered again. If it was set up with an IP address and its address changes, the new address is stored and the charger is reloaded (discovery-update-info). A hostname, or an address with another port, is kept.
- Announcements without a serial number or with an IPv6 address only are ignored.
- README: discovery under Configuration and Known limitations (mDNS needed, older firmware may not announce itself).

## Compatibility

No breaking change. Existing entries are only changed in one case: set up with an IP address that is no longer the one of the charger. Chargers that do not announce themselves are added manually as before.

## Testing

- New `tests/test_discovery.py` (14 tests): add a found charger, port in the address, already configured, new IP address (with and without port), hostname kept, entry without unique ID, offered once, ignored announcements, cannot connect, name exists, serial number of the API wins.
- End-to-end test: a helper announces the simulated charger as the zeroconf integration does (properties of firmware 60.6). Checks: offered once, name from the go-e app, added with the name, API automatic → v2, not offered again, new IP address taken over and used.
- Announcement checked on a real charger (hardware v4, firmware 60.6) with `avahi-browse`.
- 344 tests on Home Assistant 2025.11 and 2026.10, end-to-end test on both; no errors in the Home Assistant log.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
