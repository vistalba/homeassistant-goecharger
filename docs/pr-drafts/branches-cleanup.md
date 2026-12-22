# Aufräumen: Branches (Stand 2026-12-22)

## `vistalba/homeassistant-goecharger`

### Löschen – alle in `cathiele/homeassistant-goecharger` gemergt (37)

| Branch | PR |
|---|---|
| `ci/update-workflows` | #123 |
| `chore/modernize-hacs-json` | #124 |
| `test/pytest-setup` | #125 |
| `fix/options-flow-crash` | #126 |
| `fix/unload-platforms` | #127 |
| `fix/sensor-missing-charger-data` | #128 |
| `fix/coordinator-dict-iteration` | #129 |
| `fix/service-handler-name-errors` | #130 |
| `fix/cable-lock-mode-string-input` | #131 |
| `fix/blocking-call-in-setup` | #132 |
| `refactor/per-entry-coordinator` | #133 |
| `feat/sensor-state-classes` | #134 |
| `feat/config-flow-validation` | #135 |
| `refactor/base-entity-device-info` | #136 |
| `feat/service-validation` | #137 |
| `feat/diagnostics` | #138 |
| `feat/entity-categories` | #139 |
| `chore/raise-minimum-ha-version` | #140 |
| `feat/device-serial-number` | #141 |
| `refactor/runtime-data` | #142 |
| `feat/exception-translations` | #143 |
| `feat/number-select-entities` | #144 |
| `chore/parallel-updates` | #145 |
| `feat/sensor-device-classes` | #146 |
| `feat/stop-mode-select` | #147 |
| `feat/has-entity-name` | #148 |
| `feat/yaml-import` | #149 |
| `docs/readme-user-guide` | #150 |
| `feat/disabled-by-default` | #151 |
| `chore/goecharger-0.2.1` | #152 |
| `fix/sensor-display-precision` | #153 |
| `fix/refresh-after-setting` | #154 |
| `fix/diagnostics-not-loaded` | #155 |
| `feat/aiogoecharger` | #156 |
| `feat/api-v2` | #157 |
| `feat/detect-max-current` | #158 |
| `test/end-to-end` | #159 |

### Behalten

| Branch | Grund |
|---|---|
| `main` | Fork-Hauptbranch (10 Commits hinter upstream: «Sync fork») |
| `feat/device-model-restart`, `feat/phase-switching`, `feat/force-charging`, `feat/charging-reason` | offene PRs #160–#163 |
| `chore/dependabot` | offener PR #164 |
| `fix/charging-reasons-fw60.4`, `chore/aiogoecharger-0.2.0`, `feat/charging-mode`, `feat/eco-max-price`, `feat/pv-surplus`, `feat/charging-details`, `feat/energy-by-source`, `feat/cable-lock-status`, `feat/wifi-signal-grid-frequency` | offene PRs #165–#173 |
| `test/aiogoecharger-v2` | Hardware-Test (bis alles gemergt ist) |
| `docs/agents-md` | AGENTS.md (PR offen) |
| `claude/amazing-brahmagupta-2x5xdc` | PR-Texte und Notizen (`docs/pr-drafts/`) |

Ein Branch eines offenen PRs darf nicht gelöscht werden: GitHub schliesst den PR sonst.
Nach jedem Merge kann der Branch gelöscht werden (Button «Delete branch» im PR).

## `vistalba/aiogoecharger` (früher `vistalba/goecharger`, umbenannt)

### Löschen – alles gemergt (6)

| Branch | Gemergt in |
|---|---|
| `feat/async-client` | #1 (aiogoecharger) |
| `ci/modernize-workflow` | cathiele/goecharger #19 |
| `fix/nrg-float-values` | cathiele/goecharger #20 |
| `fix/missing-temperature-values` | cathiele/goecharger #21 |
| `fix/null-temperature-values` | cathiele/goecharger #22 |
| ``modernize-workflow` `` (Tippfehler mit Backtick) | in #19 enthalten |

### Behalten

`main`.

## Einstellungen gegen neue Altlasten

In beiden Repos: Settings → General → Pull Requests → **Automatically delete head branches** einschalten. Dann löscht GitHub den Branch nach dem Merge selbst (gilt für PRs im eigenen Repo; bei PRs nach upstream im PR auf «Delete branch» klicken).
