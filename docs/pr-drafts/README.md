# PR-Übersicht: Branch → PR → Reihenfolge

Regeln:
- **Ein Branch = ein PR.** Quelle immer `vistalba/<repo>:<branch>`, Ziel immer `cathiele/<repo>:main`.
- **Max. 2 PRs gleichzeitig offen pro Repo.** Nächste Runde erst nach Merge oder Feedback.
- Alle Branches basieren auf dem aktuellen Upstream-`main` und sind voneinander unabhängig (keine Konflikte). Falls der Maintainer zwischendurch etwas anderes merged: Branch vor dem Eröffnen auf `upstream/main` rebasen (sag mir Bescheid).

## Integration – `cathiele/homeassistant-goecharger`

| Runde | Nr. | Branch | PR-Titel | Zweck |
|---|---|---|---|---|
| 1 ✅ #122 gemergt | 1 | `fix/translations-url-placeholder` | `fix: hassfest error for URL in config flow description` | hassfest auf `main` wieder grün |
| 1 ✅ #123 gemergt | 2 | `ci/update-workflows` | `ci: update GitHub workflows` | CodeQL läuft wieder, aktuelle Actions |
| 2 ✅ #124 gemergt | 3 | `chore/modernize-hacs-json` | `chore: modernize hacs.json and validate it in CI` | HACS-Validierung |
| 2 ✅ #125 gemergt | 4 | `test/pytest-setup` | `test: add pytest setup with tests based on recorded charger data` | Testgrundlage |
| 3 ✅ #126 gemergt | 5 | `fix/options-flow-crash` | `fix: remove broken options flow hook` | Fehler 500 bei «Konfigurieren» (#116) |
| 3 ✅ #127 gemergt | 6 | `fix/unload-platforms` | `fix: unload sensor and switch platforms when unloading an entry` | Zombie-Entitäten |
| 4 ✅ #128 gemergt | 7 | `fix/sensor-missing-charger-data` | `fix: KeyError when a charger has no data yet` | Fixes #92 |
| 4 ✅ #129 gemergt | 8 | `fix/coordinator-dict-iteration` | `fix: RuntimeError 'dictionary changed size during iteration'` | Fixes #119, #72 |
| 5 ✅ #130 gemergt | 9 | `fix/service-handler-name-errors` | `fix: NameErrors in error paths of services and sensor setup` | Fehlerpfade der Services |
| 5 ✅ #131 gemergt | 10 | `fix/cable-lock-mode-string-input` | `fix: cable lock mode 1 ignored when passed as string` | Kabelverriegelung |
| 6 ✅ #132 gemergt | 11 | `fix/blocking-call-in-setup` | `fix: avoid blocking HTTP request in the event loop` | Blockierender Aufruf beim Start |
| 7 ✅ #133 gemergt | 12 | `refactor/per-entry-coordinator` | `refactor: one data update coordinator per charger` | «Nicht verfügbar» statt alter Werte, Log einmal statt alle 20 s, Scan-Intervall wirkt |
| 7 ✅ #134 gemergt | 13 | `feat/sensor-state-classes` | `feat: add state class to measurement sensors` | Langzeitstatistik für Spannung, Strom, Leistung, Temperatur |
| 8 ✅ #135 gemergt | 14 | `feat/config-flow-validation` | `feat: check the charger in the config flow` | Verbindung prüfen, Seriennummer als unique_id |
| 8 ✅ #136 gemergt | 15 | `refactor/base-entity-device-info` | `refactor: base entity with firmware and link in device info` | Firmware + Link auf Geräteseite |
| 8 ✅ #137 gemergt | 16 | `feat/service-validation` | `feat: report invalid service calls to the caller` | Fehlermeldungen statt stillem Log |
| 9 ✅ #138 gemergt | 17 | `feat/diagnostics` | `feat: add diagnostics` | Diagnose-Download: Rohstatus als Fixture, letzte Schreibbefehle |
| 9 ✅ #139 gemergt | 18 | `feat/entity-categories` | `feat: mark technical sensors as diagnostic` | Technische Sensoren unter «Diagnose» |
| 10 ✅ #140 gemergt | 19 | `chore/raise-minimum-ha-version` | `chore: raise minimum Home Assistant version to 2025.11 and test it` | HA 2022.11 → 2025.11, CI testet HA 2025.11 (Mindestversion) und latest |
| 11 ✅ #141 gemergt | 20 | `feat/device-serial-number` | `feat: show the serial number on the device page` | Seriennummer auf Geräteseite |
| 11 ✅ #142 gemergt | 21 | `refactor/runtime-data` | `refactor: keep the coordinator in the config entry` | runtime_data + Config-Entry im Coordinator |
| 11 ✅ #143 gemergt | 22 | `feat/exception-translations` | `feat: translate error messages` | Fehlermeldungen en/de |
| 12 ✅ #144 gemergt (0.29.0) | 23 | `feat/number-select-entities` | `feat: add number and select entities for the charger settings` | Max. Strom, abs. max. Strom, Ladelimit, Kabelverriegelung als Entitäten; höchster Strom 16/32 A + Reconfigure |
| 13 ✅ #145 gemergt | 24 | `chore/parallel-updates` | `chore: set PARALLEL_UPDATES on all platforms` | Silver: parallel-updates |
| 13 ✅ #146 gemergt | 25 | `feat/sensor-device-classes` | `feat: add device classes to the sensors` | Device-Classes, ENUM, Units (basiert auf #114) |
| 13 ✅ #147 gemergt | 26 | `feat/stop-mode-select` | `feat: add a select for the stop mode` | Stoppmodus setzen (#59, #78) |
| 13 ✅ #148 gemergt | 27 | `feat/has-entity-name` | `feat: translate entity names and add icons` | Namen en/de, Icons, IDs unverändert |
| 13 ✅ #149 gemergt | 28 | `feat/yaml-import` | `feat: import chargers from configuration.yaml into the UI` | YAML → Config-Entries, Repair-Issues |
| 13 ✅ #150 gemergt | 29 | `docs/readme-user-guide` | `docs: rewrite the README as a user guide` | README komplett neu |
| 14 ✅ #151 gemergt | 30 | `feat/disabled-by-default` | `feat: disable rarely needed diagnostic sensors by default` | Gold: entity-disabled-by-default |
| 15 ✅ #152 gemergt | 31 | `chore/goecharger-0.2.1` | `chore: update goecharger to 0.2.1` | Dezimalstellen, Temperatur «unbekannt» statt 0 °C, Fixes #60 |
| 16 ✅ #156 gemergt (Option 2) | 32 | `feat/aiogoecharger` | `feat: use the asynchronous library aiogoecharger` | Platinum: async-dependency; Werte unverändert |
| 17 ✅ #153 gemergt | 33 | `fix/sensor-display-precision` | `fix: show voltages and currents with fitting decimals` | Volt und gemessene Ströme 2 Dezimalstellen, Strom-Einstellungen 0 |
| 18 ✅ #154 gemergt | 34 | `fix/refresh-after-setting` | `fix: show a changed setting at once, also several in a row` | Zweite Änderung innert 10 s wurde erst nach 10 s angezeigt |
| 19 ✅ #155 gemergt | 35 | `fix/diagnostics-not-loaded` | `fix: diagnostics of a charger that is not set up` | Diagnose eines nicht eingerichteten Chargers: HTTP 500 |
| 20 ✅ #157 gemergt | 36 | `feat/api-v2` | `feat: API v2 of the charger, chosen per charger` | API v2, Einstellung pro Charger, Reparaturen |
| 20 ✅ #158 gemergt | 37 | `feat/detect-max-current` | `feat: highest current from the charger with the API v2` | 11/22 kW automatisch |
| 21 ✅ #159 gemergt | 38 | `test/end-to-end` | `test: end-to-end test with Home Assistant and simulated chargers` | E2E in GitHub Actions |
| 21 ✅ #160 gemergt | 39 | `feat/device-model-restart` | `feat: device model and restart button with the API v2` | Modell, Neustart (#40) |
| 22 ✅ #161 gemergt | 40 | `feat/phase-switching` | `feat: phase switching with the API v2` | 1/3 Phasen (Fixes #49) |
| 22 ✅ #162 gemergt | 41 | `feat/force-charging` | `feat: force charging with the API v2` | Laden erzwingen |
| 23 ⏳ #163 offen | 42 | `feat/charging-reason` | `feat: charging reason with the API v2` | Ladegrund |
| 24 ✅ #164 gemergt | 43 | `chore/dependabot` | `chore: Dependabot for the GitHub Actions` | Actions-Updates monatlich, unabhängig |
| 24 ⏸ Kette | 44 | `fix/charging-reasons-fw60.4` | `fix: charging reasons of firmware 60.4` | 6 neue Ladegründe |
| 25 ⏸ wartet auf Library 0.2.0 | 45 | `chore/aiogoecharger-0.2.0` | `chore: update aiogoecharger to 0.2.0` | Library-Update |
| 25 ⏸ Kette | 46 | `feat/charging-mode` | `feat: charging mode with the API v2` | Lademodus |
| 26 ⏸ Kette | 47 | `feat/eco-max-price` | `feat: highest price of the eco mode with the API v2` | Eco-Höchstpreis |
| 26 ⏸ Kette | 48 | `feat/pv-surplus` | `feat: PV surplus settings of the eco mode with the API v2` | PV-Überschuss |
| 27 ⏸ Kette | 49 | `feat/charging-details` | `feat: allowed current, charging duration and average power with the API v2` | Ladedetails |
| 27 ⏸ Kette | 50 | `feat/energy-by-source` | `feat: energy of the session by source with the API v2` | Energie nach Quelle |
| 28 ⏸ Kette | 51 | `feat/cable-lock-status` | `feat: state of the cable lock with the API v2` | Kabelverriegelung |
| 28 ⏸ Kette | 52 | `feat/wifi-signal-grid-frequency` | `feat: Wi-Fi signal and grid frequency with the API v2` | WLAN, Netzfrequenz |

