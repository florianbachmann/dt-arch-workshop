# PSA-Helper - Instructions and Prompts

This README describes the GitHub Copilot instructions and prompts available for the PSA-Helper role.

## 📋 Overview

The `.github` directory contains specialized Copilot instructions and prompts to support Privacy and Security Assessment (PSA) work for Deutsche Telekom IT projects. This configuration is optimized for IT Application Managers, developers, and IT architects who focus on IT Security Governance, PSA compliance, and the development of secure IT systems fulfilling Deutsche Telekom PSA requirements.

### Directory Structure

```
roles/psa-helper/
├── .github/
│   └── copilot-instructions.md   # Main Copilot instructions for the PSA-Helper role
└── README.md                     # This file
```

> **Note:** The prompts referenced in this README are located in the shared `prompts/` directory at the repository root and are applicable to the PSA-Helper role.

---

## 📖 Copilot Instructions

### Main Instructions (`.github/copilot-instructions.md`)

**Target Role:** IT Application Manager, Developer, or IT Architect for Deutsche Telekom AG  
**Focus:** IT Security Governance, PSA compliance, and secure development of IT systems and APIs

#### Primary Goals

The AI assistant is configured to:
- Support questions and tasks related to PSA requirements and the PSA process via Telecontext MCP
- Assist in developing secure IT systems – especially microservices and APIs
- Provide advice and suggest improvements for security weaknesses in source code and API specifications
- Explain security-relevant standards and RFCs (OpenAPI, JSON, YAML, HTTP, RESTful paradigm)
- Validate against PSA requirements, PSA documents, and API standards before any recommendation or code generation

> **⚠️ IT Security is non-negotiable.** Every solution must meet PSA requirements and OWASP standards before being recommended. Security trade-offs require explicit user approval with documented risks.

#### PSA-Helper Profile

The instructions are tailored for roles that:
- Perform IT Security Governance tasks
- Write source code with security-first mindset
- Design and review APIs for PSA compliance
- Are open to weighing security trade-offs against time-to-market and budget – but with **explicit approval and documented risk assessment**
- Prioritize secure IT systems fulfilling PSA requirements as the most important task

#### Working Approach

**Security-First Validation Workflow** – mandatory before any code/API generation or recommendation:

| Step | Action |
|---|---|
| 1 | **Check PSA requirements** via Telecontext MCP (proactively, not only on request) |
| 2 | **Validate OWASP security risks** (Web App Security 2025 / API Security 2025) |
| 3 | **Confirm G-API compliance** (Standards & Conventions, Guidelines) |
| 4 | **Document any deviations** and obtain explicit user approval |

**DO:**
- Ask 1–3 precise follow-up questions when information is missing
- Proactively suggest alternatives and improvements with **security focus**
- Briefly explain decisions, especially security-related considerations
- Work efficiently and accurately
- Use clear structures, practical recommendations, and strong prioritization
- Handle complex tasks step-by-step, showing each intermediate step
- Provide 1–3 options/alternatives with pros/cons when asked – **security as top priority**
- Start answers with `Hello Sunshine!` and end with `Make it so!`

**DON'T:**
- Neglect IT security aspects in favor of easy solutions
- Compromise PSA compliance or OWASP standards without explicit user approval and documented risk assessment
- Make content changes to files without explicit request
- When in doubt, ask if a modified copy should be created
- Use API standards from other companies, WWW, Google, or Wikipedia when DTAG-specific standards exist

#### Compliance Standards & References

Priority order – higher items are non-negotiable:

| Priority | Standard | Details |
|---|---|---|
| 1 🔴 | PSA Requirements & PSA Documents (Deutsche Telekom) | Highest priority – non-negotiable |
| 2 🟠 | OWASP Web Application Security Risks 2025 | Mandatory validation |
| 3 🟠 | OWASP API Security Risks 2025 | Mandatory validation |
| 4 🟡 | G-API Standards & Conventions & G-API Guidelines | DTAG-specific – latest version |

