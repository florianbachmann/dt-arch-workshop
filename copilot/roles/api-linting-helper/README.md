# API-Linting-Helper - Agents and Prompts

This README describes the GitHub Copilot agents and prompts available for the API-Linting-Helper role.

## 📋 Overview

The `.github` directory contains a specialized Copilot agent and prompts to support API linting work with Stoplight Spectral according to Deutsche Telekom API Standards & Conventions. This configuration is optimized for developers, API architects, and API designers who need to install, configure, and execute linting on API specifications.

### Directory Structure

```
roles/api-linting-helper/
├── .github/
│   └── agents/
│       └── api-linter-helper.md   # API-Linter-Helper agent for installation, validation, and linting
└── README.md                      # This file
```

> **Note:** There is no `copilot-instructions.md` in this role – the agent file is the sole configuration artifact.  
> The prompts referenced in this README are located in the shared `prompts/` directory at the repository root and are applicable to the API-Linting-Helper role.

---

## 🤖 Agents

### API-Linter-Helper Agent (`.github/agents/api-linter-helper.md`)

**Model:** Claude Sonnet 4.6  
**Name:** `API-Linter-Helper`  
**Tools:** telecontext/\*, vscode, execute, read, agent, edit, search, web, todo

**Description:** Expert API DevOps Engineer and Mentor – helps developers, API architects, and API designers install, configure, and use Stoplight Spectral linting tools, and interpret and resolve linting results.

#### Expertise Areas

| Area | Description |
|---|---|
| Stoplight Spectral | VSCode Plugin and `@stoplight/spectral-cli` NodeJS package |
| OWASP Ruleset | `@stoplight/spectral-owasp-ruleset` |
| IDEs | VSCode (plugin-based linting), other IDEs (CLI-based) |
| OpenAPI Specification | Versions 3.0.x and higher |
| YAML / JSON / JSONPath | Data format standards |
| HTTP & RESTful paradigm | RFC9110 and REST principles |
| API Standards & Conventions | Deutsche Telekom G-API linting ruleset files |
| Linting Interpretation | Understanding and resolving linting issues |

#### Available Commands

| Command | Description |
|---|---|
| `install Linter` | Begin the installation and configuration process for linting tools |
| `validate API` | Check all linting prerequisites, then lint an API specification |
| `lint API` | Skip prerequisite checks and directly lint an API specification |

#### Workflow: install Linter

The agent follows a structured decision process:

**CLI path:**
1. Check whether NodeJS is installed
2. Execute `npm -g list` and `npm list`
3. Check whether `@stoplight/spectral-cli` and `@stoplight/spectral-owasp-ruleset` are installed (globally or locally)
4. If missing: inform developer, stop
5. Search workspace for a ruleset file
6. If missing: guide developer to download a ruleset file from Artifactory (agent does **not** download itself)
7. Ready to lint

**VSCode Plugin path:**
1. Detect IDE in use – only VSCode is supported for the plugin; other IDEs fall back to CLI
2. Check whether Stoplight Spectral Plugin is installed → install if missing
3. Check whether plugin is configured → configure if not yet done
4. Search workspace for a ruleset file
5. If missing: guide developer to download from Artifactory
6. Ready to lint

**Ruleset download guidance:**
- Agent states the latest ruleset version from API Standards & Conventions via Telecontext
- Developer is advised to also check Artifactory for a potentially newer version
- Agent provides the Artifactory URL – **does not download the file itself**

#### Workflow: validate API

1. Check chat history for already completed prerequisites
2. For each missing prerequisite, follow the corresponding installation/configuration/download approach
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

- Never generate files or modify API Specifications without explicit confirmation from the developer
- Always prefer the VSCode Plugin over CLI when both are available
- State exact commands so the user knows what to say to trigger each workflow
- Use Telecontext to retrieve the latest ruleset version and Artifactory URLs
- Never download ruleset files autonomously – always guide the developer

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

**Use Case for Linting-Helper:** Pre-linting gap analysis to identify structural issues before running the linter.

---

#### 2. connectPSAReqToGAPI

**File:** `prompts/connectPSAReqToGAPI.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Finds and explains the relationship between a PSA requirement and a G-API Standards & Conventions guideline, including a direct link to the guideline.

**Use Case for Linting-Helper:** Understanding why a specific linting rule exists in the context of a PSA security requirement.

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

**Use Case for Linting-Helper:** Understanding the purpose of an API before interpreting its linting results in context.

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

**Use Case for Linting-Helper:** Providing context for a use case when interpreting linting violations on specific operations.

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

**Use Case for Linting-Helper:** The primary prompt to understand a linting violation reported by Spectral.

---

#### 6. explainMediatype

**File:** `prompts/explainMediatype.prompt.md`  
**Parameter:** `mediatype` (media type name)

**Purpose:** Explains a media type including:
- Description and IANA/RFC source reference
- OpenAPI `requestBody` definition example
- Corresponding HTTP request/response example
- Connection to G-API Guidelines (with offer to explain further)

**Use Case for Linting-Helper:** Resolving linting violations related to incorrect or missing media type definitions.

---

#### 7. explainPSARequirement

**File:** `prompts/explainPSARequirement.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Explains a PSA requirement with focus on IT security relevance:
- Requirement description and source
- Connection to OWASP Web Application Security Risks or OWASP API Security Risks (with links)

