# Quality Scale: Stand der Integration (2026-12-23)

Basis: upstream `main` `d8afd67` (Release 0.32.0) plus Branch `feat/options-flow`.
Regeln: https://contributors.home-assistant.io/core/quality-scale/rules/ (54 Regeln).
✅ erfüllt · ⚠️ teilweise · ❌ Gap · ➖ Ausnahme (trifft nicht zu)

## Zusammenfassung

| Stufe | ✅ | ⚠️ | ❌ | ➖ |
|---|---|---|---|---|
| Bronze (20) | 15 | 1 | 0 | 4 |
| Silver (10) | 8 | 1 | 0 | 1 |
| Gold (21) | 19 | 0 | 0 | 2 |
| Platinum (3) | 2 | 0 | 1 | 0 |

Für **Silver** fehlt nur Testabdeckung (3 Module unter 95 %) und eine Abweichung bei der Abfrage (Bronze, siehe unten).
Für **Gold** zusätzlich Discovery (2 Regeln).

## Bronze

| Regel | Status | Bemerkung |
|---|---|---|
| action-setup | ✅ | Aktionen in `async_setup` registriert (nicht pro Eintrag). HA empfiehlt eine eigene `services.py`; liegt in `__init__.py` (nur Struktur). |
| appropriate-polling | ➖ | Standard 20 s, Minimum 10 s: passt. Aber das Intervall ist einstellbar; die Regel sieht das nicht vor. **Ausnahme (entschieden 2026-12-23):** Entfernen wäre ein Breaking Change. |
| brands | ✅ | Icon und Logo in `home-assistant/brands` unter `custom_integrations/goecharger`. |
| common-modules | ✅ | `coordinator.py`, `entity.py`. |
| config-flow | ✅ | |
| config-flow-test-coverage | ⚠️ | `config_flow.py` 98 %: 2 Zeilen ungetestet (Abbruch beim Import mit bereits eingerichtetem Charger, Debug-Zeile). |
| dependency-transparency | ✅ | `aiogoecharger` Open Source, auf PyPI, in GitHub Actions gebaut und veröffentlicht. |
| docs-actions | ✅ | README «Actions». |
| docs-conditions | ➖ | Keine Conditions. |
| docs-high-level-description | ✅ | |
| docs-installation-instructions | ✅ | |
| docs-removal-instructions | ✅ | README «Removal». |
| docs-triggers | ➖ | Keine Triggers. |
| entity-event-setup | ➖ | Keine eigenen Event-Abos (nur Coordinator). |
| entity-unique-id | ✅ | |
| has-entity-name | ✅ | |
| runtime-data | ✅ | `ConfigEntry.runtime_data` (nur YAML-Altbestand nutzt `hass.data`). |
| test-before-configure | ✅ | |
| test-before-setup | ✅ | `ConfigEntryNotReady` über ersten Refresh. |
| unique-config-entry | ✅ | Seriennummer als Unique ID. |

## Silver

| Regel | Status | Bemerkung |
|---|---|---|
| action-exceptions | ✅ | `ServiceValidationError` / `HomeAssistantError`, übersetzt. |
| config-entry-unloading | ✅ | |
| docs-configuration-parameters | ✅ | README beschreibt die Optionen (neu mit `feat/options-flow`). |
| docs-installation-parameters | ✅ | |
| entity-unavailable | ✅ | |
| integration-owner | ✅ | `@cathiele`. |
| log-when-unavailable | ✅ | Über den DataUpdateCoordinator: einmal beim Verlust, einmal bei Rückkehr. |
| parallel-updates | ✅ | Alle Plattformen. |
| reauthentication-flow | ➖ | Lokale API ohne Anmeldung. |
| test-coverage | ⚠️ | Gesamt 97 %, aber pro Modul: `diagnostics.py` 86 %, `sensor.py` 92 %, `repairs.py` 94 % (Regel: > 95 % je Modul). |

## Gold

| Regel | Status | Bemerkung |
|---|---|---|
| devices | ✅ | Modell, Firmware, Seriennummer, Link. |
| diagnostics | ✅ | Persönliche Daten geschwärzt. |
| discovery | ✅ | `feat/discovery` (PR 54). |
| discovery-update-info | ✅ | `feat/discovery`: neue IP wird übernommen. |
| docs-data-update | ✅ | |
| docs-examples | ✅ | |
| docs-known-limitations | ✅ | |
| docs-supported-devices | ✅ | |
| docs-supported-functions | ✅ | |
| docs-troubleshooting | ✅ | |
| docs-use-cases | ✅ | |
| dynamic-devices | ➖ | Ein Gerät pro Eintrag. |
| entity-category | ✅ | |
| entity-device-class | ✅ | |
| entity-disabled-by-default | ✅ | |
| entity-translations | ✅ | |
| exception-translations | ✅ | |
| icon-translations | ✅ | |
| reconfiguration-flow | ✅ | |
| repair-issues | ✅ | YAML veraltet, API v2 verfügbar, API antwortet nicht. |
| stale-devices | ➖ | Ein Gerät pro Eintrag. |