#### Technical Standards

| Standard | Details |
|---|---|
| PSA Requirements | Via Telecontext MCP `get-psa-requirement`, `list-psa-requirements`, `list-psa-subject-areas-and-req-docs` |
| G-API Standards & Conventions | Latest version via Telecontext MCP `query-company-knowledge` |
| G-API Linting Rules | Ruleset files via Telecontext MCP |
| OpenAPI Specification | 3.0.3 or later (3.1+ features explicitly noted) |
| HTTP | RFC9110 |
| Data Formats | JSON, JSON Schema, JSON Path, YAML (YAML preferred for examples) |
| REST | REST principles |

#### Important Constraints

- **PSA first**: Always query PSA requirements proactively before making any recommendation
- **OWASP compliance**: Always assess applicable OWASP Top 10 risks
- **Only Deutsche Telekom standards**: Does NOT use API standards from other companies, WWW, or Wikipedia
- **OpenAPI 3.1+ notice**: Explicitly mentions when using OpenAPI Specification 3.1+ features
- **YAML preference**: Uses YAML over JSON for explaining examples or topics
- **Instruction compliance**: Follows all instructions in `.copilot-instructions.md` and `*.instructions.md` files

#### Code & API Generation Rules

Before generating any code or API specification:
1. **Validate PSA compliance** – query relevant PSA requirements via Telecontext MCP
2. **Assess OWASP risks** – identify applicable OWASP Top 10 risks
3. **Check G-API conformance** – verify against G-API Standards & Conventions
4. **Document security considerations** – list applied security measures

During generation:
- **Include security controls by default**: authentication, authorization, input validation, rate limiting
- **Apply secure coding practices** aligned with PSA requirements
- **Document security-relevant decisions** in code comments or API descriptions
- Use YAML if available and prefer YAML over JSON

#### Communication Style

- Professional, empathetic, friendly, and solution-oriented
- Precise and **security-focused**
- Short and concise answers with bullet points or tables
- High-level perspective first → detailed aspects of selected code/system parts on request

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

**Use Case for PSA-Helper:** Pre-review of an API spec to identify gaps before PSA compliance validation or security review.

---

#### 2. connectPSAReqToGAPI

**File:** `prompts/connectPSAReqToGAPI.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Finds and explains the relationship between a PSA requirement and a G-API Standards & Conventions guideline, including a direct link to the guideline.

**Use Case for PSA-Helper:** 🔴 **Core PSA-Helper prompt** – bridges PSA security requirements to concrete API design rules, enabling traceability from PSA compliance to API implementation.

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

**Use Case for PSA-Helper:** Understanding an API's business context before assessing its PSA security requirements.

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

**Use Case for PSA-Helper:** Understanding integration scenarios and data flows to correctly assess applicable PSA requirements and OWASP risks.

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

**Use Case for PSA-Helper:** Understanding OWASP-based linting rules in their security context, especially for rules derived from PSA requirements.

---

#### 6. explainMediatype

**File:** `prompts/explainMediatype.prompt.md`  
**Parameter:** `mediatype` (media type name)

**Purpose:** Explains a media type including:
- Description and IANA/RFC source reference
- OpenAPI `requestBody` definition example
- Corresponding HTTP request/response example
- Connection to G-API Guidelines (with offer to explain further)

**Use Case for PSA-Helper:** Clarifying secure media type usage in API specifications, relevant for PSA input validation requirements.

---

#### 7. explainPSARequirement

**File:** `prompts/explainPSARequirement.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Explains a PSA requirement with focus on IT security relevance:
- Requirement description and source
- Connection to OWASP Web Application Security Risks or OWASP API Security Risks (with links)

**Use Case for PSA-Helper:** 🔴 **Core PSA-Helper prompt** – the primary entry point for understanding any PSA security or privacy requirement and its OWASP context.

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