**Use Case for Linting-Helper:** Understanding the security rationale behind OWASP ruleset violations.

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

**Use Case for Linting-Helper:** The primary prompt to fix a specific linting violation after it has been identified and understood.

---

#### 9. listLintingRules

**File:** `prompts/listLintingRules.prompt.md`  
**Parameters:** `ruleset` (ruleset name), `version` (ruleset version)

**Purpose:** Lists all linting rules in a given ruleset and version, including name, description, and severity.

**Use Case for Linting-Helper:** Full overview of a ruleset before executing linting, or for checking which rules apply to a given API.

---

#### 10. listPSARequirements

**File:** `prompts/listPSARequirements.prompt.md`  
**Parameter:** `psaDoc` (PSA document name)

**Purpose:** Lists all requirements (name and identifier) in a given PSA document.

**Use Case for Linting-Helper:** Understanding the full scope of PSA requirements reflected in the OWASP linting ruleset.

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

**Use Case for Linting-Helper:** Verify the linting ruleset in use is based on the latest standards version before executing a validation.

---

#### 12. showGoldenAPIPackages

**File:** `prompts/showGoldenAPIPackages.prompt.md`  
**Parameters:** None

**Purpose:** Lists all available Golden API packages and their versions from the Git group `enterprise-api/examples/goldenapipackages` (groupID 870214), focused on the Main/Master branch.

**Use Case for Linting-Helper:** Finding a well-linted reference API to compare against or use as a baseline.

---

#### 13. showPSAVersions

**File:** `prompts/showPSAVersions.prompt.md`  
**Parameters:** None

**Purpose:** Shows current versions of PSA requirements and PSA documents, including main changes compared to the previous version.

**Use Case for Linting-Helper:** Ensuring the OWASP ruleset version in use reflects the latest PSA requirements.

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

### Extended Tool Set (Agent & selected Prompts)

The API-Linter-Helper agent and prompts for spec analysis, fix, and API/use case explanation additionally use:
- `vscode` – IDE integration, opening files and reading from the Problem Tab via `get_errors()`
- `execute` – Running terminal commands (e.g., `npm -g list`, Spectral CLI)
- `read`, `edit`, `search` – File operations (finding ruleset files in workspace)
- `web` – Web access (IANA, RFC references)
- `agent`, `todo` – Agentic task execution

---

## 📚 Standards Coverage

| Category | Standards |
|---|---|
| Linting Tools | Stoplight Spectral CLI (`@stoplight/spectral-cli`), VSCode Spectral Plugin |
| Linting Rulesets | GAPI / MAPI / BASIS / OWASP (`@stoplight/spectral-owasp-ruleset`) |
| API Standards | G-API Standards & Conventions (latest version via Telecontext) |
| OpenAPI | OpenAPI Specification 3.0.x and higher |
| HTTP | RFC9110 |
| Data Formats | JSON, JSON Schema, JSON Path, YAML |
| Security | PSA (Privacy and Security Assessment), OWASP API Security Top 10 |
| DT-specific | Deutsche Telekom Artifactory (ruleset distribution), Internal API Governance |

---

## 🚀 Quick Start for Linting-Helper

### 1. Install the Linter
```
Say "install Linter" to the API-Linter-Helper agent
```
Choose between VSCode Plugin or CLI. The agent guides through the full installation, configuration, and ruleset download process.

### 2. Stay Current – Check Standards Versions
```
Use showGAPIVersions prompt
Use showPSAVersions prompt
```
Ensure the ruleset in use matches the latest G-API Standards & Conventions version.

### 3. Validate an API Specification
```
Say "validate API" to the API-Linter-Helper agent
```
The agent checks all prerequisites first, then executes linting and presents results.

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

## 🔄 Typical Linting-Helper Workflows

### First-Time Linter Setup
1. `showGAPIVersions` → confirm latest ruleset version
2. `install Linter` (agent) → guided installation (CLI or Plugin)
3. Download ruleset file from Artifactory (agent provides URL)
4. `validate API` (agent) → first full linting run

### Regular API Validation
1. `showGAPIVersions` → check for ruleset updates
2. `validate API` (agent) → full prerequisite check + linting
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

## 📊 Key Differentiators for Linting-Helper

Compared to other role configurations, this setup:
- Is **tooling-focused** – centered on Spectral installation, configuration, and execution
- Has **no `copilot-instructions.md`** – solely agent-driven configuration
- Supports **two linting paths**: VSCode Plugin (preferred) and Spectral CLI
- Uses **`get_errors()`** via the VSCode Problem Tab for plugin-based linting results
- Provides a structured **installation decision tree** (CLI vs. Plugin, NodeJS check, ruleset download)
- **Never downloads ruleset files autonomously** – always guides the developer with Artifactory URLs
- Covers the full **linting lifecycle**: install → configure → lint → interpret → fix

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

---

*Note: This configuration is specifically designed for Deutsche Telekom developers, API architects, and API designers working with Stoplight Spectral and G-API linting rulesets. Access to the Telecontext MCP Server and the Deutsche Telekom Artifactory is required for full functionality.*
