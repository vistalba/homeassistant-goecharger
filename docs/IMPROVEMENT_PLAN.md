# go-eCharger – Qualitäts-Review & Upstream-Plan (v2)

Stand: 2026-12-21
Basis:
- Integration `cathiele/homeassistant-goecharger@8a5defd` (v0.27.0, pinnt `goecharger==0.0.16`)
- Library `cathiele/goecharger@dfa1a6a` (v0.1.0 auf PyPI, letzter Commit 2022)
- Forks: `vistalba/homeassistant-goecharger`, `vistalba/goecharger`

Referenzen: [HA Integration Quality Scale](https://contributors.home-assistant.io/core/quality-scale/), Skill [`ha-integration-dev`](https://github.com/vistalba/aurora-smart-home/tree/main/ha-integration-dev) (Fork von aurora-smart-home)

---

## 1. Ausgangslage

| | Integration | Library |
|---|---|---|
| Code | ~950 Zeilen, `sensor` + `switch`, 4 Services, Config-Flow **und** YAML | 1 Modul, synchron (`requests`), API v1 |
| Tests | keine | 2 Testdateien (nose2) |
| CI | hassfest, CodeQL (läuft nie: Branch `master` statt `main`), `checkout@v2` | Python 3.8, `checkout@v2`; läuft nie (Trigger `master`, Default-Branch `main`) |
| Offen | 30 Issues, 5 PRs | 2 Issues, 2 PRs |

**Maintainer-Aktivität:** Lange Pausen, aber **am 20.12.2026 aktiv** (Merge #120, Copilot-Review auf #100 angefordert). Guter Zeitpunkt für einen Anlauf – aber weiterhin nur kleine Häppchen.

**Community-Forks** mit relevanten Fixes: `mpw96/homeassistant-goecharger` (+ eigene Library `mpw96/goecharger@0.1.1`), `tloetzer/homeassistant-goecharger`. Wo möglich deren Arbeit übernehmen (mit `Co-authored-by`), statt neu zu schreiben.

## 2. Triage der offenen Issues & PRs

### 2.1 Integration – Issues

Legende Aktion: **schliessen** = Kommentar mit Verweis auf Fix, Maintainer um Schliessung bitten · **Fix** / **Feature** = im Plan · **Doku** = durch README-Überarbeitung · **Klären** = Reproduktion/Hardware nötig · **out** = ausserhalb Scope

| # | Thema | Ursache / Stand | Aktion → Branch |
|---|---|---|---|
| 116, (117) | Keine Verbindung ab HA 2026.2 | Ungültige Entity-IDs (Gross-/Sonderzeichen im Namen) | **schliessen** – gefixt durch #120 (slugify). Zusätzlich 500er im Options-Dialog → `fix/options-flow-crash` |
| 102 | Keine Verbindung ab HA 2025.1 | `TEMP_CELSIUS` entfernt | **schliessen** – gefixt durch #103 (v0.26.0) |
| 93 | Deprecated Constants | dito | **schliessen** – #103 |
| 65, 67 | `expected float … correction_factor` | gefixt in 0.25.2 (`dfeade4`) | **schliessen** |
| 113 | `No module named 'goecharger'` | Requirement-Installation fehlgeschlagen, keine Rückmeldung | **schliessen** nach Rückfrage |
| 119, 72 | `dictionary changed size during iteration` | Iteration über globales Dict mit `await` | **Fix** → `fix/coordinator-dict-iteration` (Sofortfix), endgültig durch `refactor/per-entry-coordinator` |
| 92 | `KeyError: 'Charger1'` | `coordinator.data[name]` ohne Absicherung | **Fix** → `fix/sensor-missing-charger-data` |
| 39, 41, 106 | «Unable to fetch» / `Expecting value` | Library schluckt/wirft Fehler uneinheitlich; Integration kennt kein «unavailable» | **Fix** → `lib: fix/request-error-handling` + `refactor/per-entry-coordinator` |
| 60 | `float() … NoneType` | Mapper in Library nicht robust | **Fix** → `lib: fix/status-mapper-none-values` |
| 84, 95 | Max. Strom setzen wirkt nicht (FW ≥ 042) | Integration setzt `amx`, Sensor liest `amp`; FW 042 spiegelt `amx` nicht mehr in `amp` | **Klären + Fix** → siehe 2.3 |
| 52 | Switch springt zurück | unklar | **Klären** (Debug-Log / Status-Dump anfordern) |
| 78 | kWh-Limit nicht in App sichtbar | API v1 `dwo` (0.1 kWh) wird von App/FW evtl. ignoriert | **Klären**, sonst **Doku** (bekannte Einschränkung) |
| 69 | Temperaturen vertauscht? | Mapping `tma`-Array unbekannt | **Klären** (go-e-Doku), evtl. **Doku** |
| 59 | `stop_mode` setzen | Library hat `setAutoStop` | **Feature** → `feat/select-entities` |
| 80 | Charger neu starten | API-v1-Unterstützung prüfen | **Klären**, ggf. `feat/restart-button` |
| 32 | PV-Überschussladen | per Automation lösbar | **Doku** (Beispiel mit `number`-Entität) |
| 50, 83, 57 | `car_status` in Automationen / Darstellung | ENUM-Device-Class fehlt, Doku | **Fix** (`feat/sensor-device-classes`) + **Doku** |
| 42 | Charger nicht immer erreichbar | | **Doku** + «unavailable»-Handling |
| 70, 77 | Gemini / CM2: nur Teilfunktion | API v1 muss aktiviert sein | **Doku** (unterstützte Geräte) |
| 40, 49 | API v2, Phasenumschaltung | nur API v2 | **out** (eigenes Projekt, siehe Kap. 8) |
| 101 | «Still maintained?» | | Beantwortet durch Roadmap-Issue |

### 2.2 Integration – offene PRs

| PR | Inhalt | Bewertung | Empfehlung |
|---|---|---|---|
| #114 (fhuebner) | `UnitOf*`, Device-Classes, `None` statt `''`, ENUM für `car_status` | Beste Variante; behebt Monkeypatch `UnitOfEnergy.KILO_WATT`. ENUM ohne `options` ist unvollständig | **Unterstützen**: Review mit Hinweis auf `options` für ENUM; Rebase auf `main` anbieten. Falls Autor nicht reagiert: übernehmen mit Co-Author |
| #94 (Zoltan-Fehervari) | `''` → `None` | Teilmenge von #114 | Als «superseded by #114» markieren lassen |
| #100 (mpw96) | Deprecated Units + checkout v3 | Grösstenteils durch #103 erledigt; Copilot bemängelt v3 | Als «superseded» markieren lassen; CI-Teil → `ci/update-workflows` |
| #91 (chises) | `setTmpMaxCurrent` → `setMaxCurrent` (`amx`→`amp`) | Funktioniert, aber `amp` schreibt Flash bei jeder Änderung (Verschleiss bei PV-Regelung) | **Nicht** so mergen – Lösung siehe 2.3 |
| #86 (yannik1015) | Options-Flow implementiert + Update-Listener | Grundidee gut; nutzt deprecated `async_forward_entry_setup`, Konflikte | Basis für `feat/options-flow` (Co-Author), nach Coordinator-Refactor |

### 2.3 Spezialfall «Max. Strom» (#84, #95, #91, lib #16, lib PR #17)

- `amx` = temporär, kein Flash-Schreiben (bewusst so gewählt, PR #56 «no-flash-writing»). `amp` = persistent, Flash.
- Ab FW 042 übernimmt der Charger `amx` nicht mehr in `amp`; ob `amx` selbst noch wirkt, ist widersprüchlich berichtet.
- `mpw96` löst es mit zwei Services (temporär `amx` + persistent `amp`).

**Vorschlag:**
1. Library: `amx` im Status mappen (`charger_temporary_max_current`) → `lib: feat/map-amx-status` (Idee aus lib PR #17, ohne dessen Massen-Reformat).
2. Integration: Sensor für `amx`; `set_max_current` bleibt `amx`; neuer Parameter/Service für persistentes `amp` → `feat/max-current-persistent-option`.
3. **Vor Umsetzung mit realer Hardware (FW 041 vs. ≥ 042) verifizieren.** → Testgerät nötig.

### 2.4 Library – Issues & PRs

| # | Thema | Aktion |
|---|---|---|
| Issue 16 | FW 042 `amx`/`amp` | siehe 2.3 |
| Issue 18 | HA-Deprecation-Warnung | gehört zur Integration, erledigt durch #103 → **schliessen** |
| PR 15 (dependabot) | `requests` 2.22 → 2.31 (Security) | Ersetzen durch `chore/packaging-pyproject` (Mindestversion statt Pin) |
| PR 17 (veista) | `amx` + Massen-Reformat | Inhalt in `feat/map-amx-status` übernehmen (Co-Author), Reformat weglassen |

### 2.5 Befunde aus echten Daten (`tools/fixtures/`)

| Aufnahme | Befund | Folge |
|---|---|---|
| v3, FW 60.6, idle | Kein `tmp`/`tma` im Status → Library meldet **alle Temperaturen als 0 °C** (falsch statt «unbekannt») | `lib: fix/missing-temperature-values` (→ `None`), Integration zeigt dann «unknown» |
| v3, FW 60.6, idle | Spannungen kommen als Float (234.67), Library schneidet seit 2019 per `int()` ab (234) – kein Regress, betrifft auch Strom/Leistung/Leistungsfaktor | ✅ `lib: fix/nrg-float-values` (Ganzzahlen alter Firmware bleiben identisch). Skalierung mit `charging`-Aufnahme bestätigt (234.36 V × 5.8 A × 0.949 ≈ 1.3 kW); FW 60.6 sendet nur Spannung und Leistungsfaktor als Float |
| v3, FW 60.6, idle + connected | `amx = 0` (nicht gesetzt), `amp = 6`; `connected` = `car 3` («Waiting for vehicle»), sonst identisch | Basis für Analyse #84/#95 – Aufnahme beim Laden mit gesetztem `amx` nötig |
| v3, FW 60.6, charging | `amx` springt beim Ladestart von 0 auf 6 (= `amp`) | — |
| v3, FW 60.6, charging_amx10 | `set_max_current` 10 A → `amx` = `amp` = 10, gemessen 9.6 A: **funktioniert auf v3/FW 60.6**. #84 betrifft vermutlich nur HW v2/FW 042 | Kommentar in #84; PR #91 (`amp` = Flash) nicht nötig für v3 |
| v3, FW 60.6, charging_amx10 | `fsp` 1→0, `pha` 57→63: Wechsel von 1- auf 3-phasig | `fsp` = «force single phase»; Basis für #49 (prüfen, ob per API v1 setzbar) |
| v3, FW 60.6, idle | Feld `fsp` vorhanden (Phasenumschaltung?) | prüfen, ob #49 via API v1 auf v3 möglich ist |

## 3. Eigene Code-Befunde (zusätzlich zu den Issues)

| # | Ort | Problem | Branch |
|---|---|---|---|
| B1 | `config_flow.py:21-24` | `OptionsFlowHandler` existiert nicht; `async` + `@callback` → 500er beim «Konfigurieren» | `fix/options-flow-crash` |
| B2 | `config_flow.py` | `scan_interval` wird nie verwendet | `refactor/per-entry-coordinator` |
| B3 | `__init__.py` (4× `except KeyError`) | undefinierte Variable `chargerName` → `NameError` | `fix/service-handler-name-errors` |
| B4 | `__init__.py:265` | `cableLockModeInput == 1` statt `cableLockMode` | `fix/cable-lock-mode-string-input` |
| B5 | `sensor.py:193` | Tippfehler `__LOGGER` | `fix/service-handler-name-errors` |
| B6 | `sensor.py:22` | Monkeypatch `UnitOfEnergy.KILO_WATT` | PR #114 |
| B7 | `switch.py:113` / `:95` | Switch-Name = Gerätename | `fix/switch-entity-name` |
| B8 | `__init__.py:78-81` | Plattformen werden beim Entladen nicht entladen | `fix/unload-platforms` (vgl. tloetzer) |
| B9 | `__init__.py:127` | Blocking HTTP im Event-Loop (YAML `host:`), toter Code | `fix/blocking-call-in-setup` |
| B10 | `__init__.py:94-99` | Fehler → veraltete Daten, Log-Spam alle 20 s | `refactor/per-entry-coordinator` |
| B11 | `sensor.py` | deprecated `state` / `unit_of_measurement` | `fix/sensor-native-value` |
| L1 | lib `__setParameter` | kein Timeout, keine Fehlerbehandlung | `lib: fix/request-error-handling` |
| L2 | lib `requestStatus` | Fehler werden geschluckt (`{}` → `car_status: unknown`) | `lib: fix/request-error-handling` |

## 4. Quality-Scale-Status (Integration)

✅ erfüllt · ⚠️ teilweise · ❌ fehlt · ➖ exempt

**Bronze:** action-setup ✅ · appropriate-polling ✅ · brands ✅ · common-modules ❌ · config-flow ⚠️ · config-flow-test-coverage ❌ · dependency-transparency ⚠️ (Library-Release nicht via CI) · docs-actions ⚠️ · docs-high-level-description ✅ · docs-installation-instructions ⚠️ · docs-removal-instructions ❌ · entity-event-setup ➖ · entity-unique-id ✅ · has-entity-name ❌ · runtime-data ❌ · test-before-configure ❌ · test-before-setup ❌ · unique-config-entry ❌

**Silver:** action-exceptions ❌ · config-entry-unloading ❌ · docs-configuration-parameters ❌ · docs-installation-parameters ⚠️ · entity-unavailable ❌ · integration-owner ✅ · log-when-unavailable ❌ · parallel-updates ❌ · reauthentication-flow ➖ · test-coverage ❌

**Gold (Auswahl):** devices ⚠️ · diagnostics ❌ · entity-category ❌ · entity-device-class ❌ · entity-disabled-by-default ❌ · entity-translations ❌ · icon-translations ❌ · reconfiguration-flow ❌ · repair-issues ❌

**Platinum:** ❌ – nur mit async-Library (Kap. 8).

**Ziel: Silver vollständig, Gold teilweise.**

## 5. Leitplanken

1. **Erst Issues/PRs prüfen, dann entwickeln.** Vor jedem Branch: gibt es ein Issue, einen offenen PR oder einen Fork-Commit dazu? Wenn ja: verlinken (`Fixes #…`), übernehmen (Co-Author) oder kommentieren statt duplizieren.
2. **Ein Thema pro PR**, Ziel < 200 Zeilen Diff (Refactors max. ~400). Keine Formatierungs-Änderungen in Logik-PRs.
3. **Keine Version-Bumps / Releases** – macht der Maintainer. **Keine Änderungen, die vom Maintainer zusätzliche Arbeit verlangen** (Release-Ablauf, PyPI-/Repo-Einstellungen).
4. Titel im bestehenden Stil: `fix: …`, `feat: …`, `refactor: …`, `chore: …`, `ci: …`, `test: …`, `docs: …`.
5. PR-Beschreibung: Problem → Lösung → User-Auswirkung (Breaking? Migration?) → Test → verlinkte Issues.
6. Rückwärtskompatibilität: `unique_id`-Format `{name}_{attr}`, Service-Namen/-Parameter, Library-API bleiben.
7. Jeder PR basiert auf `upstream/main` (gilt auch für die Library), unabhängig mergebar; Abhängigkeiten explizit nennen.
8. Max. 2 offene PRs pro Repo gleichzeitig.

### Branch-Konvention

`<typ>/<kurzbeschreibung-in-kebab-case>` – Typ: `fix`, `feat`, `refactor`, `chore`, `ci`, `test`, `docs`.
Ein Branch = ein PR. Gleiche Namen in beiden Repos vermeiden (Library-Branches im Plan mit `lib:` markiert; im Repo ohne Präfix).

## 6. Plan

### Phase 0 – Triage & Kommunikation (kein Code)

| Schritt | Inhalt |
|---|---|
| 0.1 | **Roadmap-Issue** in `cathiele/homeassistant-goecharger`: Ziele, PR-Reihenfolge, Entscheide aus Kap. 7, Angebot als Co-Maintainer. Beantwortet #101 |
| 0.2 | Kommentare in erledigten Issues mit Verweis auf Fix (#116/#117 → #120, #102/#93 → #103, #65/#67 → 0.25.2, lib #18) – Bitte um Schliessung |
| 0.3 | Reviews zu #114 (unterstützen), #94/#100 (superseded), #91 (Flash-Problem, Alternativvorschlag) |
| 0.4 | Bei Klären-Issues (#52, #78, #69, #84, #95) um Debug-Logs / `/status`-Dump bitten |

### Phase 1 – Fundament (beide Repos, kein Verhalten geändert) — ✅ Integration gemergt

| Repo | Branch | Inhalt | Status |
|---|---|---|---|
| Int | `ci/update-workflows` | CodeQL auf `main`, codeql-action v4, Autobuild entfernt; `checkout@v7` | gepusht |
| Int | `chore/modernize-hacs-json` | `domains` entfernen (HACS-Validierung schlägt sonst fehl), `homeassistant: 2022.11.0` (tatsächliche Mindestversion), HACS-Workflow | gepusht |
| Int | `test/pytest-setup` | `pytest-homeassistant-custom-component`, Tests für Config-Flow + Setup (Ist-Verhalten), Workflow | gepusht, CI grün |
| Lib | `ci/modernize-workflow` | Trigger `main`, Python 3.10–3.13, `checkout@v7`/`setup-python@v7`, `requests==2.31.0` (identisch zu PR #15 → konfliktfrei) | gepusht, lokal 3.10/3.12/3.13 grün |
| Lib | ~~`chore/packaging-pyproject`~~ | verworfen: Maintainer müsste Release-Werkzeug ändern | nicht einreichen |
| Lib | ~~`ci/publish-to-pypi`~~ | verworfen: Maintainer müsste PyPI-Einstellung ändern; dependency-transparency bleibt ⚠️ | nicht einreichen |

### Phase 2 – Integration: Sofort-Bugfixes (unabhängig von Library) — ✅ gemergt (#126–#132)

| Branch | Behebt | Verifikation |
|---|---|---|
| `fix/translations-url-placeholder` | hassfest ist auf `main` **rot** (URL in Übersetzung) | Fork-CI |
| `fix/options-flow-crash` | B1, Teil von #116 | pyflakes |
| `fix/service-handler-name-errors` | B3, B5 | pyflakes |
| `fix/cable-lock-mode-string-input` | B4 | Review |
| `fix/coordinator-dict-iteration` | #119, #72 | Review |
| `fix/sensor-missing-charger-data` | #92 | Test: vorher `KeyError`, nachher `unavailable` |
| `fix/blocking-call-in-setup` | B9 | Review |
| `fix/unload-platforms` | B8 (Basis: tloetzer, Co-Author) | Test: vorher bleiben Entitäten aktiv, nachher sauber entladen + Reload |

Alle Branches basieren auf `upstream/main`, mergen untereinander konfliktfrei und bestehen zusammen die Tests.

**Bewusst zurückgestellt (wären nicht ohne Verhaltensänderung möglich):**
- `fix/sensor-native-value` (B11): Mit `native_value` prüft HA bei `state_class=''` jeden Sensor auf Zahlenwerte → Text-Sensoren (`car_status` …) würden fehlschlagen. Erst nach PR #114 (`''` → `None`) als kleiner Folge-PR.
- `fix/switch-entity-name` (B7): Ändert den Anzeigenamen des Switches. Wird mit `feat/has-entity-name` (Phase 4) gelöst.
- PR #114 (B6, Device-Classes): ändert Einheiten-Attribute/History-Darstellung → per Review begleiten, nicht selbst einreichen.

**Fork-CI:** HACS-Validierung meldet im Fork nur «Issues deaktiviert» und «keine Topics» – im Upstream erfüllt.

**Empfohlene Einreichungs-Reihenfolge** (max. 2 offen):
1. `fix/translations-url-placeholder` + `ci/update-workflows` (CI wieder grün)
2. `chore/modernize-hacs-json` + `test/pytest-setup`
3. `fix/options-flow-crash` + `fix/unload-platforms`
4. `fix/sensor-missing-charger-data` + `fix/coordinator-dict-iteration`
5. `fix/service-handler-name-errors` + `fix/cable-lock-mode-string-input`
6. `fix/blocking-call-in-setup`

Library parallel: nur `ci/modernize-workflow`. Vollständige Übersicht: `docs/pr-drafts/README.md`.

### Phase 3 – Library: Fixes & Release (parallel zu Phase 2)

| Branch | Inhalt | Issues |
|---|---|---|
| `fix/request-error-handling` | Timeout für Set-Calls; eigene Exceptions (`GoeChargerConnectionError`, `GoeChargerApiError`); **neue** Methode mit Exceptions, `requestStatus()` bleibt kompatibel | #39, #41, #106 |
| `fix/status-mapper-none-values` | `None`-sichere Konvertierung | #60 |
| `feat/map-amx-status` | `amx` → `charger_temporary_max_current` (Co-Author veista) | lib #16, lib PR 17 |
| `feat/type-hints` | Typisierung, `py.typed` | Vorbereitung strict-typing |

→ Release durch Maintainer (z. B. 0.2.0). Danach in der Integration: `chore/bump-goecharger-library`.

### Phase 4 – Integration: Architektur (Bronze/Silver-Kern)

| Branch | Inhalt | Rules / Issues |
|---|---|---|
| `feat/config-flow-validation` | Verbindung prüfen, Seriennummer als `unique_id`, `already_configured`, `cannot_connect`, `data_description` | test-before-configure, unique-config-entry |
| `feat/yaml-import` | `async_step_import`, Repair-Issue «YAML deprecated»; Entity-IDs bleiben (gleiche `unique_id`). Basis: tloetzer «entities for YAML» | config-flow, repair-issues |
| `refactor/per-entry-coordinator` | `coordinator.py`, Coordinator pro Charger mit `config_entry`, eigenes `scan_interval`, `UpdateFailed`, `async_config_entry_first_refresh`, typisiertes `runtime_data` (nutzt Library-Exceptions) | common-modules, runtime-data, test-before-setup, entity-unavailable, log-when-unavailable; #119, #39, #41, #106, #42; B2, B10 |
| `refactor/base-entity-device-info` | `entity.py`, `DeviceInfo` (Serial, Firmware, `configuration_url`) | devices |
| `feat/has-entity-name` | hart gesetzte `entity_id` entfernen (bestehende Installationen unverändert) | has-entity-name |
| `feat/service-validation` | `vol`-Schemas, `ServiceValidationError` / `HomeAssistantError`, Selectors in `services.yaml` | action-exceptions |
| `chore/parallel-updates` | `PARALLEL_UPDATES` | parallel-updates |
| `test/increase-coverage` | > 95 % | test-coverage |

→ **Silver erreicht.**

### Phase 5 – Integration: Entitäten & UX (Gold-Teil)

| Branch | Inhalt | Rules / Issues |
|---|---|---|
| `refactor/sensor-entity-descriptions` | `EntityDescription` (`frozen=True, kw_only=True`), `value_fn` | – |
| `feat/sensor-state-classes` | `MEASUREMENT`, ENUM-`options` für `car_status`/`stop_mode`/… (ergänzt #114) | entity-device-class; #50, #83, #57 |
| `feat/entity-categories` | DIAGNOSTIC + disabled-by-default (nur Neuinstallationen) | entity-category, entity-disabled-by-default |
| `feat/entity-translations` | `translation_key`, `strings.json`, en/de, `icons.json` | entity-translations, icon-translations |
| `feat/number-entities` | max. Strom, abs. max. Strom, Ladelimit (Services bleiben) | #32, #57 |
| `feat/max-current-persistent-option` | `amx`-Sensor + persistente Variante (`amp`) – erst nach Hardware-Test | #84, #95, #91 |
| `feat/select-entities` | Kabelverriegelung, Stop-Modus | #59 |
| `feat/options-flow` | `scan_interval`, `correction_factor` (Basis PR #86, Co-Author) | docs-configuration-parameters |
| `feat/reconfigure-flow` | Host/IP ändern | reconfiguration-flow |
| `feat/diagnostics` | Rohstatus, Serial/SSID redacted | diagnostics |
| `feat/restart-button` | nur falls API v1 es unterstützt | #80 |
| `chore/brand-assets-in-repo` | `custom_components/goecharger/brand/icon.png` (HACS-Hinweis; Fallback auf brands-Repo funktioniert) | brands |
| `chore/manifest-categories` | Kategorien im Manifest (HACS-Hinweis) | – |

### Phase 6 – Dokumentation (laufend)

- Doku-Anpassung jeweils im selben PR wie die Funktion.
- `docs/readme-restructure` nach Phase 4: HACS-Installation · Einrichtung via UI · Optionen · Entitäten · Actions · Datenaktualisierung · **Unterstützte Geräte** (HW v2/v3/v4, Gemini; API v1 aktivieren) (#70, #77) · **Bekannte Einschränkungen** (API v1, `dwo`, FW 042) (#78) · Troubleshooting (#39, #41, #42) · Entfernen · Automations-Beispiele mit `action:` inkl. PV-Überschuss und `car_status` (#32, #50, #83).

## 7. Entscheide für den Maintainer (im Roadmap-Issue)

1. YAML: Import + Deprecation (empfohlen) oder beibehalten?
2. `has_entity_name`: Neue Installationen erhalten andere Entity-IDs (bestehende nicht). OK?
3. HA-Mindestversion (Vorschlag 2025.1).
4. Config-Entry-`unique_id`: Seriennummer statt Name.
5. Max. Strom: `amx` (temporär) als Standard + optional `amp` (persistent)?
6. Services langfristig zugunsten `number`/`select` deprecaten?
(Release-Prozess und Tests entfallen: kein Mehraufwand für Maintainer bzw. bereits gemergt.) Entwurf: `docs/pr-drafts/issues.md`.

## 8. Ausserhalb des Scopes / später

- **API v2** (#40, #49 Phasenumschaltung, korrektes `dwo`): neue Library-Klasse oder separate Integration – erst nach Abschluss Phase 5 und Maintainer-Entscheid.
- **Async-Library** (aiohttp, `inject-websession`) → Platinum.
- Discovery (mDNS), `strict-typing` der Integration.

## 9. Ablauf

1. Phase 0 sofort (nur Kommentare/Issue).
2. Phasen 1–3 parallel (Integration und Library sind unabhängig), je max. 2 offene PRs pro Repo.
3. Phase 4 startet, sobald Tests (Phase 1) gemergt sind; `refactor/per-entry-coordinator` idealerweise nach Library-Release.
4. Alle Branches im Fork vorbereiten, nach jedem Merge die Folgebranches auf `upstream/main` rebasen.
5. Benötigt: Testgerät (FW-Version notieren) für #84/#95/#52/#78.
