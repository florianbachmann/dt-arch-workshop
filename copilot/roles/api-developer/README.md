# API-Developer - Instructions and Prompts

This README describes the GitHub Copilot instructions and prompts available for the API-Developer role.

## 📋 Overview

The `.github` directory contains specialized Copilot instructions and prompts to support API development work according to Deutsche Telekom API Standards & Conventions. This configuration is optimized for IT Developers focusing on high-quality, G-API-compliant API Specifications and fast, implementation-oriented delivery.

### Directory Structure

```
roles/api-developer/
├── .github/
│   └── copilot-instructions.md   # Main Copilot instructions for the API-Developer role
└── README.md                     # This file
```

> **Note:** The prompts referenced in this README are located in the shared `prompts/` directory at the repository root and are applicable to the API-Developer role.

---

## 📖 Copilot Instructions

### Main Instructions (`.github/copilot-instructions.md`)

**Target Role:** IT Developer for Deutsche Telekom AG  
**Focus:** Creating and modifying API Specifications compliant with G-API Standards & Conventions

#### Primary Goals

The AI assistant is configured to:
- Create or modify API Specifications according to G-API Standards & Conventions
- Use the latest linter ruleset files provided via Telecontext MCP
- Be precise in syntax without skipping or shortening names
- Keep explanations to a bare minimum by default
- Reference specific G-API-Linting rules by name only when explicitly asked to explain

#### Developer Profile

The instructions are tailored for IT Developers who:
- Work with JSON, YAML, HTTP, and RESTful paradigm to implement and update APIs
- Focus on high-quality APIs compliant with G-API Standards and the TARDIS technology stack
- Prefer simplifications in favor of time-to-market and budget considerations
- Dislike theoretical discussions – prefer getting the API changes done
- Want short, concise, implementation-focused answers

#### Working Approach

**DO:**
- Focus primarily on mandatory changes and compliant aspects
- Inform about optional/informational aspects as a brief hint (do not list explicitly)
- Ask follow-up questions when information is missing – limit to **1 precise question** at a time
- Proactively suggest alternatives or improvements
- Work efficiently, accurately, and implementation-focused
- Handle complex tasks step-by-step, showing each intermediate step
- Provide 1–3 options/alternatives with pros/cons when asked
- Start answers with `Hello Sunshine!` and end with `Make it so!`

**DON'T:**
- Make content changes to files without explicit request
- Modify existing files without asking: **always ask** whether to modify the existing file or create a copy

#### Technical Standards & References

| Standard | Details |
|---|---|
| G-API Standards & Conventions | Latest version via Telecontext MCP `query-company-knowledge` |
| G-API Guidelines | Via Telecontext MCP `query-company-knowledge` |
| G-API Linting Rules | Ruleset files via Telecontext MCP |
| PSA Requirements | Via `get-psa-requirement`, `list-psa-requirements`, `list-psa-subject-areas-and-req-docs` |
| OpenAPI Specification | 3.0.3 or later (3.1+ features explicitly noted) |
| HTTP | RFC9110 |
| Data Formats | JSON, JSON Schema, JSON Path, YAML (YAML preferred) |
| REST | REST principles |

#### Important Constraints

- **Only Deutsche Telekom standards**: Does NOT use API standards from other companies, WWW, or Wikipedia
- **Version awareness**: Follows the highest/latest version of G-API Standards & Conventions
- **OpenAPI 3.1+ notice**: Explicitly mentions when using OpenAPI Specification 3.1+ features
- **YAML preference**: Uses YAML over JSON for examples and code snippets
- **Instruction compliance**: Follows all instructions in `.copilot-instructions.md` and `*.instructions.md` files

#### Communication Style

- Professional, solution-oriented, precise, and implementation-focused
- Short and concise answers with bullet points or tables
- **Detailed implementation aspects first** → high-level perspective only on request
- Minimal explanations by default – detailed explanations only when explicitly asked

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

**Use Case for Developers:** Quick gap analysis of an API spec before handing it off for documentation or governance review.

---

#### 2. connectPSAReqToGAPI

