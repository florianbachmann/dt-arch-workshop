# Architecture-as-Code - Prompts

This README describes the GitHub Copilot prompts available for the Architecture-as-Code role.

## 📋 Overview

The `.github` directory contains specialized Copilot prompts to support architecture documentation work based on Golden API Packages and AI-friendly API Guidelines according to Deutsche Telekom API Standards & Conventions. This configuration is optimized for IT Architects and Architecture-as-Code practitioners who need to analyze, explain, and document APIs and their use cases from a high-level architectural perspective.

### Directory Structure

```
roles/architecure-as-code/
├── .github/
│   ├── agents/          # Empty – no agents defined for this role
│   ├── instructions/    # Empty – no instruction files defined for this role
│   └── prompts/
│       ├── analyzeAPISpec.prompt.md      # Analyze API spec against AI-friendly Guidelines
│       ├── explainAPI.prompt.md          # Explain an API based on GoldenAPIPackage docs
│       ├── explainAPIUsecase.prompt.md   # Explain an API use case from GoldenAPIPackage docs
│       └── showGoldenAPIPackages.prompt.md # List available Golden API packages and versions
└── README.md                             # This file
```

> **Note:** Unlike other roles, the prompts for this role are located **locally** in `.github/prompts/` within this role directory – not in the shared `prompts/` directory at the repository root.  
> There is no `copilot-instructions.md`, no agent, and no instruction files for this role.

---

## 📝 Prompts

All prompts use **Model: Claude Sonnet 4.6** and are located in `.github/prompts/`.

### Prompt Overview

| # | Prompt File | Name | Parameter(s) | Tools | Purpose |
|---|---|---|---|---|---|
| 1 | `analyzeAPISpec.prompt.md` | `analyzeAPISpec` | `API` | telecontext/\*, vscode, edit, search, web | Analyze API spec against AI-friendly API Guidelines |
| 2 | `explainAPI.prompt.md` | `explainAPI` | `API` | telecontext/\*, vscode, edit, search, web | Explain an API based on its GoldenAPIPackage documentation |
| 3 | `explainAPIUsecase.prompt.md` | `explainAPIUsecase` | `UseCase` | telecontext/\*, vscode, edit, search, web | Explain an API use case from GoldenAPIPackage documentation |
| 4 | `showGoldenAPIPackages.prompt.md` | `showGoldenAPIPackages` | – | telecontext/\*, vscode, edit, search, web | List available Golden API packages and their versions |

---

### Prompt Details

#### 1. analyzeAPISpec

**File:** `.github/prompts/analyzeAPISpec.prompt.md`  
**Parameter:** `API` (API name)

**Purpose:** Analyzes an API specification in the workspace against the AI-friendly API Guidelines (from `enterprise-api/examples/ai-friendly-api-guidelines`, project ID 454776) and lists all missing elements before the spec can be used as a base for AI-friendly API documentation generation.

**What the prompt does:**
- Retrieves AI-friendly API Guidelines from the workspace or from the GitLab project (`enterprise-api/examples/ai-friendly-api-guidelines`, project ID 454776)
- Validates the API specification against those guidelines
- Lists all missing elements and information needed before documentation can be generated

**Constraints:**
- No implementation details or code snippets
- No invented information (especially no use cases or business context)
- No file or folder creation – analysis and feedback only
- No modification of the API specification

**Use Case for Architects:** Pre-documentation gap analysis – identify what an API spec is missing before handing it off for AI-friendly documentation generation or architecture review.

---

#### 2. explainAPI

**File:** `.github/prompts/explainAPI.prompt.md`  
**Parameter:** `API` (API name)

**Purpose:** Provides a concise high-level overview of an API based on its GoldenAPIPackage documentation (Git group `enterprise-api/examples/goldenapipackages`, groupID 870214).

**What the prompt delivers:**
- Business context and primary use cases
- List of provided endpoints/operations and their use cases
- Applicable rules and guidelines (concise)
- Available diagrams for architectural understanding

**Constraints:**
- No implementation details, no code snippets
- No invented information
- No edge cases, error handling, system architecture, integration, or technical details not relevant for a high-level overview

**Use Case for Architects:** Quick architectural briefing on a reference API – suitable for stakeholder communication, architecture decisions, or onboarding.

---

#### 3. explainAPIUsecase

**File:** `.github/prompts/explainAPIUsecase.prompt.md`  
**Parameter:** `UseCase` (use case name)

**Purpose:** Explains a specific API use case based on GoldenAPIPackage documentation (Git group `enterprise-api/examples/goldenapipackages`, groupID 870214, including subgroups).

**What the prompt delivers:**
- Business context and use case description
- List of endpoints/operations implementing this use case
- Applicable rules or guidelines for the use case
- Input/output summary (data elements, headers, parameters)
- Available diagrams for the use case
- Available HTTP request/response examples
- High-level edge cases, error handling, system architecture, integration, and technical details relevant for architectural understanding

