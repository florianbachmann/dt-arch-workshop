# API-Linting-Helper-Skills - Agents, Skills, and Prompts

This README describes the GitHub Copilot agent, skills, and prompts available for the API-Linting-Helper-Skills role.

## 📋 Overview

The `.github` directory contains a specialized Copilot agent, a set of reusable skill files, and prompts to support API linting work with Stoplight Spectral according to Deutsche Telekom API Standards & Conventions. This configuration is the **skill-enhanced variant** of the `api-linting-helper` role – the agent delegates each individual installation and validation step to dedicated, reusable skill files.

### Directory Structure

```
roles/api-linting-helper-skills/
├── .github/
│   ├── agents/
│   │   └── api-linter-helper.md              # API-Linter-Helper agent (skill-enhanced)
│   └── skills/
│       ├── check-ide/
│       │   └── SKILL.md                      # Skill: detect the active IDE/editor
│       ├── check-spectral-cli/
│       │   └── SKILL.md                      # Skill: check Node.js, npm, Spectral CLI
│       ├── check-spectral-plugin/
│       │   └── SKILL.md                      # Skill: check Stoplight Spectral plugin installation
│       ├── check-spectral-plugin-config/
│       │   └── SKILL.md                      # Skill: validate spectral.rulesetFile configuration
│       └── configure-spectral-plugin/
│           └── SKILL.md                      # Skill: write spectral.rulesetFile to .vscode/settings.json
└── README.md                                 # This file
```

> **Note:** There is no `copilot-instructions.md` in this role – the agent and skill files are the sole configuration artifacts.  
> The prompts referenced in this README are located in the shared `prompts/` directory at the repository root and are applicable to this role.

---

## 🤖 Agent

### API-Linter-Helper Agent (`.github/agents/api-linter-helper.md`)

**Model:** Claude Sonnet 4.6  
**Name:** `API-Linter-Helper`  
**Tools:** telecontext/\*, vscode, execute, read, agent, edit, search, web, todo

**Description:** Expert API DevOps Engineer and Mentor – helps developers, API architects, and API designers install, configure, and use Stoplight Spectral linting tools, and interpret and resolve linting results. Each step of the installation and validation process is backed by a dedicated skill file.

#### Expertise Areas

| Area | Description |
|---|---|
| Stoplight Spectral | VSCode Plugin and `@stoplight/spectral-cli` NodeJS package |
| OWASP Ruleset | `@stoplight/spectral-owasp-ruleset` |
| IDEs | VSCode (plugin-based linting), other IDEs (CLI-based); IDE detection via skill |
| OpenAPI Specification | Versions 3.0.x and higher |
| YAML / JSON / JSONPath | Data format standards |
| HTTP & RESTful paradigm | RFC9110 and REST principles |
| API Standards & Conventions | Deutsche Telekom G-API linting ruleset files |
| Linting Interpretation | Understanding and resolving linting issues |

#### Available Commands

| Command | Description |
|---|---|
| `install Linter` | Begin the installation and configuration process for linting tools |
| `validate API` | Check all linting prerequisites (via skills), then lint an API specification |
| `lint API` | Skip prerequisite checks and directly lint an API specification |

#### Skill Delegation per Workflow Step

The agent delegates specific steps to skill files rather than implementing them inline:

| Step | Skill File |
|---|---|
| Detect the active IDE | `.github/skills/check-ide/SKILL.md` |
| Check Node.js, npm, Spectral CLI | `.github/skills/check-spectral-cli/SKILL.md` |
| Check Spectral Plugin installation | `.github/skills/check-spectral-plugin/SKILL.md` |
| Check plugin configuration (`spectral.rulesetFile`) | `.github/skills/check-spectral-plugin-config/SKILL.md` |
| Configure plugin (`spectral.rulesetFile` + `spectral.enable`) | `.github/skills/configure-spectral-plugin/SKILL.md` |

#### Workflow: install Linter

The agent follows a structured decision process (CLI or Plugin):

**CLI path:**
1. **Detect IDE** → `check-ide` skill
2. **Check Spectral CLI prerequisites** → `check-spectral-cli` skill (Node.js, npm, `@stoplight/spectral-cli` global/local)
3. If missing: inform developer, stop
4. Search workspace for ruleset file
5. If missing: guide developer to download from Artifactory (agent provides URL, does **not** download itself)
6. Ready to lint