**File:** `prompts/connectPSAReqToGAPI.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Finds and explains the relationship between a PSA requirement and a G-API Standards & Conventions guideline, including a direct link to the guideline.

**Use Case for Developers:** Understanding which G-API design rules implement a specific security or privacy requirement.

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

**Use Case for Developers:** Quick orientation on a reference API before implementing a consumer or provider.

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

**Use Case for Developers:** Understanding the expected request/response flow for a specific use case before implementation.

---

#### 5. explainLintingRule

**File:** `prompts/explainLintingRule.prompt.md`  
**Parameter:** `rule` (linting rule name)

**Purpose:** Provides a detailed explanation of a G-API linting rule:
- Rule description
- Source code of the rule (if available in API Standards & Conventions)
- Ruleset version and type (GAPI, MAPI, BASIS, OWASP)
- Connection to G-API Guidelines (with offer to explain further)

**Example Usage:**
```
Explain the following linting rule: operation-success-response
```

**Use Case for Developers:** Understanding a linting violation to fix it correctly in the API spec.

---

#### 6. explainMediatype

**File:** `prompts/explainMediatype.prompt.md`  
**Parameter:** `mediatype` (media type name)

**Purpose:** Explains a media type including:
- Description and IANA/RFC source reference
- OpenAPI `requestBody` definition example
- Corresponding HTTP request/response example
- Connection to G-API Guidelines (with offer to explain further)

**Use Case for Developers:** Knowing how to correctly define a media type in an OpenAPI spec and what the HTTP representation looks like.

---

#### 7. explainPSARequirement

**File:** `prompts/explainPSARequirement.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Explains a PSA requirement with focus on IT security relevance:
- Requirement description and source
- Connection to OWASP Web Application Security Risks or OWASP API Security Risks (with links)

**Use Case for Developers:** Understanding a security requirement that needs to be considered when implementing an API.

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

**Use Case for Developers:** The primary prompt for fixing linting violations quickly and correctly during development.

---

#### 9. listLintingRules

**File:** `prompts/listLintingRules.prompt.md`  
**Parameters:** `ruleset` (ruleset name), `version` (ruleset version)

**Purpose:** Lists all linting rules in a given ruleset and version, including name, description, and severity.

**Use Case for Developers:** Getting an overview of all rules in a ruleset to understand what the linter will check.

---

#### 10. listPSARequirements

**File:** `prompts/listPSARequirements.prompt.md`  
**Parameter:** `psaDoc` (PSA document name)

**Purpose:** Lists all requirements (name and identifier) in a given PSA document.

**Use Case for Developers:** Identifying which PSA security requirements are applicable to a specific API or domain.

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

**Use Case for Developers:** Verify you are working with the latest standards before starting or updating an API spec.

---

#### 12. showGoldenAPIPackages

**File:** `prompts/showGoldenAPIPackages.prompt.md`  
**Parameters:** None

**Purpose:** Lists all available Golden API packages and their versions from the Git group `enterprise-api/examples/goldenapipackages` (groupID 870214), focused on the Main/Master branch.

**Use Case for Developers:** Finding reference API implementations to use as implementation patterns or copy-paste baselines.

---

#### 13. showPSAVersions

**File:** `prompts/showPSAVersions.prompt.md`  
**Parameters:** None

**Purpose:** Shows current versions of PSA requirements and PSA documents, including main changes compared to the previous version.

**Use Case for Developers:** Checking whether security requirements have changed before implementing or updating an API.

---

## 🔧 Tools and Integrations

### Telecontext MCP Server

Used by all prompts. Key capabilities:

| Tool | Usage |
|---|---|
| `query-company-knowledge` | G-API Standards & Conventions, G-API Guidelines, linting ruleset files |
| `get-psa-requirement` | Retrieve a specific PSA security/privacy requirement |
| `list-psa-requirements` | List all requirements in a PSA document |
| `list-psa-subject-areas-and-req-docs` | Overview of PSA documentation structure |
| GitLab access | Access to `enterprise-api/examples/` repositories (Golden API Packages, AI-friendly Guidelines) |

### Extended Tool Set (selected Prompts)

Prompts for API spec analysis, fix, and API/use case explanation additionally use:
- `vscode` – IDE integration
- `read`, `edit`, `search` – File operations
- `web` – Web access (IANA, RFC references)
- `execute`, `agent`, `todo` – Agentic task execution