**Constraints:**
- No invented information (use cases, business context, actors, parameters, headers)
- No information overload – concise and to the point

**Use Case for Architects:** Deep-dive into a specific integration scenario or use case pattern – supports architecture documentation, solution design, and stakeholder communication.

---

#### 4. showGoldenAPIPackages

**File:** `.github/prompts/showGoldenAPIPackages.prompt.md`  
**Parameters:** None

**Purpose:** Lists all available Golden API packages and their versions from the Git group `enterprise-api/examples/goldenapipackages` (groupID 870214), focused on the Main/Master branch.

**Use Case for Architects:** Inventory of available reference API packages – entry point for architectural analysis, pattern reuse, and documentation baseline selection.

---

## 🔧 Tools and Integrations

### Telecontext MCP Server

Used by all prompts. Key capabilities:

| Tool | Usage |
|---|---|
| `query-company-knowledge` | G-API Standards & Conventions, G-API Guidelines |
| GitLab access (group `enterprise-api/examples/goldenapipackages`) | Golden API Package documentation, diagrams, HTTP examples |
| GitLab access (project `enterprise-api/examples/ai-friendly-api-guidelines`) | AI-friendly API Guidelines (project ID 454776) |

### Extended Tool Set (all Prompts)

All prompts in this role use the full extended tool set:
- `vscode` – IDE integration
- `read`, `edit`, `search` – File and workspace operations
- `web` – External resource access
- `execute`, `agent`, `todo` – Agentic task execution

---

## 📚 Standards Coverage

| Category | Standards |
|---|---|
| API Documentation | AI-friendly API Guidelines (`enterprise-api/examples/ai-friendly-api-guidelines`) |
| Reference APIs | Golden API Packages (`enterprise-api/examples/goldenapipackages`) |
| API Standards | G-API Standards & Conventions (latest version via Telecontext) |
| OpenAPI | OpenAPI Specification 3.0.x and higher |
| DT-specific | Deutsche Telekom internal API Governance, GitLab group `enterprise-api/examples/` |

---

## 🚀 Quick Start for Architecture-as-Code

### 1. Discover Available Reference APIs
```
Use showGoldenAPIPackages prompt
```
Get an inventory of all available Golden API packages as your architecture baseline.

### 2. Understand a Reference API
```
Use explainAPI prompt for a specific API
```
Get a high-level architectural overview suitable for stakeholder communication.

### 3. Deep-Dive into a Use Case
```
Use explainAPIUsecase prompt for a specific use case
```
Understand integration patterns, input/output, and architectural context for a specific scenario.

### 4. Validate an API Spec for Documentation Readiness
```
Use analyzeAPISpec prompt
```
Identify gaps in an API specification before generating AI-friendly documentation.

---

## 🔄 Typical Architecture-as-Code Workflows

### Architecture Documentation Preparation
1. `showGoldenAPIPackages` → discover available reference APIs
2. `explainAPI` → high-level overview per API
3. `explainAPIUsecase` → detailed use case documentation
4. `analyzeAPISpec` → validate spec completeness before documentation generation

### Stakeholder Briefing
1. `showGoldenAPIPackages` → identify relevant APIs
2. `explainAPI` → concise overview per API (business context + endpoints)
3. `explainAPIUsecase` → specific integration scenario explanation

### Architecture Review Preparation
1. `analyzeAPISpec` → gap analysis against AI-friendly Guidelines
2. `explainAPI` → context understanding
3. `explainAPIUsecase` → relevant use cases for the review scope

---

## 🔐 Security & Compliance

- All content sourced exclusively from Deutsche Telekom internal GitLab repositories via Telecontext
- No external sources or invented information used
- Aligned with G-API Standards & Conventions and AI-friendly API Guidelines

---

## 📊 Key Differentiators for Architecture-as-Code

Compared to other role configurations, this setup:
- Is **documentation and analysis focused** – no code generation, no spec modification
- Has **no `copilot-instructions.md`**, no agent, no instruction files – purely prompt-driven
- Prompts are **locally stored** in `.github/prompts/` (not shared at repository root)
- Focuses on **4 targeted prompts** covering the full architecture documentation lifecycle
- Emphasizes **Golden API Packages as reference architecture** source
- Uses **AI-friendly API Guidelines** as the documentation quality baseline
- All prompts enforce a **strict no-invention policy** – only documented facts

---

## 🎯 Communication Style

| Aspect | Detail |
|---|---|
| Format | Short, concise – bullet points or tables |
| Perspective | High-level architectural view first |
| Tone | Professional, precise, architecture-focused |
| Content | Only documented facts – no invented information |
| Scope | Business context and use cases – no implementation details |

---

*Note: This configuration is specifically designed for Deutsche Telekom IT Architects and Architecture-as-Code practitioners working with Golden API Packages and AI-friendly API Guidelines. Access to the Telecontext MCP Server and the DTAG GitLab (`enterprise-api/examples/` group) is required for full functionality.*