Texte: [`round-1.md`](round-1.md), [`round-2.md`](round-2.md), [`round-3.md`](round-3.md), [`round-4.md`](round-4.md) (PR 6–11), [`round-5.md`](round-5.md) (PR 12–13), [`round-6.md`](round-6.md) (PR 14–16), [`round-7.md`](round-7.md) (PR 17–18), [`round-8.md`](round-8.md) (PR 19), [`round-9.md`](round-9.md) (PR 20–22), [`round-10.md`](round-10.md) (PR 23), [`round-11.md`](round-11.md) (PR 24–29, Kette), [`round-12.md`](round-12.md) (PR 30), [`round-13.md`](round-13.md) (PR 31), [`round-14.md`](round-14.md) (PR 32), [`round-15.md`](round-15.md) (PR 33), [`round-16.md`](round-16.md) (PR 34–35), [`round-17.md`](round-17.md) (PR 36–42, Kette), [`round-18.md`](round-18.md) (PR 43–52, Library 0.2.0). Library `vistalba/aiogoecharger`: [`aiogoecharger.md`](aiogoecharger.md). Triage offener PRs/Issues: [`triage.md`](triage.md).

**#122–#144 gemergt** (Upstream-`main` `bfa115d`, Release 0.29.0). Runde 13 ist eine Kette (ein Commit pro Branch): in Reihenfolge mergen; nach jedem Squash-Merge rebase ich den Rest. #145–#150 gemergt, Release 0.30.0.

