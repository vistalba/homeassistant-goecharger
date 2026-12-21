# Runde 7 – Diagnose & Entitäts-Kategorien (Integration)

Beide bauen auf #133 auf (enthalten dessen Commit), sind untereinander und zu #134–#137 konfliktfrei (alle zusammen 82 Tests grün). Als **Draft** eröffnen; nach dem Merge von #133 rebase ich.

Direktlinks:
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/diagnostics?expand=1`
- `https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:feat/entity-categories?expand=1`

---

## PR 17 – `feat/diagnostics`

**Titel:** `feat: add diagnostics`

```markdown
> Depends on #133 – this PR contains its commit. Only the last commit is new. I will rebase once #133 is merged.

## Problem

Many issues need the charger's status to be analysed (e.g. #84, #69, #78, #52). Today users have to call `http://<charger>/status` themselves and remove personal data by hand.

## Change

New `diagnostics.py`: "Download diagnostics" on the integration's entry. It contains:
- the config entry (host redacted)
- whether the last update succeeded and the update interval
- the status as shown by the sensors
- the unmapped API v1 `/status` response, read when downloading; if the charger is not reachable, the error instead

Redacted: host, serial number, Wi-Fi name and keys, RFID card IDs and names, MQTT/cloud credentials and any key containing `pass`, `pwd`, `key`, `token` or `secret` (same rules as `script/record_status.py`).

## Compatibility

Only adds a file. No changes to entities or configuration.

## Testing

`tests/test_diagnostics.py`: content and redaction (with a status containing personal data), charger not reachable, download through Home Assistant's diagnostics endpoint.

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