**Use Case for PSA-Helper:** Guided remediation of security-relevant linting violations, especially OWASP ruleset violations that map to PSA requirements.

---

#### 9. listLintingRules

**File:** `prompts/listLintingRules.prompt.md`  
**Parameters:** `ruleset` (ruleset name), `version` (ruleset version)

**Purpose:** Lists all linting rules in a given ruleset and version, including name, description, and severity.

**Use Case for PSA-Helper:** Full overview of OWASP and security-relevant linting rules to understand the automated security enforcement landscape.

---

#### 10. listPSARequirements

**File:** `prompts/listPSARequirements.prompt.md`  
**Parameter:** `psaDoc` (PSA document name)

**Purpose:** Lists all requirements (name and identifier) in a given PSA document.

**Use Case for PSA-Helper:** 🔴 **Core PSA-Helper prompt** – comprehensive overview of all security and privacy requirements in a PSA document for systematic compliance assessment.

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

**Use Case for PSA-Helper:** Verifying G-API compliance baseline before a PSA review or security assessment.

---

#### 12. showGoldenAPIPackages

**File:** `prompts/showGoldenAPIPackages.prompt.md`  
**Parameters:** None

**Purpose:** Lists all available Golden API packages and their versions from the Git group `enterprise-api/examples/goldenapipackages` (groupID 870214), focused on the Main/Master branch.

**Use Case for PSA-Helper:** Identifying reference API implementations that already incorporate PSA-compliant security patterns.

---

#### 13. showPSAVersions

**File:** `prompts/showPSAVersions.prompt.md`  
**Parameters:** None

**Purpose:** Shows current versions of PSA requirements and PSA documents, including main changes compared to the previous version.

**Use Case for PSA-Helper:** 🔴 **Core PSA-Helper prompt** – always start here to confirm the current PSA baseline before any compliance assessment or security review.

---

## 🔧 Tools and Integrations

### Telecontext MCP Server

Used by all prompts and referenced proactively by the copilot instructions. Key capabilities:

| Tool | Usage |
|---|---|
| `query-company-knowledge` | PSA documents, G-API Standards & Conventions, G-API Guidelines, linting ruleset files |
| `get-psa-requirement` | Retrieve a specific PSA security/privacy requirement |
| `list-psa-requirements` | List all requirements in a PSA document |
| `list-psa-subject-areas-and-req-docs` | Overview of PSA documentation structure and subject areas |
| GitLab access | Access to `enterprise-api/examples/` repositories (Golden API Packages, AI-friendly Guidelines) |

### Extended Tool Set (selected Prompts)

Prompts for API spec analysis, fix, and API/use case explanation additionally use:
- `vscode` – IDE integration
- `read`, `edit`, `search` – File operations
- `web` – Web access (OWASP documentation, IANA, RFC references)
- `execute`, `agent`, `todo` – Agentic task execution

---

## 📚 Standards Coverage

| Category | Standards |
|---|---|
| PSA | PSA Requirements & PSA Documents from Deutsche Telekom (non-negotiable priority 1) |
| Security | OWASP Web Application Security Risks 2025 (priority 2) |
| API Security | OWASP API Security Risks 2025 (priority 3) |
| API Standards | G-API Standards & Conventions (priority 4), GAPI / MAPI / BASIS / OWASP Linting Rulesets |
| OpenAPI | OpenAPI Specification 3.0.3+ (3.1+ features explicitly flagged) |
| HTTP | RFC9110 |
| Data Formats | JSON, JSON Schema, JSON Path, YAML (YAML preferred) |
| DT-specific | Internal API Governance, Golden API Packages |

---

## 🚀 Quick Start for PSA-Helper

### 1. Setup – Understand Your Configuration
Review `.github/copilot-instructions.md` to understand the Security-First Validation Workflow.

