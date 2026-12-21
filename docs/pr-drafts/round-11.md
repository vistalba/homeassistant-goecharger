# Runde 11 – Silver komplett, Gold-Teil, README (PR 24–29)

Basis: Upstream-`main` `bfa115d` (#144, Release 0.29.0). **Eine Kette, ein Commit pro Branch**, in dieser Reihenfolge:

| Nr. | Branch | Baut auf | Commit |
|---|---|---|---|
| 24 | `chore/parallel-updates` | `main` | `9dd376e` |
| 25 | `feat/sensor-device-classes` | 24 | `9375c0b` |
| 26 | `feat/stop-mode-select` | 25 | `de5fe50` |
| 27 | `feat/has-entity-name` | 26 | `7f24120` |
| 28 | `feat/yaml-import` | 27 | `600b15b` |
| 29 | `docs/readme-user-guide` | 28 | `baf8185` |

Tests: 196 grün auf HA 2025.11 und 2026.10, Coverage 97 %. Hassfest grün; im Fork schlägt nur der HACS-Check «Issues/Topics» fehl, der betrifft den Fork, nicht upstream.

**Vorgehen:** Alle 6 PRs gleich eröffnen: PR 24 als «Ready for review», 25–29 als **Draft**. Sobald der Vorgänger gemergt ist, den nächsten auf «Ready» setzen. **Korrektur:** Nach jedem Squash-Merge braucht der nächste PR einen Rebase, sonst meldet GitHub Konflikte, wo benachbarte Zeilen geändert wurden (passiert bei #146 nach #145). Nach jedem Merge kurz Bescheid geben, ich rebase die restliche Kette (1 Befehl).

Die Texte gehen von den PR-Nummern **#145–#150** aus. Falls GitHub andere Nummern vergibt, die Zeile «Depends on» anpassen (oder mir die Nummern geben).

Direktlink-Muster:
`https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:<branch>?expand=1`

---

## PR 24 – `chore/parallel-updates`

**Titel:** `chore: set PARALLEL_UPDATES on all platforms`

```markdown
## Problem

The platforms do not set `PARALLEL_UPDATES` (quality scale rule *parallel-updates*, Silver). Without it, Home Assistant could send several writes to the charger at the same time.

## Change

- `sensor`: `PARALLEL_UPDATES = 0` – sensors are updated by the coordinator, no limit needed.
- `switch`, `number`, `select`: `PARALLEL_UPDATES = 1` – one write at a time per platform; the charger handles one HTTP request at a time.

## Compatibility

No change for users.

## Testing

`tests/test_parallel_updates.py` checks the value of each platform.

This is the first of six PRs that build on each other (#145–#150), one commit each. Merged in this order, none of them needs a rebase.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 25 – `feat/sensor-device-classes`

**Titel:** `feat: add device classes to the sensors`

```markdown
> Depends on #145 – only the last commit is new.

## Problem

Most sensors have no device class (quality scale rule *entity-device-class*, Gold):
- power, voltage, current, power factor and temperature have no icons and cannot be selected where Home Assistant expects such a sensor
- text sensors like `car_status` are shown as a number-less line in the history instead of a timeline, and the automation editor cannot offer their states (#50, #83)
- `sensor.py` overrides `UnitOfEnergy.KILO_WATT` (monkeypatch) and the deprecated `state` / `unit_of_measurement`

## Change

- Device classes for power, voltage, current, power factor, temperature and energy (incl. the settings `charger_max_current`, `cable_max_current`, `charge_limit`).
- `ENUM` with all possible states for `car_status`, `charger_err`, `charger_access`, `stop_mode` and `adapter`. The options are taken from the library's mappings, plus the value the library reports for an unknown code – so a state can never be rejected.
- Units from `homeassistant.const`; the monkeypatch is removed.
- `native_value` / `native_unit_of_measurement` instead of `state` / `unit_of_measurement`.

Based on #114 by @fhuebner (co-author), extended by the remaining sensors and the `ENUM` options (#114 sets `ENUM` without options).

## Compatibility

**The states are unchanged.** I compared the state and unit of every sensor before and after the change for all recorded fixtures: identical, except that sensors without unit no longer have an empty `unit_of_measurement: ""`. The `car_status` texts stay the same, so existing automations keep working. Units are the same as before, so the long-term statistics continue.

## Testing

`tests/test_sensor.py`:
- device class and unit of each kind of sensor, states unchanged
- the state of every `ENUM` sensor is one of its options, for all recorded fixtures
- every text of the library and the "unknown" value are valid options

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 26 – `feat/stop-mode-select`

**Titel:** `feat: add a select for the stop mode`

```markdown
> Depends on #146 – only the last commit is new.

Closes #59

## Problem

The stop mode decides whether the charger stops when the charge limit is reached. It can only be read (`sensor.…_stop_mode`), not changed (#59). The charge limit (`dwo`) only has an effect with the stop mode "kWh based" (`stp=2`), which is probably also the cause of #78.

## Change

- New `select.goecharger_<name>_stop_mode` with the options `manual` (`stp=0`) and `kwh_based` (`stp=2`), using the library's `setAutoStop`. Texts in English and German.
- The select platform now uses entity descriptions, so cable lock mode and stop mode share one class. The cable lock mode select is unchanged (entity ID, unique ID, options).

## Compatibility

Only adds an entity.

## Testing

`tests/test_number_select.py`: both options write the expected parameter, states from the charger (incl. an unknown value), entity category, YAML chargers, texts for all options in English and German.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 27 – `feat/has-entity-name`

**Titel:** `feat: translate entity names and add icons`

```markdown
> Depends on #147 – only the last commit is new.

## Problem

Quality scale rules *has-entity-name* (Bronze), *entity-translations* and *icon-translations* (Gold):
- entity names are hard-coded English, some sensors have no name at all (`charger_err`, `wifi`, …), the switch is called like the charger
- with two chargers, both show e.g. "Charger Temp"

## Change

- `has_entity_name = True`: the name of the charger (device) comes first, e.g. "wallbox Car status".
- Names for all entities in English and German via `translation_key`.
- `icons.json`: icons for the entities without a device class, the selects (per option) and the switch.

## Compatibility

**The entity IDs are unchanged** – they are still set explicitly as `<platform>.goecharger_<name>_<key>`. Only the shown names change; names the user has set are kept.

## Testing

`tests/test_entity_names.py`: friendly names, all 55 entities keep their ID and have a translated name, German has the same names and states as English, icons only for existing entities and options.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 28 – `feat/yaml-import`

**Titel:** `feat: import chargers from configuration.yaml into the UI`

```markdown
> Depends on #148 – only the last commit is new.

## Problem

Chargers from `configuration.yaml` have no device, no diagnostics, cannot be reconfigured or reloaded, and need a separate code path (quality scale rule *config-flow*, Bronze).

## Change

At startup, chargers from `configuration.yaml` are imported into config entries (new config flow step `import`):
- **Same entity IDs:** the config entries use the same unique IDs, so the existing entities (also ones renamed by the user) are taken over with their history.
- Name, host, poll interval and correction factor are imported; the highest current is 32 A, as before.
- A repair issue asks to remove the `goecharger:` section once all chargers are imported.
- A charger that **cannot** be imported keeps working from `configuration.yaml` exactly as before, with a repair issue that explains why:
  - offline at startup → the import is tried again at the next start
  - already set up in the UI under another name
- A charger that was imported before (config entry with the same name) is not set up from YAML again.
- The import runs as a task after the integration's setup (a config entry can only be set up once the integration is set up).

## Compatibility

Nothing has to be changed: `configuration.yaml` keeps working, entity IDs and history stay. The YAML schema is unchanged.

## Testing

`tests/test_yaml_import.py`: import with data and unique ID, imported settings, renamed entity IDs are kept, legacy `host:` configuration, already imported, charger offline (set up from YAML as before, entities unavailable, actions still work), charger already set up under another name, repair issues created and removed, texts with matching placeholders in English and German.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 29 – `docs/readme-user-guide`

**Titel:** `docs: rewrite the README as a user guide`

```markdown
> Depends on #149 – only the last commit is new.

## Problem

The README still describes the installation by `git clone` and the YAML configuration only, and an example with helpers and four automations that the entities have replaced. Quality scale documentation rules are not met (installation, configuration parameters, removal, supported devices, known limitations, examples).

## Change

The README is rewritten as a user guide:
- supported chargers (local HTTP API v1 must be enabled)
- installation via the Marketplace (Home Assistant 2026.11+), HACS or manually, with My Home Assistant buttons
- configuration in the UI with all parameters, reconfigure, the import from `configuration.yaml`
- all entities (controls and sensors) and the actions
- examples: solar surplus charging (#32), notification when charging is finished (#50, #83), dashboard card
- data updates, known limitations (#78, #84), troubleshooting (unchanged), removal

The "WIP – breaking changes possible" warning is dropped, the integration is stable. The old screenshot (`doc/ha_entity_view.png`) is no longer referenced; I left the file in place.

## Compatibility

Documentation only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