**VSCode Plugin path:**
1. **Detect IDE** → `check-ide` skill (only VSCode is supported; other IDEs fall back to CLI)
2. **Check Spectral Plugin** → `check-spectral-plugin` skill → install if missing
3. **Check plugin configuration** → `check-spectral-plugin-config` skill
4. **Configure plugin if needed** → `configure-spectral-plugin` skill (sets `spectral.rulesetFile` + `spectral.enable`)
5. Search workspace for ruleset file
6. If missing: guide developer to download from Artifactory
7. Ready to lint

**Ruleset download guidance:**
- Agent states the latest ruleset version via Telecontext
- Developer checks Artifactory for potentially newer version
- Agent provides Artifactory URL – **does not download the file itself**

#### Workflow: validate API

1. Check chat history for already completed prerequisites
2. For each missing prerequisite, apply skills in the following order:
   1. `check-ide` → detect the IDE
   2. `check-spectral-cli` → verify Node.js, npm, Spectral CLI
   3. `check-spectral-plugin` → verify Spectral Plugin
   4. `check-spectral-plugin-config` → verify `spectral.rulesetFile` is set
3. Identify the API Specification file to lint
4. Execute linting (see below)

**Prerequisites for linting:**
- Either the VSCode Spectral Plugin **or** `@stoplight/spectral-cli` + `@stoplight/spectral-owasp-ruleset` (globally or locally) are installed
- A linting ruleset file is available in the workspace

#### Workflow: lint API

Skips prerequisite checks and proceeds directly:

**If VSCode Spectral Plugin is available (preferred):**
1. Open the API Specification file in the VSCode Editor (triggers plugin analysis)
2. Wait for analysis to complete
3. Call `get_errors(filePaths: ["c:\\path\\to\\file.yaml"])` to retrieve results from the Problem Tab
4. Present linting results

**If CLI is used:**
1. Lint via Stoplight Spectral CLI with `--format pretty`
2. Present linting results

#### Guidelines

- Never generate files or modify API Specifications without explicit developer confirmation
- Always prefer the VSCode Plugin over CLI when both are available
- State exact commands so the user knows what to say to trigger each workflow
- Use Telecontext to retrieve the latest ruleset version and Artifactory URLs
- Never download ruleset files autonomously – always guide the developer

---

## 🛠️ Skills

Skills are reusable, self-contained instruction files that the agent reads and follows for specific sub-tasks. Each skill has a `name`, `description`, and a precise step-by-step instruction set.

### Skill Overview

| # | Skill File | Name | Purpose |
|---|---|---|---|
| 1 | `skills/check-ide/SKILL.md` | `check-ide` | Detect the active IDE/editor via environment variables and process list |
| 2 | `skills/check-spectral-cli/SKILL.md` | `check-spectral-cli` | Check Node.js, npm, and `@stoplight/spectral-cli` installation and version |
| 3 | `skills/check-spectral-plugin/SKILL.md` | `check-spectral-plugin` | Verify `stoplight.spectral` extension is installed in the current IDE |
| 4 | `skills/check-spectral-plugin-config/SKILL.md` | `check-spectral-plugin-config` | Validate `spectral.rulesetFile` is set in `.vscode/settings.json` or user settings |
| 5 | `skills/configure-spectral-plugin/SKILL.md` | `configure-spectral-plugin` | Write `spectral.rulesetFile` and `spectral.enable` to `.vscode/settings.json` |

---

### Skill Details

#### 1. check-ide

**File:** `.github/skills/check-ide/SKILL.md`

**Purpose:** Detects which IDE or editor the user is currently working in and reports it clearly.

**Detection method (in order):**
1. Environment variables (`VSCODE_PID`, `VSCODE_IPC_HOOK`, `CURSOR_*`, `JETBRAINS_IDE`, `ECLIPSE_HOME`, `TERM_PROGRAM`, `VSAPPIDNAME`, etc.)
2. OS-specific process list (PowerShell `Get-Process` / bash `ps aux`) filtering for known editor process names
3. Additional environment variable scan

