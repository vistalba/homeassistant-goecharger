# Konzept: `aiogoecharger` und API v2

Stand: 2026-12-22 · Status: Library umgesetzt (Branch `feat/async-client` in `vistalba/aiogoecharger`), Integration I1 umgesetzt (Branch `feat/aiogoecharger`, PR 32)

## Ziel

- Neue async Library **`aiogoecharger`** für die lokale HTTP-API **v1 und v2** des go-eChargers.
- Die Integration stellt in kleinen PRs auf diese Library um, **ohne Breaking Change**.
- Danach kommen die v2-Funktionen: Modellerkennung, Umschaltung 1/3 Phasen (#49), Neustart. Damit ist #40 erledigt.
- Kein synchroner Kompatibilitätsmodus. Wer die alte API braucht, nutzt weiter `goecharger==0.0.16`.

## Repository und Releases

| Punkt | Entscheid |
|---|---|
| Repo | Fork `vistalba/goecharger`, umbenannt in `vistalba/aiogoecharger` (GitHub leitet die alte URL weiter, die Historie bleibt) |
| Paket / Modul | `aiogoecharger` / `aiogoecharger` (kein Konflikt mit dem Modul `goecharger`) |
| Lizenz | MIT wie bisher, cathiele bleibt als ursprünglicher Autor genannt |
| Release | GitHub Release → Workflow → PyPI per **Trusted Publishing** (kein Token-Secret) |
| Versionen | SemVer: `0.1.0` = v1, `0.2.0` = v2, `1.0.0` sobald die Integration stabil darauf läuft |

**Angebot an cathiele (im Integrations-PR):** Er kann die Library übernehmen. Dazu eröffnen wir in `cathiele/goecharger` einen PR mit dem neuen Code, und er legt das PyPI-Projekt mit Trusted Publishing an. Lehnt er ab oder antwortet er nicht, bleibt die Library bei dir. Die Integration funktioniert in beiden Fällen gleich, nur die Quelle in `manifest.json` ändert sich.

Einmalig für dich: einen PyPI-Account anlegen und unter «Publishing» einen *pending publisher* eintragen (Projekt `aiogoecharger`, Repo `vistalba/aiogoecharger`, Workflow `release.yml`, Environment `pypi`).

## Aufbau der Library

```
src/aiogoecharger/
  __init__.py        # öffentliche API
  client.py          # GoeCharger: Erkennung, Delegation
  _v1.py             # /status, /mqtt?payload=
  _v2.py             # /api/status?filter=, /api/set?
  models.py          # Datenklassen, Enums
  exceptions.py
  py.typed
tests/
  fixtures/v1/*.json # die 4 Fixtures der Integration
  fixtures/v2/*.json # echte Dumps (fehlen noch)
```

### Öffentliche API

```python
async with aiohttp.ClientSession() as session:
    charger = GoeCharger(host, session=session)    # in HA: async_get_clientsession(hass)
    info = await charger.async_detect()            # ApiVersion.V1 / V2, Modell, Seriennummer, Firmware
    status = await charger.async_get_status()      # ChargerStatus

    await charger.async_set_allow_charging(True)
    await charger.async_set_current(16)            # v1: amx, v2: amp
    await charger.async_set_max_current(32)        # ama
    await charger.async_set_cable_lock_mode(CableLockMode.AUTOMATIC)
    await charger.async_set_charge_limit(5.0)      # kWh, None = aus
    await charger.async_set_stop_mode(StopMode.KWH_BASED)
    await charger.async_set_phase_mode(PhaseMode.AUTO)   # nur v2
    await charger.async_reboot()                         # nur v2
```

- `GoeCharger(host, session=..., api_version=None)`: Ohne Angabe der Version wird sie beim ersten Aufruf erkannt. Mit Angabe (aus dem Config Entry) entfällt die Erkennung.
- **Erkennung:** zuerst `GET /api/status?filter=sse,fwv,typ,var`. Ist die Antwort JSON, ist es v2. Sonst `GET /status`, bei JSON v1. Sonst `GoeChargerConnectionError`.
- `charger.supports(Feature.PHASE_MODE)` usw. Bei v1 wirft ein v2-Setter `GoeChargerNotSupportedError`.
- **Exceptions:** `GoeChargerError` → `GoeChargerConnectionError`, `GoeChargerResponseError`, `GoeChargerNotSupportedError`, `GoeChargerSetError` (v2 meldet pro Key `true` oder einen Fehlertext).

### Datenmodell (normalisiert)

`ChargerStatus` ist eine frozen dataclass mit **denselben Einheiten für v1 und v2**. `raw` enthält zusätzlich die Original-Antwort, z. B. für Diagnostics.

| Feld | v1 | v2 | Einheit / Hinweis |
|---|---|---|---|
| `car_status` | `car` | `car` | Enum. v2 hat zusätzlich `Error=5` |
| `error` | `err` | `err` | Enum. v2 hat mehr Werte |
| `allow_charging` | `alw` | `alw` (lesen), `frc` (setzen) | bool |
| `current` | `amp` / `amx` | `amp` | A |
| `max_current` | `ama` | `ama` | A |
| `cable_max_current` | `cbl` | `cbl` | A |
| `adapter` | `adi` | `adi` | Enum / bool |
| `cable_lock_mode` | `ust` | `ust` | Enum, gleiche Werte 0–2 |
| `access` | `ast` | `acs` | Enum. v2 hat nur Open/Wait |
| `stop_mode` | `stp` | `lmo` (AutomaticStop=5) | Enum, Mapping zu prüfen |
| `charge_limit` | `dwo` (0.1 kWh) | `dwo` (Wh) | **kWh**. Die Library rechnet um |
| `energy_session` | `dws` (Ws) | `wh` (Wh) | kWh |
| `energy_total` | `eto` (0.1 kWh) | `eto` (Wh) | kWh |
| `voltage_l1..l3`, `current_l1..l3`, `power_l1..l3`, `power_total`, `power_factor_*` | `nrg` | `nrg` | V / A / kW / %. Die v2-Indizes müssen an einem echten Gerät verifiziert werden |
| `temperatures` | `tmp` / `tma` | `tma` | °C, `None` wenn nicht gesendet (wie lib-PR #21) |
| `firmware`, `serial` | `fwv`, `sse` | `fwv`, `sse` | |
| `model_power_kw` | – | `var` (11 / 22) | Bei v1 `None` |
| `phase_mode` | – | `psm` | Nur v2. Key und Werte müssen verifiziert werden (fehlt in der aktuellen Key-Tabelle) |
| `charging_reason` | – | `modelStatus` | Nur v2, Enum |

Damit die Integration unverändert bleibt, liefert die Library für v1 **exakt die Werte von `goecharger` 0.0.16**. Das prüft ein Paritätstest gegen die 4 Fixtures. Die Korrekturen aus lib-PR #20 (Dezimalstellen) und #21 (Temperaturen `None`) sind von Anfang an drin.

### Qualität

- `pyproject.toml` (hatchling), Python ≥ 3.13, einzige Abhängigkeit: `aiohttp`
- ruff (lint + format), mypy `--strict`, pre-commit
- pytest, pytest-asyncio, `aioresponses`, Coverage ≥ 95 %
- CI: Lint, Typen und Tests auf 3.13 und 3.14. Release-Workflow mit Trusted Publishing
- Dependabot (pip, actions), Changelog über GitHub Release Notes

## Integration

Jeder Schritt ist ein eigener PR. Kein Schritt ändert Entity-IDs, Unique-IDs oder Zustände bestehender Entitäten.

| # | PR | Inhalt | Schliesst |
|---|---|---|---|
| I1 | `refactor/aiogoecharger` | `goecharger==0.0.16` wird durch `aiogoecharger==0.1.x` ersetzt, nur v1, ohne Executor. Coordinator, Setter, Config Flow und Diagnostics bauen auf `ChargerStatus` auf. Die Sensorwerte bleiben gleich (bestehende Tests plus Paritätstest) | #60 |
| I2 | `feat/api-v2` | Der Config Flow erkennt die API-Version und speichert sie in `entry.data["api_version"]`. Bestehende Entries ohne Key bleiben v1 (Migration Version 1.x → 1.y). Reconfigure erkennt neu. Gleiche Entitäten für v2 | – |
| I3 | `feat/v2-phase-mode` | Select «Phasen» (auto / 1-phasig / 3-phasig), nur bei v2 | #49 |
| I4 | `feat/v2-model-and-reboot` | Button «Neu starten». Der maximale Strom kommt aus `var` (11 kW → 16 A) statt aus der Einstellung. Die Einstellung bleibt für v1 | #40 |

**Repair-Issue (optional, I2):** Spricht ein v1-Eintrag mit einem Charger, der v2 kann, erscheint der Hinweis «API v2 aktivieren und neu konfigurieren». Es gibt keinen automatischen Wechsel, weil die Zustände bei v2 leicht anders sein können (z. B. `car_status` Error).

## Offene Punkte

1. **v2-Testdaten:** Es braucht echte Dumps von `/api/status` (ohne Filter) von mindestens einem HW-v3/v4-Gerät, idealerweise auch von einem Gemini und einem 11-kW-Modell. Hast du ein Gerät mit v2?
2. Den Key `psm` (Umschaltung der Phasen) und die `nrg`-Indizes bei v2 am Gerät verifizieren. In der aktuellen Key-Tabelle fehlen sie oder sind unklar.
3. Authentifizierung: Die Bedeutung von `hsa` (httpStaAuthentication) ist undokumentiert. Bis das geklärt ist, unterstützen wir kein Passwort.
4. `car_status` Error (v2 = 5) und die zusätzlichen `err`-Werte: Für die ENUM-Optionen der Integration braucht es neue Zustände. Das ist **additiv**, also kein Breaking Change.
5. `stop_mode` bei v2: Prüfen, ob `lmo=5` (AutomaticStop) dem v1-Wert `stp=2` entspricht oder ob `dwo` allein genügt.

## Reihenfolge

1. Library L1: Repo-Gerüst, CI und Release-Workflow
2. Library L2: v1-Client, Paritätstests → `0.1.0`
3. Integration I1
4. Library L3: v2-Client und Erkennung → `0.2.0`, sobald die Testdaten da sind
5. Integration I2–I4

Quelle der API v2: <https://github.com/goecharger/go-eCharger-API-v2> (`http-en.md`, `API_KEYS_FIRMWARE/apikeys-en.md`).

## Umsetzung (Stand Library)

- v1 und v2 in einem Schritt umgesetzt (L1–L3), Version `0.1.0`.
- Geprüft gegen die Doku zu v1, v2, Controller und Netzwerk.
- `tests/test_parity.py` vergleicht jeden Aufruf von `goecharger` 0.0.16 mit `aiogoecharger` gegen denselben simulierten Charger: Requests byte-genau, alle gelesenen Werte gleich. Gewollte Abweichungen sind getestet und in der README aufgeführt.
- **Netzwerk:** `wss` betrifft nur die Verbindungen Charger ↔ Cloud ↔ App. Lokal ist keine WebSocket dokumentiert, deshalb ist nichts nötig.
- **go-eController:** wird erkannt und mit `GoeChargerNotSupportedError` abgelehnt.
- **Noch offen:** echte v2-Dumps (`scripts/record_status.py`), um `psm`, die Einheit des Leistungsfaktors in `nrg` und das Layout von `pha` zu verifizieren.
