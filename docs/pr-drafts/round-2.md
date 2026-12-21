# PR-Entwürfe – Runde 2

Stand: #122 gemergt, #123 offen. Alle Branches sind auf den neuen Upstream-`main` (`efa0116`) rebased.

- **Jetzt eröffnen:** PR 3 (`chore/modernize-hacs-json`) – damit sind 2 PRs offen (#123 + dieser).
- **Sobald #123 gemergt ist:** PR 4 (`test/pytest-setup`).

Direktlinks:
- https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:chore/modernize-hacs-json?expand=1
- https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:test/pytest-setup?expand=1

---

## PR 3 – `chore/modernize-hacs-json`

**Titel**

```
chore: modernize hacs.json and validate it in CI
```

**Beschreibung**

```markdown
## Problem

The current HACS validation rejects `hacs.json`:

> <Validation hacsjson> failed: not a valid option at 'domains'. Got ['switch', 'sensor']

`domains` was removed from the HACS manifest format. There is also no CI check that would catch such problems.

## Change

- `hacs.json`: remove `domains`, add `"homeassistant": "2022.11.0"`. That is the minimum version the integration already needs today (`UnitOfTemperature` / `UnitOfEnergy` were added in 2022.11), so nobody who can run the current release is excluded.
- New workflow `.github/workflows/hacs.yaml` running the official `hacs/action` (category `integration`), like the existing hassfest workflow.

## Impact for users

None. No code changes. HACS shows the same name and README.

## Testing

On my fork, the `hacsjson` check passes: https://github.com/vistalba/homeassistant-goecharger/actions/runs/50799226449
The only remaining errors there are fork-specific (issues disabled, no topics on the fork). This repository has issues enabled and topics set, so they should not appear here.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 4 – `test/pytest-setup`

**Titel**

```
test: add pytest setup with first config flow and setup tests
```

**Beschreibung**

```markdown
## Why

There are no automated tests yet, so every change (including dependency or Home Assistant updates) has to be checked by hand on a real charger. This PR adds the basic test setup used by most custom integrations, so that upcoming fixes can come with a regression test.

## Change

No changes to the integration code. Adds:

- `requirements_test.txt`: `pytest-homeassistant-custom-component` (pinned) and `goecharger`
- `pytest.ini`
- `tests/`: the goecharger library is mocked (sample status taken from the library's own tests), so no charger or network is needed
  - `test_config_flow.py`: the user step shows the form and creates an entry
  - `test_init.py`: a config entry loads and creates the `car_status` / `energy_total` sensors and the `allow_charging` switch
- `.github/workflows/tests.yaml`: runs `pytest` on push and pull requests

The tests describe the current behaviour, they do not change it.

## Run locally

    pip install -r requirements_test.txt
    pytest

## Impact for users

None. Nothing under `custom_components/` changes.

## Testing

Workflow run on my fork: https://github.com/vistalba/homeassistant-goecharger/actions/runs/50799231925

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