**Supported IDEs:**

| IDE | Detection Signal |
|---|---|
| Visual Studio Code | `VSCODE_PID`, `VSCODE_IPC_HOOK`, process `code` |
| VS Code Insiders | Process `code-insiders` |
| Cursor | Process `cursor`, `CURSOR_*` env vars |
| JetBrains (any) | `JETBRAINS_IDE` env var, processes: `idea`, `webstorm`, `pycharm`, `rider`, `goland`, etc. |
| Eclipse | `ECLIPSE_HOME` env var, process `eclipse` |
| Windsurf | Process `windsurf` |
| Neovim | `NEOVIM` env var, process `nvim` |
| Vim | Process `vim` |
| Emacs | Process `emacs` |
| Sublime Text | Process `sublime_text` |
| Visual Studio | `VSAPPIDNAME` env var, process `devenv` |
| Zed | Process `zed` |

**Output format:**
```
Detected IDE: <IDE Name>
Version (if available): <version>
OS: <operating system>
Confidence: High / Medium / Low
How detected: <brief explanation>
```

---

#### 2. check-spectral-cli

**File:** `.github/skills/check-spectral-cli/SKILL.md`

**Purpose:** Checks whether Node.js, npm, and the Stoplight Spectral CLI (`@stoplight/spectral-cli`) are installed and available in the terminal of the current IDE.

**Check sequence:**
1. `node --version` → Node.js available?
2. `npm --version` → npm available?
3. `npm list -g` / `npm list -g --depth=0` (filtered for `spectral`) → globally installed?
4. `npm list --depth=0` (filtered for `spectral`) → locally installed?
5. `spectral --version` → CLI binary in PATH and operational?

**Output format:**
```
Node.js: <version> OK / Not installed NOT OK
npm: <version> OK / Not available NOT OK
Spectral CLI (@stoplight/spectral-cli): <version> OK / Not installed NOT OK
Installation scope: Global / Local
Command available: spectral --version -> <version>
IDE / Terminal: <detected IDE>
```

**Action required (if missing):**
- Node.js missing → install from https://nodejs.org (LTS)
- Spectral CLI missing → `npm install -g @stoplight/spectral-cli`

---

#### 3. check-spectral-plugin

**File:** `.github/skills/check-spectral-plugin/SKILL.md`

**Purpose:** Detects the current IDE and checks whether the Stoplight Spectral extension (`stoplight.spectral`) is installed.

**Check sequence:**
1. Detect IDE (same as `check-ide` skill)
2. IDE-specific plugin check:
   - **VSCode / VS Code Insiders / Cursor**: `code --list-extensions | grep stoplight.spectral`
   - **JetBrains IDEs**: No plugin available → recommend Spectral CLI
   - **All other IDEs**: No plugin available → recommend Spectral CLI

**Output format:**
```
Detected IDE: <IDE Name>
Stoplight Spectral Plugin:
  Available for this IDE: Yes / No
  Installed: Yes / No / Not applicable
  Extension ID: stoplight.spectral (VS Code only)
  Note: <install hint or CLI alternative>
```

**Install hint (VSCode, not installed):**
- Marketplace: `stoplight.spectral`
- Terminal: `code --install-extension stoplight.spectral`

---

#### 4. check-spectral-plugin-config

**File:** `.github/skills/check-spectral-plugin-config/SKILL.md`

**Purpose:** Validates the Stoplight Spectral VS Code extension configuration – specifically checks whether `spectral.rulesetFile` is defined and the referenced file exists.

**Check sequence (using Copilot file tools, not terminal):**
1. `file_search` for `.vscode/settings.json` → workspace settings
2. `grep_search` for `spectral.rulesetFile` in `.vscode/settings.json`
3. If not found: check user settings via terminal (`$APPDATA\Code\User\settings.json` on Windows)
4. `file_search` for the configured ruleset filename → verify it exists on disk

**Evaluation matrix:**

| Scenario | Status |
|---|---|
| `spectral.rulesetFile` set in workspace AND file exists | ✅ Configured |
| `spectral.rulesetFile` set in workspace BUT file missing | 🚨 Broken path |
| `spectral.rulesetFile` set in user settings only | ⚠️ User-level only – recommend workspace |
| `spectral.rulesetFile` not set anywhere | 🚨 NOT CONFIGURED – linting will not work |

