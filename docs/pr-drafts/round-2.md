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
test: add pytest setup with tests based on recorded charger data
```

**Beschreibung**

```markdown
## Why

There are no automated tests yet, so every change (including dependency or Home Assistant updates) has to be checked by hand on a real charger. This PR adds the test setup used by most custom integrations, with data recorded from a real charger, so upcoming fixes can come with a regression test.

## Change

No changes to the integration code. Adds:

- `requirements_test.txt` (`pytest-homeassistant-custom-component`, pinned, and `goecharger`), `pytest.ini`
- `tests/fixtures/`: four `/status` responses recorded on a hardware v3 charger with firmware 60.6 (anonymized): idle, car connected, charging on one phase at 6 A, charging on three phases at 10 A
- `tests/`: only the HTTP layer is mocked, so the goecharger library parses the recorded responses exactly like real ones
  - `test_config_flow.py`: the user step shows the form and creates an entry
  - `test_init.py`: the entry loads; car status, the `allow_charging` switch, currents, power and contactor states match the recorded data
- `script/record_status.py`: records and anonymizes a `/status` response (serial number, Wi-Fi name/keys, RFID cards and MQTT credentials are replaced). Users with other hardware/firmware can contribute recordings this way, e.g. for #84.
- `.github/workflows/tests.yaml`: runs `pytest` on push and pull requests

The tests describe the current behaviour, they do not change it.

## Run locally

    pip install -r requirements_test.txt
    pytest

## Impact for users

None. Nothing under `custom_components/` changes.

## Side note on #84

The recordings show that on hardware v3 / firmware 60.6, `goecharger.set_max_current` (which sets `amx`) works: `amx` and `amp` both changed to 10 and the car charged with 9.6 A. #84 therefore seems limited to hardware v2 with firmware 042.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```
