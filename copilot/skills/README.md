# Skills

Shared reusable skill files for Copilot agents. Referenced by `roles/api-linting-helper-skills/`.

## Skill Overview

| # | Folder | Name | Description |
|---|---|---|---|
| 1 | `check-ide/` | `check-ide` | Detect the active IDE/editor via environment variables and process list |
| 2 | `check-spectral-cli/` | `check-spectral-cli` | Check Node.js, npm, and `@stoplight/spectral-cli` installation and version |
| 3 | `check-spectral-plugin/` | `check-spectral-plugin` | Check whether `stoplight.spectral` extension is installed in the current IDE |
| 4 | `check-spectral-plugin-config/` | `check-spectral-plugin-config` | Validate `spectral.rulesetFile` is set in `.vscode/settings.json` or user settings |
| 5 | `configure-spectral-plugin/` | `configure-spectral-plugin` | Write `spectral.rulesetFile` and `spectral.enable` to `.vscode/settings.json` |

> Each skill folder contains a single `SKILL.md` with `name`, `description`, and step-by-step instructions.  
> Skill details are documented in `roles/api-linting-helper-skills/README.md`.