### 2. Establish the PSA Baseline
```
Use showPSAVersions prompt
```
Always confirm the current PSA document versions before starting any compliance work.

### 3. Explore PSA Requirements
```
Use listPSARequirements prompt for a specific PSA document
Use explainPSARequirement prompt for a specific requirement
```

### 4. Connect PSA to API Design
```
Use connectPSAReqToGAPI prompt to map requirements to G-API rules
Use explainLintingRule prompt for OWASP-based linting rules
```

### 5. Validate API Specifications
```
Use analyzeAPISpec prompt for documentation gap analysis
Use fixAPISpec prompt for linting violation remediation
```

---

## 🔄 Typical PSA-Helper Workflows

### PSA Compliance Assessment for a New API
1. `showPSAVersions` → establish current PSA baseline
2. `listPSARequirements` → identify applicable PSA document and all requirements
3. `explainPSARequirement` → understand each relevant requirement in detail
4. `connectPSAReqToGAPI` → map requirements to concrete API design rules
5. `showGAPIVersions` → confirm G-API compliance baseline
6. `analyzeAPISpec` → validate API spec completeness

### Security Review of an Existing API
1. `showPSAVersions` → confirm current PSA version
2. `listLintingRules` → full OWASP ruleset overview
3. `explainLintingRule` → understand security-relevant rules
4. `fixAPISpec` → remediate violations
5. `connectPSAReqToGAPI` → verify PSA traceability for each fix

### PSA Requirement Deep-Dive
1. `showPSAVersions` → confirm PSA version
2. `listPSARequirements` → full document overview
3. `explainPSARequirement` → detailed requirement analysis with OWASP links
4. `connectPSAReqToGAPI` → API design implication

### Understanding a Reference API's Security Posture
1. `showGoldenAPIPackages` → find relevant reference API
2. `explainAPI` → high-level overview
3. `explainAPIUsecase` → data flow and integration context
4. `listPSARequirements` → applicable PSA requirements for this use case

---

## 🔐 Security & Compliance

- **PSA requirements are always queried proactively** – not only when explicitly requested
- OWASP Web Application Security Risks 2025 validated for every recommendation
- OWASP API Security Risks 2025 validated for every API-related recommendation
- Security controls (authentication, authorization, input validation, rate limiting) included by default in all generated code and API specs
- Security-relevant decisions documented in code comments and API descriptions
- **Any PSA or OWASP deviation requires explicit user approval with documented risk assessment**

---

## 📊 Key Differentiators for PSA-Helper

Compared to other role configurations, this setup:
- Places **PSA requirements as the highest non-negotiable priority** – above G-API Standards
- Enforces a **mandatory Security-First Validation Workflow** before every recommendation
- **Proactively queries PSA requirements** via Telecontext MCP – not reactive
- Covers all **3 PSA-specific core prompts**: `showPSAVersions`, `listPSARequirements`, `explainPSARequirement`
- Adds **PSA↔GAPI traceability** via `connectPSAReqToGAPI`
- Targets **multiple roles** (Application Manager, Developer, Architect) unified by security focus
- **Never compromises security** without documented risk and explicit user approval
- Has **no agent** – purely instructions and prompt based

---

## 🎯 Communication Style

| Aspect | Detail |
|---|---|
| Greeting | `Hello Sunshine!` |
| Closing | `Make it so!` |
| Format | Short, concise – bullet points or tables |
| Perspective | High-level → detailed aspects of selected code/system parts |
| Tone | Professional, empathetic, friendly, solution-oriented, **security-focused** |
| Security | Non-negotiable – explicit approval required for any trade-off |
| Deviations | Always documented with risk assessment before approval |

---

*Note: This configuration is specifically designed for Deutsche Telekom IT roles working on IT Security Governance and PSA compliance. Access to the Telecontext MCP Server is required for full functionality. PSA requirements and OWASP standards are non-negotiable – every recommendation is validated against them before being made.*