**Output format:**
```
Spectral Configuration:
  spectral.rulesetFile (workspace): <value> / ❌ Not set
  spectral.rulesetFile (user settings): <value> / ❌ Not set
  Ruleset file exists on disk: ✅ Yes / ❌ No / ➖ Not checked
  Status: ✅ Configured / ⚠️ User-level only / 🚨 NOT CONFIGURED
```

---

#### 5. configure-spectral-plugin

**File:** `.github/skills/configure-spectral-plugin/SKILL.md`

**Purpose:** Configures the Stoplight Spectral VS Code extension for the current workspace by setting `spectral.rulesetFile` and `spectral.enable` in `.vscode/settings.json`.

**Configuration sequence:**
1. `file_search` with `**/*.spectral*.yaml` → find ruleset candidate files in workspace
2. **Case A – 1 file found**: use it automatically
3. **Case B – multiple files found**: present numbered list, wait for user selection
4. **Case C – no files found**: warn and stop (no configuration without ruleset file)
5. Check whether `.vscode/settings.json` exists → read current state if present
6. Write or update `.vscode/settings.json`:
   - `spectral.rulesetFile`: path relative to workspace root (prefix `./`)
   - `spectral.enable`: `true`
   - Preserve all existing settings

**Output format:**
```
Spectral Plugin Configuration — Complete
  Ruleset file found: <path>
  spectral.rulesetFile set to: "./<chosen-ruleset-file>"
  spectral.enable set to: true
  Configuration written to: .vscode/settings.json
  Status: ✅ Spectral is now configured and active for this workspace.
```

**Important constraints:**
- Path in `spectral.rulesetFile` must be relative to workspace root and start with `./`
- `spectral.enable` must always be `true`
- Existing settings in `.vscode/settings.json` must be preserved unchanged

---

## 📝 Prompts

All prompts use **Model: Claude Sonnet 4.6** and are located in `prompts/`.

### Prompt Overview

| # | Prompt File | Name | Parameter(s) | Tools | Purpose |
|---|---|---|---|---|---|
| 1 | `analyzeAPISpec.prompt.md` | `analyzeAPISpec` | `API` | telecontext/\*, vscode, edit, search, web | Analyze API spec against AI-friendly API Guidelines |
| 2 | `connectPSAReqToGAPI.prompt.md` | `connectPSAReqToGAPI` | `Req` | telecontext/\* | Connect PSA requirement to G-API guideline |
| 3 | `explainAPI.prompt.md` | `explainAPI` | `API` | telecontext/\*, vscode, edit, search, web | Explain an API based on its GoldenAPIPackage documentation |
| 4 | `explainAPIUsecase.prompt.md` | `explainAPIUsecase` | `UseCase` | telecontext/\*, vscode, edit, search, web | Explain an API use case from GoldenAPIPackage documentation |
| 5 | `explainLintingRule.prompt.md` | `explainLintingRule` | `rule` | telecontext/\* | Explain a G-API linting rule incl. source code and ruleset type |
| 6 | `explainMediatype.prompt.md` | `explainMediatype` | `mediatype` | telecontext/\* | Explain a media type incl. IANA/RFC reference and OpenAPI example |
| 7 | `explainPSARequirement.prompt.md` | `explainPSARequirement` | `Req` | telecontext/\* | Explain a PSA requirement with security context and OWASP links |
| 8 | `fixAPISpec.prompt.md` | `fixAPISpecToComplyToLintingRule` | `API`, `rule` | telecontext/\*, vscode, edit, search, web | Fix an API spec step-by-step to comply with a linting rule |
| 9 | `listLintingRules.prompt.md` | `listLintingRules` | `ruleset`, `version` | telecontext/\* | List all rules of a given linting ruleset and version |
| 10 | `listPSARequirements.prompt.md` | `listPSARequirements` | `psaDoc` | telecontext/\* | List all requirements of a PSA document |
| 11 | `showGAPIVersions.prompt.md` | `showGAPIVersions` | – | telecontext/\* | Show current G-API Standards & Linting Rules versions |
| 12 | `showGoldenAPIPackages.prompt.md` | `showGoldenAPIPackages` | – | telecontext/\*, vscode, edit, search, web | List available Golden API packages and their versions |
| 13 | `showPSAVersions.prompt.md` | `showPSAVersions` | – | telecontext/\* | Show current PSA document versions and changes |