## Platinum

| Regel | Status | Bemerkung |
|---|---|---|
| async-dependency | ✅ | `aiogoecharger`. |
| inject-websession | ✅ | `async_get_clientsession`. |
| strict-typing | ❌ | Library: `py.typed` + mypy strict ✅. Integration: `config_flow.py`, `sensor.py`, `const.py` ohne Typen, kein mypy in CI. Core-Liste `.strict-typing` gilt nur für Core; für uns: mypy strict in CI. Grösster Aufwand. |

## `quality_scale.yaml`

hassfest prüft die Datei nur für Core-Integrationen. Für uns wäre sie Dokumentation: sinnvoll, sobald die Gaps geschlossen sind, damit neue PRs den Stand nicht verschlechtern.

## Vorschlag Reihenfolge

1. `test/coverage-per-module`: Tests für diagnostics, sensor, repairs, config_flow → Silver vollständig (bis auf die bewusste Polling-Abweichung).
2. `feat/discovery`: mDNS-Discovery inkl. Adress-Update → Gold.
3. `chore/strict-typing`: Typen + mypy strict in CI → Platinum.
4. `docs/quality-scale`: `quality_scale.yaml` mit diesem Stand.

---

# Analyse: Discovery (automatisch finden)

## Was der Charger ankündigt

Offiziell dokumentiert ist nichts (API v1/v2: nur die `cm*`-Keys, mit denen der Charger selbst einen Controller sucht). Belegt durch einen Mitschnitt (Homey-Forum, 2022, go-eCharger V4, Firmware 054.7):

```
avahi-browse -r _go-e_go-eCharger_V4._tcp
  hostname = [go-echarger_XXXXXX.local]
  port = [80]
  txt = ["serial=XXXXXX" "friendly_name=…" "manufacturer=go-e" "devicetype=go-eCharger_V4" "version=054.7" "protocol=2"]
```

Zusätzlich derselbe Eintrag als `_http._tcp`.

Keine der anderen go-e Integrationen (goecharger_mqtt, goecharger_api2) hat Discovery.

## Umsetzung in HA

- `manifest.json`: `"zeroconf": [{"type": "_http._tcp.local.", "properties": {"manufacturer": "go-e"}}]`. `_http._tcp` deckt alle Modelle ab; der Filter `manufacturer=go-e` verhindert Fehlalarme. Optional zusätzlich DHCP mit Hostname `go-echarger_*` für Charger ohne mDNS.
- `async_step_zeroconf`: Seriennummer aus TXT → `async_set_unique_id(serial)` → bereits eingerichtet? Dann Adresse aktualisieren (**discovery-update-info**) und abbrechen.
- Bestätigungsschritt: Karte «go-eCharger gefunden» in Geräte & Dienste; der Nutzer gibt nur den **Namen** ein (Teil der Entitäts-IDs, vorbelegt mit `friendly_name`), Rest mit Standardwerten (API automatisch). Verbindung wird wie beim manuellen Einrichten geprüft.

## Fallstricke

| Punkt | Lösung |
|---|---|
| Seriennummer in TXT = `sse` der API? | Muss am echten Charger geprüft werden. Sonst Abgleich über Status-Abfrage. |
| Eintrag mit **Hostname** statt IP | Nur aktualisieren, wenn die gespeicherte Adresse eine IP ist; Hostname behalten. |
| Alte Einträge ohne Unique ID (YAML-Import) | Bekommen die Seriennummer beim Start bereits (vorhanden). |
| Ältere Hardware/Firmware (API v1) kündigt evtl. nichts an | Dann bleibt manuelles Einrichten; nichts geht kaputt. |
| Mehrere Charger | Je Seriennummer eine Karte. |

Kein Breaking Change: Discovery bietet nur an, ändert bestehende Einträge nur bei der Adresse.

## Was ich von dir brauche

✅ Erledigt: Ankündigung am echten Charger (HW v4, FW 60.6) bestätigt: `_http._tcp`, TXT `serial`, `friendly_name`, `manufacturer=go-e`, `devicefamily=goecharger`, `devicetype=go-eCharger_V4`, `version=60.6`, `protocol=2`, `proto=4`; eigener Dienst `_go-e_go-eCharger._tcp` (Name länger als 15 Zeichen, daher nicht verwendet).

Ursprüngliche Bitte: Ein kurzer Nachweis am echten Charger (FW 60.6), z. B. auf einem Mac `dns-sd -B _http._tcp` bzw. Linux `avahi-browse -rt _http._tcp`. Oder ich baue einen Test-Branch, der gefundene Charger nur ins Log schreibt. Die TXT-Werte bitte ohne Seriennummer/Namen schicken.
