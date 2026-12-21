# PR-Entwürfe – Runde 3

Stand: #124 gemergt, #125 (Tests) offen. Alle Branches auf Upstream-`main` `db32675` rebased.

- **Jetzt eröffnen:** PR 5 (`fix/options-flow-crash`) – damit sind 2 offen (#125 + dieser).
- **Sobald #125 gemergt ist:** PR 6 (`fix/unload-platforms`). Ich ergänze dann vorher einen Regressionstest im Branch (geht erst, wenn die Test-Infrastruktur in `main` ist) und schreibe den Text.

Direktlink PR 5:
https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/options-flow-crash?expand=1

---

## PR 5 – `fix/options-flow-crash`

**Titel**

```
fix: remove broken options flow hook
```

**Beschreibung**

```markdown
## Problem

Clicking **Configure** on a go-eCharger entry fails with "500 Internal Server Error". The log shows:

> AttributeError: 'coroutine' object has no attribute 'hass'

This is the error reported in the comments of #116, where it was assumed to be a Home Assistant core issue. It is caused by this integration: `ConfigFlowHandler.async_get_options_flow`

- is declared `async`, but Home Assistant calls it synchronously and gets a coroutine instead of a flow, and
- returns `OptionsFlowHandler`, a class that does not exist in this integration.

## Change

Remove `async_get_options_flow` (and the now unused `callback` import). Home Assistant then no longer shows the **Configure** button, because there is nothing to configure yet.

## Impact for users

- The non-working **Configure** button disappears.
- Existing entries, entities, entity IDs and services are unchanged.
- A working options flow (e.g. for scan interval and correction factor, see #86) can be added separately.

## Testing

Reproduced with the test setup from #125:

| | `entry.supports_options` | Opening the options flow |
|---|---|---|
| `main` | `True` | `AttributeError: 'coroutine' object has no attribute 'hass'` |
| this PR | `False` | not offered (`UnknownHandler`) |

All tests from #125 pass with this change.

Refs #116, #86

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