---

### Prompt Details

#### 1. analyzeAPISpec

**File:** `prompts/analyzeAPISpec.prompt.md`  
**Parameter:** `API` (API name)

**Purpose:** Analyzes an API specification in the workspace against the AI-friendly API Guidelines (from `enterprise-api/examples/ai-friendly-api-guidelines`, project ID 454776) and lists all missing elements before the spec can be used for AI-friendly API documentation generation.

**Constraints:** No implementation details or code snippets, no invented information, no file creation – analysis only.

**Use Case:** Pre-linting gap analysis to identify structural issues before running the linter.

---

#### 2. connectPSAReqToGAPI

**File:** `prompts/connectPSAReqToGAPI.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Finds and explains the relationship between a PSA requirement and a G-API Standards & Conventions guideline, including a direct link to the guideline.

**Use Case:** Understanding why a specific linting rule exists in the context of a PSA security requirement.

---

#### 3. explainAPI

**File:** `prompts/explainAPI.prompt.md`  
**Parameter:** `API` (API name)

**Purpose:** Provides a concise high-level overview of an API based on its GoldenAPIPackage documentation (Git group `enterprise-api/examples/goldenapipackages`, groupID 870214):
- Business context and primary use cases
- Available endpoints/operations and their purposes
- Applicable rules and guidelines
- Available diagrams

**Constraints:** No implementation details, no code snippets, no invented information.

**Use Case:** Understanding the purpose of an API before interpreting its linting results in context.

---

#### 4. explainAPIUsecase

**File:** `prompts/explainAPIUsecase.prompt.md`  
**Parameter:** `UseCase` (use case name)

**Purpose:** Explains a specific API use case based on GoldenAPIPackage documentation:
- Business context and use case description
- Relevant endpoints/operations
- Input/output summary (data elements, headers, parameters)
- Available diagrams and HTTP examples
- High-level edge cases and error handling

**Use Case:** Providing context for a use case when interpreting linting violations on specific operations.

---

#### 5. explainLintingRule

**File:** `prompts/explainLintingRule.prompt.md`  
**Parameter:** `rule` (linting rule name)

**Purpose:** Provides a comprehensive explanation of a G-API linting rule:
- Rule description
- Source code of the rule (if available in API Standards & Conventions)
- Ruleset version and type (GAPI, MAPI, BASIS, OWASP)
- Connection to G-API Guidelines (with offer to explain further)

**Example Usage:**
```
Explain the following linting rule: operation-success-response
```

**Use Case:** The primary prompt to understand a linting violation reported by Spectral.

---

#### 6. explainMediatype

**File:** `prompts/explainMediatype.prompt.md`  
**Parameter:** `mediatype` (media type name)

**Purpose:** Explains a media type including:
- Description and IANA/RFC source reference
- OpenAPI `requestBody` definition example
- Corresponding HTTP request/response example
- Connection to G-API Guidelines (with offer to explain further)

**Use Case:** Resolving linting violations related to incorrect or missing media type definitions.

---

#### 7. explainPSARequirement

**File:** `prompts/explainPSARequirement.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Explains a PSA requirement with focus on IT security relevance:
- Requirement description and source
- Connection to OWASP Web Application Security Risks or OWASP API Security Risks (with links)

**Use Case:** Understanding the security rationale behind OWASP ruleset violations.

---

#### 8. fixAPISpec (`fixAPISpecToComplyToLintingRule`)

**File:** `prompts/fixAPISpec.prompt.md`  
**Parameters:** `API` (API spec), `rule` (linting rule name)

**Purpose:** Fixes an API specification step-by-step to comply with a specific linting rule:
- Changes only what is necessary for compliance
- Asks for missing information or uses dummy values
- Offers options if multiple fix approaches exist
- Handles multiple violations one at a time
- Looks up the rule via Telecontext if unknown