Direktlink-Muster zum Eröffnen:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:<branch>?expand=1`

## Library – `cathiele/goecharger`

Unabhängig von der Integration, kann jederzeit eröffnet werden.

| Nr. | Branch | PR-Titel | Zweck |
|---|---|---|---|
| L1 | `ci/modernize-workflow` | `ci: run the test workflow again and test current Python versions` | CI lief nie (Branch `master` statt `main`); Python 3.10–3.13 |
| L2 | `fix/nrg-float-values` | `fix: keep decimals of voltage, current, power and power factor values` | Spannung 234.67 V statt 234 V (neuere Firmware) |
| L3 ✅ #21 gemergt | `fix/missing-temperature-values` | `fix: report temperatures as unknown when the charger does not send them` | «unbekannt» statt falscher 0 °C (FW 060.x) |
| L4 | `fix/null-temperature-values` | `fix: do not fail when a temperature sensor sends null` | Absturz bei `null` in `tma` (#60); bittet um PyPI-Release |

Texte: [`library.md`](library.md). Issue-Kommentare + Roadmap: [`issues.md`](issues.md). Zuerst L1+L2, L3 nach deren Merge (max. 2 offen).

Hinweis im PR: enthält dieselbe `requests`-Zeile wie Dependabot-PR #15 – beide sind konfliktfrei, #15 kann danach geschlossen werden.

Direktlink:
`https://github.com/cathiele/goecharger/compare/main...vistalba:goecharger:ci/modernize-workflow?expand=1`

## Nicht einreichen (im Fork bitte löschen)

Diese Branches würden vom Maintainer Änderungen an seinem Release-Ablauf verlangen:

| Branch | Grund |
|---|---|
| `chore/packaging-pyproject` | Maintainer müsste lokal das Tool `build` installieren, `publish.sh` ändert sich |
| `ci/publish-to-pypi` | Maintainer müsste auf PyPI «Trusted Publishing» einrichten; ohne Einrichtung schlägt der Job bei jedem GitHub-Release fehl |

Löschen: https://github.com/vistalba/goecharger/branches (Papierkorb-Symbol beim jeweiligen Branch).
