# Runde 19

Basis: upstream `main` `d8afd67` (Release 0.32.0).

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 53 | `feat/options-flow` | `main` `d8afd67` | `4029850` |
| 54 | `feat/discovery` | `main` `709e214` | `92dc9e1` |
| 55 | `test/coverage-per-module` | `main` `d8afd67` | `a7cb775` |
| 56 | `fix/yaml-correction-factor` | `main` `d8afd67` | `5b564a3` |
| 57 | `docs/quality-scale` | PR 54 | `40c6c70` |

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

---

## PR 55 – `test/coverage-per-module`

Unabhängig (nur `tests/`), jederzeit eröffnen. Auch zusammen mit PR 53/54 geprüft: 355 Tests grün, alle Module > 95 %.

Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:test/coverage-per-module

**Titel:** `test: every module covered by more than 95 %`

```markdown
## Problem

The Home Assistant quality scale asks for a test coverage above 95 % for every module (silver), and a full coverage of the config flow including error recovery (bronze). Overall the coverage is 97 %, but `diagnostics.py` (86 %), `sensor.py` (92 %) and `repairs.py` (94 %) are below, and the config flow misses two error paths.

## Change

Tests only, no change of the integration. New `tests/test_edge_cases.py` and one test in `tests/test_api_version.py`:

- Diagnostics: the serial number is replaced in texts, lists and objects; secrets and addresses are hidden.
- Repairs: a charger removed before or while the repair is open aborts the repair.
- Platforms from `configuration.yaml`: nothing added without a charger; the correction factor of a charger is used.
- An invalid correction factor of an entry is treated as 1.0.
- Config flow: a device that answers without the state of a car is not added; reconfigure to an API the charger does not have shows the reason.

| Module | Before | After |
|---|---|---|
| `diagnostics.py` | 86 % | 100 % |
| `sensor.py` | 92 % | 97 % |
| `repairs.py` | 94 % | 100 % |
| `config_flow.py` | 98 % | 100 % |
| Total | 97 % | 99 % |

Not covered: an `except` block in `sensor.py` that cannot be reached, the reload of an entry with "automatic" when the API changes (`coordinator.py`) and an invalid correction factor in `configuration.yaml` (`__init__.py`); all three modules stay above 95 %.

## Compatibility

Tests only.

## Testing

335 tests on Home Assistant 2025.11 and 2026.10.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 56 – `fix/yaml-correction-factor`

Unabhängig, jederzeit eröffnen; kein Konflikt mit PR 53–55. Gefunden beim Erhöhen der Testabdeckung (nicht erreichbarer `except`-Block).

Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/yaml-correction-factor

**Titel:** `fix: corrected energy of chargers from configuration.yaml`

```markdown
## Problem

`configuration.yaml` has the correction factor of a charger in the list `chargers` as text (`"1.0"` by default). A charger that cannot be imported into the UI (e.g. offline at the start) is set up from `configuration.yaml` as before. Its sensors multiplied the energy with this text: `energy_total_corrected` and `current_session_charged_energy_corrected` failed with `TypeError: can't multiply sequence by non-int of type 'float'` and showed no value.

The code had a `try`/`except` with the warning "can't parse correctionFactor. Using 1.0", but the conversion to a number was missing, so the `except` could never be reached.

Chargers set up in the UI and the legacy `host:` option are not affected: there the factor is converted.

## Change

Convert the correction factor to a number, as the warning intended. An invalid factor is 1.0 (with the existing warning).

## Compatibility

No breaking change. Only the two corrected sensors of chargers set up from `configuration.yaml` change: they show a value instead of an error.

## Testing

- New test: a charger from `configuration.yaml` that is offline at the start and answers later; the corrected sensors are the energy × 1.5, and × 1.0 with an invalid factor (warning logged). It fails without the fix with the `TypeError` above.
- 326 tests on Home Assistant 2025.11 and 2026.10; end-to-end test green.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 57 – `docs/quality-scale`

Baut auf PR 54 (#179) auf; eröffnen nach dem Merge von #176, #178 und #179 (die Datei nennt Optionen, Discovery und Testabdeckung als erfüllt). Nach dem Merge von #179 auf `main` umhängen.

Direktlink: https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:docs/quality-scale

**Titel:** `docs: status of the quality scale rules in quality_scale.yaml`

```markdown
## Problem

The integration follows the Home Assistant Integration Quality Scale, but the status of the rules is nowhere written down. Contributors cannot see which rules are met, which do not apply and what is missing, and a change can break a rule unnoticed.

## Change

- `custom_components/goecharger/quality_scale.yaml` with all 54 rules, as in Home Assistant core:
  - 47 `done`
  - 6 `exempt` with the reason: poll interval can be set (removing it would be a breaking change), no conditions, no triggers, no event subscriptions, no credentials, one charger per entry (dynamic and stale devices)
  - 1 `todo`: `strict-typing`
- `tests/test_quality_scale.py`: every rule is listed once, the status is valid, `exempt` has a reason.

With #176 (options), #178 (test coverage) and #179 (discovery), Bronze, Silver and Gold are met.

## Compatibility

Documentation and a test only. hassfest accepts the file; it checks it only for integrations in Home Assistant core.

## Testing

346 tests on Home Assistant 2025.11 and 2026.10; hassfest green.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