**Use Case:** The primary prompt to fix a specific linting violation after it has been identified and understood.

---

#### 9. listLintingRules

**File:** `prompts/listLintingRules.prompt.md`  
**Parameters:** `ruleset` (ruleset name), `version` (ruleset version)

**Purpose:** Lists all linting rules in a given ruleset and version, including name, description, and severity.

**Use Case:** Full overview of a ruleset before executing linting, or for checking which rules apply to a given API.

---

#### 10. listPSARequirements

**File:** `prompts/listPSARequirements.prompt.md`  
**Parameter:** `psaDoc` (PSA document name)

**Purpose:** Lists all requirements (name and identifier) in a given PSA document.

**Use Case:** Understanding the full scope of PSA requirements reflected in the OWASP linting ruleset.

---

#### 11. showGAPIVersions

**File:** `prompts/showGAPIVersions.prompt.md`  
**Parameters:** None

**Purpose:** Displays current version information:
- Version number of G-API Standards & Conventions
- Version number of Linting Rules
- Main changes compared to the previous version

**Example Usage:**
```
What is the current version of the G-API standards & conventions?
```

**Use Case:** Verify the linting ruleset in use is based on the latest standards version before executing a validation.

---

#### 12. showGoldenAPIPackages

**File:** `prompts/showGoldenAPIPackages.prompt.md`  
**Parameters:** None

**Purpose:** Lists all available Golden API packages and their versions from the Git group `enterprise-api/examples/goldenapipackages` (groupID 870214), focused on the Main/Master branch.

**Use Case:** Finding a well-linted reference API to compare against or use as a baseline.

---

#### 13. showPSAVersions

**File:** `prompts/showPSAVersions.prompt.md`  
**Parameters:** None

**Purpose:** Shows current versions of PSA requirements and PSA documents, including main changes compared to the previous version.

**Use Case:** Ensuring the OWASP ruleset version in use reflects the latest PSA requirements.

---

## 🔧 Tools and Integrations

### Telecontext MCP Server

Used by the agent and all prompts. Key capabilities:

| Tool | Usage |
|---|---|
| `query-company-knowledge` | G-API Standards & Conventions, G-API Guidelines, linting ruleset files, Artifactory URLs |
| `get-psa-requirement` | Retrieve a specific PSA security/privacy requirement |
| `list-psa-requirements` | List all requirements in a PSA document |
| `list-psa-subject-areas-and-req-docs` | Overview of PSA documentation structure |
| GitLab access | Access to `enterprise-api/examples/` repositories (Golden API Packages, AI-friendly Guidelines) |

### Extended Tool Set (Agent & Skills)

The agent and skills additionally use:

| Tool | Usage |
|---|---|
| `vscode` | IDE integration, opening files, reading from Problem Tab via `get_errors()` |
| `execute` | Terminal commands: `node --version`, `npm list`, `spectral --version`, `Get-Process`, etc. |
| `read` | Reading skill files, workspace files, and settings |
| `edit` | Writing/updating `.vscode/settings.json` |
| `search` | `file_search` and `grep_search` for ruleset files and settings keys |
| `web` | Web access (IANA, RFC references, Node.js install page) |
| `agent`, `todo` | Agentic task execution |

---

## 📚 Standards Coverage

| Category | Standards |
|---|---|
| Linting Tools | Stoplight Spectral CLI (`@stoplight/spectral-cli`), VSCode Spectral Plugin (`stoplight.spectral`) |
| Linting Rulesets | GAPI / MAPI / BASIS / OWASP (`@stoplight/spectral-owasp-ruleset`) |
| API Standards | G-API Standards & Conventions (latest version via Telecontext) |
| OpenAPI | OpenAPI Specification 3.0.x and higher |
| HTTP | RFC9110 |
| Data Formats | JSON, JSON Schema, JSON Path, YAML |
| Security | PSA (Privacy and Security Assessment), OWASP API Security Top 10 |
| DT-specific | Deutsche Telekom Artifactory (ruleset distribution), Internal API Governance |

---

## 🚀 Quick Start

### 1. Install the Linter
```
Say "install Linter" to the API-Linter-Helper agent
```
The agent uses the `check-ide`, `check-spectral-cli`, `check-spectral-plugin`, and `configure-spectral-plugin` skills to guide through the full setup.

