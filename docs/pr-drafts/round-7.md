# Runde 7 – Diagnose & Entitäts-Kategorien (Integration)

Beide bauen auf #133 auf (enthalten dessen Commit), sind untereinander und zu #134–#137 konfliktfrei (alle zusammen 85 Tests grün). Als **Draft** eröffnen; nach dem Merge von #133 rebase ich.

Direktlinks:
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/diagnostics?expand=1`
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/entity-categories?expand=1`

---

## PR 17 – `feat/diagnostics`

**Titel:** `feat: add diagnostics`

```markdown
> Depends on #133 – this PR contains its commit. Only the last commit is new. I will rebase once #133 is merged.

## Problem

Many issues need the charger's status to be analysed (e.g. #84, #69, #78, #52). Today users have to call `http://<charger>/status` themselves and remove personal data by hand, and nobody can see which settings the integration actually sent to the charger.

## Change

New `diagnostics.py`: "Download diagnostics" on the integration's entry. It contains:

- `entry`: the config entry (host redacted)
- `coordinator`: whether the last update succeeded and the update interval
- `status`: the status as shown by the sensors
- `last_writes`: the last 10 settings written to the charger by the services and the switch, with time, call and result, e.g.
  `{"time": "...", "call": "setTmpMaxCurrent(10)", "result": "ok"}`
- `fixture`: the raw API v1 `/status` response, read when downloading. It has the same format and placeholders as `script/record_status.py`, so it can be saved directly as a test fixture in `tests/fixtures/` (only `_meta.hardware` and `_meta.label` need to be filled in; API v1 does not report the hardware version). If the charger is not reachable, the error instead.

To record what a setting changes: download diagnostics, call the service, download again. API v1 answers a write with the full status after the change, which is the same as the next `/status`.

Redacted: host (also inside error messages), serial number, Wi-Fi name and keys, RFID card IDs and names, MQTT/cloud credentials and any key containing `pass`, `pwd`, `key`, `token` or `secret`.

The settings are recorded by a thin wrapper around the library client (`RecordingGoeCharger` in `coordinator.py`) that passes every public `set…` method through unchanged. No library change is needed.

Documentation:
- `README.md`: new section "Troubleshooting and reporting issues" (diagnostics, debug log, what to attach to an issue, how to contribute recordings).
- `.github/ISSUE_TEMPLATE/bug_report.md`: asks for the diagnostics file (before and after for problems with settings) and the debug log.
- `tests/fixtures/README.md`: how to create a fixture from the diagnostics.

## Compatibility

No changes to entities, services or configuration. Diagnostics are only available for chargers set up in the UI; YAML chargers have no config entry (the README points to `script/record_status.py` for them).

## Testing

`tests/test_diagnostics.py`:
- content and redaction, with a status containing personal data
- `fixture` is identical to a recorded fixture for the same response (same `_meta` keys and status)
- charger not reachable (host removed from the error)
- `last_writes` for services, the switch and a failed write, and the limit of 10 entries
- download through Home Assistant's diagnostics endpoint

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 18 – `feat/entity-categories`

**Titel:** `feat: mark technical sensors as diagnostic`

```markdown
> Depends on #133 – this PR contains its commit. Only the last commit is new. I will rebase once #133 is merged.

## Problem

Each charger creates 50 entities. Technical details like contactor states or the time zone offset end up on automatically generated dashboards next to the charging status and power.

## Change

Entity category `diagnostic` for:
- `pre_contactor_l1`–`l3`, `post_contactor_l1`–`l3`
- `charger_temp0`–`charger_temp3` (`charger_temp` stays a normal sensor)
- `adapter`, `wifi`, `wifi_ssid`, `wifi_enabled`
- `firmware`, `serial_number`
- `timezone_offset`, `timezone_dst_offset`

Home Assistant shows them in the "Diagnostic" section of the device page and does not add them to automatically generated dashboards.

## Compatibility

The entities stay enabled and keep their entity IDs and states; automations and manually created dashboards are not affected. Existing entities get the category on the next start.

## Testing

`tests/test_entity_category.py`: category of diagnostic and normal entities, entities stay enabled, existing entities get the category and keep their ID.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