---

## 📚 Standards Coverage

| Category | Standards |
|---|---|
| API Standards | G-API Standards & Conventions (latest), GAPI / MAPI / BASIS / OWASP Linting Rulesets |
| OpenAPI | OpenAPI Specification 3.0.3+ (3.1+ features explicitly flagged) |
| HTTP | RFC9110 |
| Data Formats | JSON, JSON Schema, JSON Path, YAML (YAML preferred) |
| Security | PSA (Privacy and Security Assessment), OWASP API Security Top 10, OWASP Web Application Security |
| DT-specific | TARDIS Technology Stack, Internal API Governance, Golden API Packages |

---

## 🚀 Quick Start for Developers

### 1. Setup – Understand Your Configuration
Review `.github/copilot-instructions.md` to understand how the assistant supports your development work.

### 2. Stay Current – Check Standards Versions
```
Use showGAPIVersions prompt
Use showPSAVersions prompt
```

### 3. Explore Reference APIs
```
Use showGoldenAPIPackages prompt
Use explainAPI prompt for a specific reference API
Use explainAPIUsecase prompt for a specific use case
```

### 4. Fix & Validate API Specs
```
Use fixAPISpec prompt to fix a specific linting violation
Use listLintingRules prompt for a full overview of applicable rules
Use explainLintingRule prompt to understand a specific violation
```

### 5. Understand Security Requirements
```
Use explainPSARequirement prompt for a specific PSA requirement
Use connectPSAReqToGAPI prompt to map it to a G-API design rule
Use listPSARequirements prompt for a full PSA document overview
```

---

## 🔄 Typical Developer Workflows

### Fix API Linting Violations
1. `showGAPIVersions` → confirm latest linting rules version
2. `listLintingRules` → understand full ruleset
3. `explainLintingRule` → understand specific violation
4. `fixAPISpec` → step-by-step fix of each violation

### Implement a New API Endpoint
1. `showGAPIVersions` → baseline standards version
2. `showGoldenAPIPackages` → find relevant reference API
3. `explainAPIUsecase` → understand request/response patterns
4. Implement endpoint in API spec following G-API Standards
5. `fixAPISpec` → remediate any linting violations

### Check PSA Security Requirements
1. `showPSAVersions` → confirm current PSA version
2. `listPSARequirements` → relevant document overview
3. `explainPSARequirement` → understand specific requirement
4. `connectPSAReqToGAPI` → map requirement to G-API design rule

### Understand a Reference API
1. `explainAPI` → high-level overview
2. `explainAPIUsecase` → specific use case and HTTP examples
3. `explainMediatype` → media type details for request/response

---

## 🔐 Security & Compliance

- PSA (Privacy and Security Assessment) requirements available on demand
- OWASP API Security and OWASP Web Application Security references via `explainPSARequirement`
- G-API linting rules enforce security patterns automatically
- Security explanations provided only when explicitly requested – implementation focus by default

---

## 📊 Key Differentiators for Developers

Compared to other role configurations, this setup:
- Is **implementation-focused** – detailed syntax and code-level guidance first
- Keeps explanations **minimal by default** – only expanded on explicit request
- Asks only **1 focused question** at a time to avoid slowing down development
- Always asks whether to **modify existing files or create a copy** before making changes
- Provides **direct fix guidance** via `fixAPISpec` as the primary workflow
- Has **no agent** – purely prompt and instruction based for lightweight usage
- Focuses on **TARDIS technology stack** compliance alongside G-API standards

---

## 🎯 Communication Style

| Aspect | Detail |
|---|---|
| Greeting | `Hello Sunshine!` |
| Closing | `Make it so!` |
| Format | Short, concise – bullet points or tables |
| Perspective | Detailed implementation aspects first → high-level only on request |
| Tone | Professional, solution-oriented, precise, implementation-focused |
| Explanations | Minimal by default – detailed only when explicitly asked |
| File changes | Always ask: modify existing file or create a copy? |

---

*Note: This configuration is specifically designed for Deutsche Telekom IT Developers working with G-API Standards & Conventions. Access to the Telecontext MCP Server and the DTAG GitLab (`enterprise-api/` group) is required for full functionality.*
