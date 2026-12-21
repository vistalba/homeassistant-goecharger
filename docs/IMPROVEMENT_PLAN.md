# go-eCharger Integration – Qualitäts-Review & Upstream-Plan

Stand: 2026-12-21 · Basis: `cathiele/homeassistant-goecharger@8a5defd` (v0.27.0, `goecharger==0.0.16`)
Referenzen: [HA Integration Quality Scale](https://contributors.home-assistant.io/core/quality-scale/), Skill `ha-integration-dev` (aurora-smart-home)

---

## 1. Ausgangslage

- ~950 Zeilen Code, 2 Plattformen (`sensor`, `switch`), 4 Services, Config-Flow **und** YAML parallel.
- Library `goecharger` (vom selben Maintainer) ist synchron (`requests`), API v1, schluckt Verbindungsfehler und liefert `car_status: "unknown"` als Fehler-Sentinel.
- Maintainer reagiert sporadisch (Merges 01/2025, 06/2025, 12/2026). → Kleine, isolierte PRs; max. 1–2 offen gleichzeitig.
- Keine Tests, kein Linter, CI-Actions veraltet.

## 2. Gefundene Bugs (heute schon fehlerhaft)

| # | Ort | Problem | Auswirkung |
|---|-----|---------|------------|
| B1 | `config_flow.py:21-24` | `OptionsFlowHandler` existiert nicht; Methode zusätzlich `async` + `@callback` | Klick auf «Konfigurieren» → Exception |
| B2 | `config_flow.py` | `scan_interval` wird abgefragt, aber nie verwendet (globaler Coordinator) | Einstellung wirkungslos |
| B3 | `__init__.py` (alle 4 Services, `except KeyError`) | Log nutzt undefinierte Variable `chargerName` | Unbekannter Charger-Name → `NameError` statt Fehlermeldung |
| B4 | `__init__.py:265` | `cableLockModeInput == 1` statt `cableLockMode` | String `"1"` setzt falschen Modus |
| B5 | `sensor.py:193` | Tippfehler `__LOGGER` | `NameError` im Fehlerpfad |
| B6 | `sensor.py:22` | `UnitOfEnergy.KILO_WATT = 'kW'` – Monkeypatch eines HA-Enums; Leistung als Energie-Einheit | Global wirksamer Seiteneffekt; falsche Einheitsklasse |
| B7 | `switch.py:113` / `:95` | `name` liefert Charger-Name statt «Charging allowed»; `device_info.name` nutzt `self.name` | Switch heisst wie das Gerät |
| B8 | `__init__.py:78-81` | `async_unload_entry` entlädt keine Plattformen | Reload/Entfernen hinterlässt Zombie-Entitäten |
| B9 | `__init__.py:127` | `goeCharger.requestStatus()` (blocking HTTP) im Event-Loop; zudem toter Code (`serial` default `"unknown"`) | Blockiert HA beim Start (YAML `host:`) |
| B10 | `sensor.py:245` / `switch.py:123` | `coordinator.data[name]` ohne Absicherung | `KeyError`, falls Charger beim Start offline |
| B11 | `__init__.py:94-99` | Fehler → alte Daten bleiben, Error-Log alle 20 s | Veraltete Werte ohne «unavailable», Log-Spam |
| B12 | `sensor.py` | Deprecated `state` / `unit_of_measurement` statt `native_*` | Deprecation, keine Einheitenumrechnung |

## 3. Quality-Scale-Einschätzung

Legende: ✅ erfüllt · ⚠️ teilweise · ❌ fehlt · ➖ nicht anwendbar (exempt)

### Bronze
| Regel | Status | Bemerkung |
|---|---|---|
| action-setup | ✅ | Services in `async_setup` |
| appropriate-polling | ✅ | 20 s, min. 10 s |
| brands | ✅ | `brands/custom_integrations/goecharger` vorhanden |
| common-modules | ❌ | kein `coordinator.py` / `entity.py` |
| config-flow | ⚠️ | vorhanden, aber YAML parallel, kein `data_description` |
| config-flow-test-coverage | ❌ | keine Tests |
| dependency-transparency | ⚠️ | PyPI + Open Source; Release nicht via CI gebaut |
| docs-actions | ⚠️ | Services nur via Beispiele |
| docs-high-level-description | ✅ | |
| docs-installation-instructions | ⚠️ | nur YAML/manuell, kein HACS/UI |
| docs-removal-instructions | ❌ | |
| entity-event-setup | ➖ | |
| entity-unique-id | ✅ | `{name}_{attribute}` |
| has-entity-name | ❌ | `entity_id` hart gesetzt |
| runtime-data | ❌ | `hass.data[DOMAIN]` global |
| test-before-configure | ❌ | Flow prüft Verbindung nicht |
| test-before-setup | ❌ | kein `ConfigEntryNotReady` |
| unique-config-entry | ❌ | gleicher Charger mehrfach anlegbar |

### Silver
| Regel | Status | Bemerkung |
|---|---|---|
| action-exceptions | ❌ | nur Logs, keine `ServiceValidationError` |
| config-entry-unloading | ❌ | B8 |
| docs-configuration-parameters | ❌ | |
| docs-installation-parameters | ⚠️ | |
| entity-unavailable | ❌ | B11 |
| integration-owner | ✅ | `@cathiele` |
| log-when-unavailable | ❌ | B11 |
| parallel-updates | ❌ | |
| reauthentication-flow | ➖ | keine Authentifizierung |
| test-coverage | ❌ | |

### Gold (Auswahl)
devices ⚠️ (kein sw_version/serial/configuration_url) · diagnostics ❌ · entity-category ❌ · entity-device-class ❌ (nur Energie) · entity-disabled-by-default ❌ (~50 Sensoren aktiv) · entity-translations ❌ · icon-translations ❌ · reconfiguration-flow ❌ · repair-issues ❌ · discovery ❌ · exception-translations ❌

### Platinum
❌ – Library synchron (`requests`). Nur via Library-Umbau (aiohttp) erreichbar → ausserhalb des Scopes.

**Realistisches Ziel: Silver vollständig, Gold teilweise.**

## 4. Leitplanken für die PRs

1. **Ein Thema pro PR**, Ziel < 200 Zeilen Diff (Refactor-PRs max. ~400).
2. **Keine Formatierungs-Änderungen** in Logik-PRs. Kein Massen-Reformat.
3. **Keine Version-Bumps** in `manifest.json` – macht der Maintainer.
4. Titel im bestehenden Stil: `fix: …`, `chore: …`, `feat: …`, `refactor: …`.
5. PR-Beschreibung: Problem → Lösung → Auswirkung für User (Breaking? Migration?) → Test.
6. **Rückwärtskompatibilität**: `unique_id`-Format (`{name}_{attr}`), Service-Namen und -Parameter bleiben. Bestehende Entity-IDs bleiben dank Entity-Registry erhalten.
7. Jeder PR basiert auf `upstream/main`, unabhängig mergebar, wo möglich. Abhängigkeiten explizit nennen.
8. Max. 2 offene PRs gleichzeitig; nächste erst nach Merge/Feedback.
9. **Vorab ein Roadmap-Issue** in Upstream eröffnen (diesen Plan kurz zusammengefasst) und die Grundsatzentscheide (Kap. 6) klären.

## 5. PR-Reihenfolge

### Phase 0 – Fundament (kein Verhalten geändert)

| PR | Titel | Inhalt | Rule |
|---|---|---|---|
| 0.1 | `chore: update CI workflows` | `actions/checkout@v4`, CodeQL v3 + Branch `master`→`main` (läuft heute nie), HACS-Action ergänzen | – |
| 0.2 | `chore: modernize hacs.json` | deprecated `domains` entfernen, `homeassistant`-Mindestversion setzen | – |
| 0.3 | `test: add pytest setup` | `pytest-homeassistant-custom-component`, `requirements_test.txt`, `tests/conftest.py`, 1 Smoke-Test für Config-Flow, Workflow `tests.yaml` | config-flow-test-coverage (Start) |

### Phase 1 – Bugfixes (klein, risikoarm, hohe Merge-Chance)

| PR | Titel | Bugs |
|---|---|---|
| 1.1 | `fix: options flow crash` | B1 – Methode entfernen (Options-Flow folgt in 3.6) |
| 1.2 | `fix: NameErrors in service handlers and sensor setup` | B3, B5 |
| 1.3 | `fix: cable lock mode for string input` | B4 |
| 1.4 | `fix: remove monkeypatch of UnitOfEnergy, use UnitOfPower` | B6 |
| 1.5 | `fix: switch entity name` | B7 |
| 1.6 | `fix: use native_value / native_unit_of_measurement` | B12 |
| 1.7 | `fix: avoid blocking I/O in async_setup` | B9 |
| 1.8 | `fix: unload platforms on config entry unload` | B8 (+ `await async_forward_entry_setups(entry, PLATFORMS)` statt 2× `create_task`) |

Jeweils mit Test, sobald 0.3 gemergt ist.

### Phase 2 – Architektur (Bronze/Silver-Kern)

| PR | Titel | Inhalt | Rules |
|---|---|---|---|
| 2.1 | `feat: validate connection and set unique id in config flow` | Status abfragen, Seriennummer als `unique_id`, `_abort_if_unique_id_configured`, Fehler `cannot_connect`, `data_description`-Texte | test-before-configure, unique-config-entry |
| 2.2 | `feat: import YAML configuration into config entries` | `async_step_import`; YAML-Charger werden automatisch als Config-Entries übernommen; Repair-Issue «YAML deprecated». Entity-IDs bleiben (gleiche `unique_id`). Legacy-`async_setup_platform` entfällt danach | config-flow, repair-issues |
| 2.3 | `refactor: per-entry coordinator in coordinator.py` | `GoeChargerCoordinator(config_entry=entry)`, eigenes `scan_interval` pro Charger, `UpdateFailed` bei `car_status == unknown`, `async_config_entry_first_refresh`, `entry.runtime_data` (typisiert) | common-modules, runtime-data, test-before-setup, entity-unavailable, log-when-unavailable; behebt B2, B10, B11 |
| 2.4 | `refactor: base entity with complete DeviceInfo` | `entity.py`, `DeviceInfo` (Serial, Firmware, `configuration_url`), Device-Identifier bleibt `(DOMAIN, name)` | common-modules, devices |
| 2.5 | `feat: has_entity_name` | Hart gesetzte `entity_id` entfernen. Bestehende Installationen unverändert; neue erhalten `sensor.<gerät>_<name>` | has-entity-name |
| 2.6 | `feat: service validation and exceptions` | `vol`-Schemas, `ServiceValidationError` (unbekannter Charger, ungültiger Wert), `HomeAssistantError` bei Kommunikationsfehler; `services.yaml` mit Selectors; Timeout/Fehler der Set-Calls abfangen | action-exceptions |
| 2.7 | `chore: set PARALLEL_UPDATES` | sensor `0`, switch `1` | parallel-updates |
| 2.8 | `test: raise coverage` | Coordinator, Setup/Unload, Services, Entities | test-coverage (> 95 %) |

→ **Silver erreicht.**

### Phase 3 – Entitäten & UX (Gold-Teil)

| PR | Titel | Inhalt | Rules |
|---|---|---|---|
| 3.1 | `refactor: sensors via EntityDescription` | `@dataclass(frozen=True, kw_only=True)`, `value_fn` (Korrekturfaktor sauber) – ohne Verhaltensänderung | – |
| 3.2 | `feat: device and state classes` | POWER, VOLTAGE, CURRENT, TEMPERATURE, POWER_FACTOR + `MEASUREMENT` → Langzeitstatistik | entity-device-class |
| 3.3 | `feat: entity categories and disabled-by-default` | Firmware, Serial, WLAN, Zeitzone → DIAGNOSTIC; Temp0–3, N-Leiter, Contactors → standardmässig deaktiviert (nur Neuinstallation) | entity-category, entity-disabled-by-default |
| 3.4 | `feat: entity translations and icons` | `translation_key`, `strings.json`/`translations/{en,de}.json`, `icons.json` | entity-translations, icon-translations |
| 3.5 | `feat: number/select entities for charger control` | `number`: max current, absolute max current, charge limit; `select`: cable lock mode. Services bleiben (später deprecaten) | – (grösster User-Nutzen) |
| 3.6 | `feat: options flow` | `scan_interval`, `correction_factor` änderbar | docs-configuration-parameters |
| 3.7 | `feat: reconfigure flow` | Host/IP ändern ohne Neuanlage | reconfiguration-flow |
| 3.8 | `feat: diagnostics` | Rohstatus, WLAN-SSID/Serial redacted | diagnostics |

### Phase 4 – Dokumentation (parallel, je kleiner PR)

README neu gliedern: HACS-Installation · Einrichtung via UI (alle Felder) · Optionen · Entitäten · Actions · Datenaktualisierung · Unterstützte Geräte (API v1, muss in der App aktiviert sein) · Bekannte Einschränkungen · Troubleshooting · Entfernen · Automations-Beispiele mit `action:` statt `service:`.
Docs-Anpassungen jeweils im selben PR wie die Funktionsänderung; grosser README-Umbau als eigener PR nach Phase 2.

### Ausserhalb des Scopes / später

- Async-Library (aiohttp, `inject-websession`) → Platinum; betrifft `cathiele/goecharger`.
- Library-Bump auf `0.1.0` (`energy_by_token`) – eigener kleiner PR, falls gewünscht.
- API v2 / neuere Hardware, Discovery (mDNS), `strict-typing`.

## 6. Entscheide, die der Maintainer treffen muss (im Roadmap-Issue)

1. **YAML**: Import + Deprecation (empfohlen) oder YAML beibehalten?
2. **has_entity_name**: Neue Installationen bekommen andere Entity-IDs (bestehende nicht). OK?
3. **HA-Mindestversion** (Vorschlag: 2025.1 → `runtime_data`, `frozen` EntityDescription, `config_entry` im Coordinator).
4. **Unique-ID der Config-Entry**: Seriennummer (empfohlen) statt frei gewähltem Namen.
5. **Services vs. number/select**: Services behalten und langfristig deprecaten?
6. **Tests/Linter** im Repo akzeptiert?

## 7. Aufwand & Ablauf

- Phase 0+1: ~11 PRs à 10–80 Zeilen.
- Phase 2: ~8 PRs, Kern 2.3 ist der grösste (~300 Zeilen).
- Phase 3: ~8 PRs.
- Arbeitsweise: alle Branches im Fork vorbereiten (`fix/…`, `feat/…`), lokal gegen `upstream/main` testen, sequenziell einreichen; nach jedem Merge die Folgebranches rebasen.