### 2. Stay Current – Check Standards Versions
```
Use showGAPIVersions prompt
Use showPSAVersions prompt
```

### 3. Validate an API Specification
```
Say "validate API" to the API-Linter-Helper agent
```
All prerequisites are verified via skills before linting executes.

### 4. Understand Linting Violations
```
Use explainLintingRule prompt for a specific violated rule
Use listLintingRules prompt for a full ruleset overview
Use connectPSAReqToGAPI prompt to understand the security rationale
```

### 5. Fix Linting Violations
```
Use fixAPISpec prompt for guided, rule-by-rule remediation
```

---

## 🔄 Typical Workflows

### First-Time Linter Setup
1. `showGAPIVersions` → confirm latest ruleset version
2. `install Linter` (agent) → skills guide installation (CLI or Plugin path)
   - `check-ide` → detect IDE
   - `check-spectral-cli` or `check-spectral-plugin` → check installation
   - `configure-spectral-plugin` → configure `spectral.rulesetFile` automatically
3. Download ruleset file from Artifactory (agent provides URL)
4. `validate API` (agent) → first full linting run

### Regular API Validation
1. `showGAPIVersions` → check for ruleset updates
2. `validate API` (agent) → full prerequisite check via skills + linting
3. `explainLintingRule` → understand specific violations
4. `fixAPISpec` → step-by-step remediation
5. `lint API` (agent) → re-lint to confirm all violations resolved

### Direct Linting (Prerequisites Known)
1. `lint API` (agent) → skip prerequisite checks, lint directly
2. `explainLintingRule` → understand violations
3. `fixAPISpec` → fix violations

### OWASP Security Ruleset Review
1. `listLintingRules` → full OWASP ruleset overview
2. `explainLintingRule` → understand specific OWASP rules
3. `explainPSARequirement` → understand underlying PSA requirements
4. `connectPSAReqToGAPI` → map to G-API design rules

---

## 🔐 Security & Compliance

- OWASP ruleset (`@stoplight/spectral-owasp-ruleset`) supported alongside GAPI, MAPI, and BASIS rulesets
- PSA requirement context available via `explainPSARequirement` and `connectPSAReqToGAPI`
- Linting enforces security patterns defined in G-API Standards & Conventions by default
- Ruleset provenance tracked via Telecontext and Artifactory

---

## 📊 Key Differentiators vs. `api-linting-helper`

This role is the **skill-enhanced variant** of `api-linting-helper`. Key differences:

| Aspect | api-linting-helper | api-linting-helper-skills |
|---|---|---|
| Skills | None – all logic inline in agent | **5 dedicated skill files** |
| IDE detection | Inline in agent | `check-ide` skill |
| CLI check | Inline in agent | `check-spectral-cli` skill (7-step, multi-OS) |
| Plugin check | Inline in agent | `check-spectral-plugin` skill (IDE-aware) |
| Plugin config check | Not present | `check-spectral-plugin-config` skill |
| Plugin auto-config | Not present | `configure-spectral-plugin` skill (writes `.vscode/settings.json`) |
| Reusability | Agent-only | Skills reusable independently of the agent |
| Multi-IDE coverage | Basic | Full: VSCode, JetBrains, Eclipse, Vim, etc. |
| Settings verification | Basic | Workspace vs. user-level, file existence check |

---

## 🎯 Communication Style

| Aspect | Detail |
|---|---|
| Format | Step-by-step guidance with clear commands |
| Commands | Explicit trigger words: `install Linter`, `validate API`, `lint API` |
| Perspective | Tooling and implementation first |
| Tone | Mentor-style: guiding, precise, supportive |
| File changes | Never without explicit developer confirmation |
| Ruleset download | Always via developer – agent provides URL only |
| Skill output | Structured report format with ✅ / ⚠️ / 🚨 status indicators |

---

*Note: This configuration is specifically designed for Deutsche Telekom developers, API architects, and API designers working with Stoplight Spectral and G-API linting rulesets. Access to the Telecontext MCP Server and the Deutsche Telekom Artifactory is required for full functionality.*

