# PR-Entwürfe – Runde 1

Ziel: Upstream-CI wieder grün. Beide PRs gegen `cathiele/homeassistant-goecharger:main`, gleichzeitig eröffnen.
Reihenfolge beim Merge egal (keine Konflikte); `fix/translations-url-placeholder` macht hassfest grün.

Direktlinks zum Eröffnen:
- https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:fix/translations-url-placeholder?expand=1
- https://github.com/cathiele/homeassistant-goecharger/compare/main...vistalba:homeassistant-goecharger:ci/update-workflows?expand=1

---

## PR 1 – `fix/translations-url-placeholder`

**Titel**

```
fix: hassfest error for URL in config flow description
```

**Beschreibung**

```markdown
## Problem

The `Validate with hassfest` workflow currently fails on `main`. Newer hassfest versions reject URLs inside translation strings:

> [ERROR] [TRANSLATIONS] Invalid translations/en.json: the string should not contain URLs, please use description placeholders instead at 'config.step.user.description'.

## Change

- `config_flow.py`: pass the documentation link as a description placeholder (`docs_url`).
- `translations/en.json`, `translations/de.json`: use `{docs_url}` instead of the hard-coded URL.

4 lines changed, no other code touched.

## Impact for users

None. The setup dialog shows exactly the same text and link as before. No change to entities, entity IDs, services or configuration.

## Testing

- hassfest passes on this branch: https://github.com/vistalba/homeassistant-goecharger/actions/runs/50774809523
- Both translation files are valid JSON.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## PR 2 – `ci/update-workflows`

**Titel**

```
ci: update GitHub workflows
```

**Beschreibung**

```markdown
## Problem

- The CodeQL workflow is configured for the `master` branch, but the default branch is `main`, so CodeQL has never run on pushes or pull requests.
- The workflows use `actions/checkout@v2` and `github/codeql-action@v2`, which run on deprecated Node.js runtimes. (The Copilot review on #100 flagged the same for `checkout@v3`.)

## Change

- CodeQL: trigger on `main`, update `github/codeql-action` to v4, `actions/checkout` to v7. The `autobuild` step is removed: it is only needed for compiled languages, CodeQL analyses Python without it. The generated template comments are removed as well.
- hassfest: `actions/checkout` v2 → v7.

Only files in `.github/workflows/` are changed.

## Impact for users

None. No change to the integration itself.

## Notes

- hassfest is still red on this branch because of the existing translation error on `main`. That error is fixed separately in #<PR 1>, so the two changes stay independent.
- CodeQL only runs for `main`, so this PR is its first real run.
- Supersedes the workflow part of #100.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01KrowvonFJ3gcfP3VRN2Scc
```

---

## Checkliste vor dem Eröffnen

- [ ] Bei PR 2 `#<PR 1>` durch die echte Nummer ersetzen (PR 1 zuerst eröffnen).
- [ ] «Allow edits by maintainers» aktiviert lassen.
- [ ] Nach dem Eröffnen: Ergebnis der Upstream-CI prüfen (CodeQL läuft dort zum ersten Mal).
