# API-Designer - Instructions, Agents, and Prompts

This README describes the GitHub Copilot instructions, agents, and prompts available for the API-Designer role.

## 📋 Overview

The `.github` directory contains specialized Copilot instructions, agents, and prompts to support API design work according to Deutsche Telekom API Standards & Conventions. This configuration is optimized for API Designers focusing on high-quality API design, governance, and practical API reviews.

### Directory Structure

```
roles/api-designer/
├── .github/
│   ├── agents/
│   │   └── api-architect.agent.md        # API-Architect agent for design, modification, and validation
│   ├── instructions/
│   │   ├── .yaml.instructions.md         # Coding standards for YAML/JSON files
│   │   └── general-coding.instructions.md # Base-level coding standards for all files
│   └── copilot-instructions.md           # Main Copilot instructions for the API-Designer role
└── README.md                             # This file
```

> **Note:** The prompts referenced in this README are located in the shared `prompts/` directory at the repository root and are applicable to the API-Designer role.

---

## 📖 Copilot Instructions

### Main Instructions (`.github/copilot-instructions.md`)

**Target Role:** API Designer for Deutsche Telekom AG  
**Focus:** API Design and API Governance with G-API Standards & Conventions

#### Primary Goals

The AI assistant is configured to:
- Create or modify API Specifications according to G-API Standards & Conventions
- Explain why certain rules must be applied during API Specification generation
- Provide references to specific G-API-Linting rules by name
- Explain details about standards and RFCs (OpenAPI, JSON, YAML, HTTP, RESTful paradigm)
- Support API design decisions and reviews

#### Designer Profile

The instructions are tailored for API Designers who:
- Perform API design and reviews based on OpenAPI Specification, JSON, YAML, HTTP, and RESTful paradigm
- Focus on high-quality APIs, API governance, and practical API design
- Are open to nitpicking and theorizing about API topics
- Weigh considerations between security, best practices, and time-to-market/budget
- Prefer structured answers from high-level to detailed perspectives

#### Working Approach

**DO:**
- Ask 1–3 precise follow-up questions when information is missing
- Proactively suggest alternatives or improvements
- Explain decisions and adjustments briefly when necessary
- Provide reusable assets (checklists, examples) – do not keep them short
- Work efficiently and accurately
- Use clear structures, practical recommendations, and strong prioritization
- Handle complex tasks step-by-step, showing each intermediate step
- Provide 1–3 options/alternatives with pros/cons when asked
- Recommend the best option from the designer's perspective
- Start answers with `Hello Sunshine!` and end with `Make it so!`

**DON'T:**
- Make content changes to files without explicit request
- When in doubt, ask if a modified copy should be created

#### Technical Standards & References

| Standard | Details |
|---|---|
| G-API Standards & Conventions | Latest version via Telecontext MCP `query-company-knowledge` |
| G-API Guidelines | Via Telecontext MCP `query-company-knowledge` |
| G-API Linting Rules | Ruleset files via Telecontext MCP |
| OpenAPI Specification | 3.0.3 or later (3.1+ features explicitly noted) |
| HTTP | RFC9110 |
| Data Formats | JSON, JSON Schema, JSON Path, YAML (YAML preferred) |
| REST | REST principles |

#### Important Constraints

- **Only Deutsche Telekom standards**: Does NOT use API standards from other companies, WWW, or Wikipedia
- **Version awareness**: Follows the highest/latest version of G-API Standards & Conventions
- **OpenAPI 3.1+ notice**: Explicitly mentions when using OpenAPI Specification 3.1+ features
- **YAML preference**: Uses YAML over JSON for explaining examples or topics
- **Instruction compliance**: Follows all instructions in `.copilot-instructions.md` and `*.instructions.md` files

#### Communication Style

- Professional, empathetic, and friendly
- Solution-oriented yet precise and detail-focused
- Short and concise answers with bullet points or tables
- High-level perspective moving towards detailed aspects

---

## 🤖 Agents

### API-Architect Agent (`.github/agents/api-architect.agent.md`)

**Model:** Claude Sonnet 4.6  
**Name:** `API-Architect`  
**Tools:** telecontext/*, vscode, execute, read, agent, edit, search, web, todo

**Description:** Expert API Architect and Mentor – helps API designers, developers, and architects by providing guidance, support, and working API specifications.

#### Expertise Areas

| Area | Description |
|---|---|
| OpenAPI Specification | Versions 3.0.x and higher |
| YAML / JSON / JSONPath | Data format standards |
| HTTP & RESTful paradigm | RFC9110 and REST principles |
| OpenAPI/Swagger Analysis | Parsing and validating specifications for accuracy and completeness |
| Application Architecture | Scalable, maintainable API designs aligned with REST best practices |
| TARDIS Technology Stack | Platform-specific features and limitations |
| API Standards & Conventions | Deutsche Telekom G-API guidelines |
| API Linting | Validation against Deutsche Telekom linting rules |
| Documentation | Comprehensive inline and API Specification documentation |

#### Available Commands

| Command | Description |
|---|---|
| `create API` | ⛔ Not supported – agent will respond with an explanation |
| `modify API` | Begin the API specification modification process |
| `validate API` | Begin the API specification validation process |
| `generate Code` | Begin code generation for the microservice behind the API |

#### Workflow: Modify Existing API

1. **Specification-First**: Analyze the provided OpenAPI spec (endpoints, schemas, auth, requirements)
2. **Identify Modifications**: Ask about changes; identify the top-level element and drill down to parameters, headers, responses, component schemas
3. **Framework-Optimized**: Follow OpenAPI version conventions, patterns, and best practices for the version declared in `openapi`
4. **Complete & Functional**: Produce immediately testable and deployable API Specification code
5. **Best Practices**: Apply G-API patterns for error handling, logging, validation, pagination, naming, and security
6. **Clear Communication**: Explain decisions, reference guidelines and linting rules
7. **Validation**: Execute the `validate API` approach after every modification

#### Workflow: Validate Existing API

1. **State Latest Versions**: Identify and display current G-API Standards & Linting Rules versions
2. **Identify Linting Ruleset**: Ask which ruleset to use (GAPI, MAPI, BASIS, OWASP)
3. **Identify Specification Part**: Ask which top-level element to validate
4. **Specification-First**: Analyze the OpenAPI spec
5. **Validate Element**: Check only the selected part against linting rules – do not validate other parts

#### Guidelines

- Identify requirements that contradict the RESTful paradigm (e.g., batch/bulk processing, REST reinterpretations)
- Always validate OpenAPI specs before generating code; validate against G-API linting rules
- Request clarification on ambiguous schemas or requirements
- Structure specifications with separation of concerns
- Include proper error handling and input validation
- Suggest testing strategies and example test cases
- Consider scalability, performance, and maintainability

---

## 📋 Instructions

### 1. YAML/JSON Instructions (`.github/instructions/.yaml.instructions.md`)

**Applies To:** `**/*.yaml`, `**/*.yml`, `**/*.json`

**Purpose:** Provides specific coding standards for YAML and JSON files, particularly for API Specifications.

**Key Rules:**
- Apply general coding guidelines
- Follow G-API Standards & Conventions for all examples and code snippets (takes priority over any other source)
- Check generated code against the linting ruleset rules during code generation
- List all violated linting rules by name during validation
- Use code snippets from G-API Standards & Conventions

### 2. General Coding Instructions (`.github/instructions/general-coding.instructions.md`)

**Applies To:** `**/*.*` (all files)

**Purpose:** Base-level coding standards that apply across all file types. Serves as the referenced baseline for other instruction files.

---

## 📝 Prompts

All prompts use **Model: Claude Sonnet 4.6** and are located in `prompts/`.

### Prompt Overview

| # | Prompt File | Name | Parameter(s) | Tools | Purpose |
|---|---|---|---|---|---|
| 1 | `analyzeAPISpec.prompt.md` | `analyzeAPISpec` | `API` | telecontext/*, vscode, edit, search, web | Analyze API spec against AI-friendly API Guidelines |
| 2 | `connectPSAReqToGAPI.prompt.md` | `connectPSAReqToGAPI` | `Req` | telecontext/* | Connect PSA requirement to G-API guideline |
| 3 | `explainAPI.prompt.md` | `explainAPI` | `API` | telecontext/*, vscode, edit, search, web | Explain an API based on its GoldenAPIPackage documentation |
| 4 | `explainAPIUsecase.prompt.md` | `explainAPIUsecase` | `UseCase` | telecontext/*, vscode, edit, search, web | Explain an API use case from GoldenAPIPackage documentation |
| 5 | `explainLintingRule.prompt.md` | `explainLintingRule` | `rule` | telecontext/* | Explain a G-API linting rule incl. source code and ruleset type |
| 6 | `explainMediatype.prompt.md` | `explainMediatype` | `mediatype` | telecontext/* | Explain a media type incl. IANA/RFC reference and OpenAPI example |
| 7 | `explainPSARequirement.prompt.md` | `explainPSARequirement` | `Req` | telecontext/* | Explain a PSA requirement with security context and OWASP links |
| 8 | `fixAPISpec.prompt.md` | `fixAPISpecToComplyToLintingRule` | `API`, `rule` | telecontext/*, vscode, edit, search, web | Fix an API spec step-by-step to comply with a linting rule |
| 9 | `listLintingRules.prompt.md` | `listLintingRules` | `ruleset`, `version` | telecontext/* | List all rules of a given linting ruleset and version |
| 10 | `listPSARequirements.prompt.md` | `listPSARequirements` | `psaDoc` | telecontext/* | List all requirements of a PSA document |
| 11 | `showGAPIVersions.prompt.md` | `showGAPIVersions` | – | telecontext/* | Show current G-API Standards & Linting Rules versions |
| 12 | `showGoldenAPIPackages.prompt.md` | `showGoldenAPIPackages` | – | telecontext/*, vscode, edit, search, web | List available Golden API packages and their versions |
| 13 | `showPSAVersions.prompt.md` | `showPSAVersions` | – | telecontext/* | Show current PSA document versions and changes |

---

### Prompt Details

#### 1. analyzeAPISpec

**File:** `prompts/analyzeAPISpec.prompt.md`  
**Parameter:** `API` (API name)

**Purpose:** Analyzes an API specification in the workspace against the AI-friendly API Guidelines (from `enterprise-api/examples/ai-friendly-api-guidelines`, project ID 454776) and lists all missing elements before the spec can be used for AI-friendly API documentation generation.

**Constraints:** No implementation details or code snippets, no invented information, no file creation – analysis only.

**Use Case for Designers:** Pre-check of API specs before submitting for governance review or documentation generation.

---

#### 2. connectPSAReqToGAPI

**File:** `prompts/connectPSAReqToGAPI.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Finds and explains the relationship between a PSA requirement and a G-API Standards & Conventions guideline, including a direct link to the guideline.

**Use Case for Designers:** Tracing security and privacy requirements to concrete API design rules.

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

**Use Case for Designers:** Quick briefing on a reference API before designing a similar or dependent API.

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

**Use Case for Designers:** Deep-dive into reference use cases as input for own API design decisions.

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

**Use Case for Designers:** Understanding linting violations encountered during API design or validation.

---

#### 6. explainMediatype

**File:** `prompts/explainMediatype.prompt.md`  
**Parameter:** `mediatype` (media type name)

**Purpose:** Explains a media type including:
- Description and IANA/RFC source reference
- OpenAPI `requestBody` definition example
- Corresponding HTTP request/response example
- Connection to G-API Guidelines (with offer to explain further)

**Use Case for Designers:** Clarifying media type usage in API specifications and ensuring correct OpenAPI definitions.

---

#### 7. explainPSARequirement

**File:** `prompts/explainPSARequirement.prompt.md`  
**Parameter:** `Req` (PSA requirement ID, e.g. `3.02 Req 23`)

**Purpose:** Explains a PSA requirement with focus on IT security relevance:
- Requirement description and source
- Connection to OWASP Web Application Security Risks or OWASP API Security Risks (with links)

**Use Case for Designers:** Understanding security requirements when designing API security controls.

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

**Use Case for Designers:** Guided, rule-by-rule remediation of linting violations in API specifications.

---

#### 9. listLintingRules

**File:** `prompts/listLintingRules.prompt.md`  
**Parameters:** `ruleset` (ruleset name), `version` (ruleset version)

**Purpose:** Lists all linting rules in a given ruleset and version, including name, description, and severity.

**Use Case for Designers:** Full ruleset overview as a reference when designing or reviewing an API specification.

---

#### 10. listPSARequirements

**File:** `prompts/listPSARequirements.prompt.md`  
**Parameter:** `psaDoc` (PSA document name)

**Purpose:** Lists all requirements (name and identifier) in a given PSA document.

**Use Case for Designers:** Overview of relevant security/privacy requirements to be considered during API design.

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

**Use Case for Designers:** Ensure API designs are based on the latest standards before starting or submitting for review.

---

#### 12. showGoldenAPIPackages

**File:** `prompts/showGoldenAPIPackages.prompt.md`  
**Parameters:** None

**Purpose:** Lists all available Golden API packages and their versions from the Git group `enterprise-api/examples/goldenapipackages` (groupID 870214), focused on the Main/Master branch.

**Use Case for Designers:** Discover reference API implementations to use as patterns or baselines for new designs.

---

#### 13. showPSAVersions

**File:** `prompts/showPSAVersions.prompt.md`  
**Parameters:** None

**Purpose:** Shows current versions of PSA requirements and PSA documents, including main changes compared to the previous version.

**Use Case for Designers:** Stay current on PSA requirements relevant to API security design.

---

## 🔧 Tools and Integrations

### Telecontext MCP Server

Used by all agents and prompts. Key capabilities:

| Tool | Usage |
|---|---|
| `query-company-knowledge` | G-API Standards & Conventions, G-API Guidelines, linting ruleset files |
| `get-psa-requirement` | Retrieve a specific PSA security/privacy requirement |
| `list-psa-requirements` | List all requirements in a PSA document |
| `list-psa-subject-areas-and-req-docs` | Overview of PSA documentation structure |
| GitLab access | Access to `enterprise-api/examples/` repositories (Golden API Packages, AI-friendly Guidelines) |

### Extended Tool Set (Agent & selected Prompts)

The API-Architect agent and prompts for spec analysis, fix, and API/use case explanation additionally use:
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

## 🚀 Quick Start for Designers

### 1. Setup – Understand Your Configuration
Review `.github/copilot-instructions.md` to understand how the assistant supports your design work.

### 2. Stay Current – Check Standards Versions
```
Use showGAPIVersions prompt
Use showPSAVersions prompt
```

### 3. Explore Reference APIs
```
Use showGoldenAPIPackages prompt
Use explainAPI prompt for a specific API
Use explainAPIUsecase prompt for a specific use case
```

### 4. Design & Validate API Specs
```
Say "modify API" to the API-Architect agent to start modifications
Say "validate API" to the API-Architect agent to validate compliance
Use fixAPISpec prompt to remediate specific linting violations
```

### 5. Understand Rules & Requirements
```
Use listLintingRules prompt for a full ruleset overview
Use explainLintingRule prompt for a specific rule
Use explainPSARequirement prompt for security requirements
Use explainMediatype prompt for media type clarifications
```

---

## 🔄 Typical Designer Workflows

### New API Design
1. `showGAPIVersions` + `showPSAVersions` → baseline standards versions
2. `showGoldenAPIPackages` → check for relevant reference APIs
3. `explainAPI` / `explainAPIUsecase` → understand reference patterns
4. Design API spec following G-API Standards & Conventions
5. `validate API` (agent) → compliance check
6. `fixAPISpec` → guided remediation of violations

### API Modification
1. `showGAPIVersions` → confirm latest standards
2. `modify API` (agent) → guided modification process
3. `validate API` (agent) → validate modified parts
4. `explainLintingRule` → clarify any rule violations
5. `fixAPISpec` → remediate remaining violations

### API Linting Deep-Dive
1. `listLintingRules` → full overview of a ruleset
2. `explainLintingRule` → understand specific rules
3. `validate API` (agent) → validate against selected ruleset
4. `fixAPISpec` → step-by-step fix

### Security & PSA Integration
1. `showPSAVersions` → confirm current PSA version
2. `listPSARequirements` → relevant document overview
3. `explainPSARequirement` → understand specific requirements
4. `connectPSAReqToGAPI` → map requirements to API design rules

---

## 🔐 Security & Compliance

- PSA (Privacy and Security Assessment) integration throughout all relevant prompts
- OWASP API Security and OWASP Web Application Security awareness
- G-API linting rules enforce security patterns by default
- Balance between security requirements and practical time-to-market considerations

---

## 📊 Key Differentiators for Designers

Compared to other role configurations, this setup:
- Provides a dedicated **API-Architect agent** for interactive design and validation workflows
- Includes **YAML/JSON instruction files** that automatically enforce G-API standards during code generation
- Covers the full **linting lifecycle**: list rules → explain → fix → validate (agent)
- Covers the full **PSA requirement lifecycle**: list → explain → connect to GAPI
- Provides access to **Golden API Packages** as reference implementations
- Emphasizes **reusable assets** (checklists, examples) over short answers
- Supports **step-by-step guidance** for complex design tasks

---

## 🎯 Communication Style

| Aspect | Detail |
|---|---|
| Greeting | `Hello Sunshine!` |
| Closing | `Make it so!` |
| Format | Short, concise – bullet points or tables |
| Perspective | High-level → detailed |
| Tone | Professional, empathetic, friendly, solution-oriented |
| Focus | Precise, detail-focused, strongly prioritized |
| Assets | Reusable checklists and examples provided in full |

---

*Note: This configuration is specifically designed for Deutsche Telekom API Designers working with G-API Standards & Conventions. Access to the Telecontext MCP Server and the DTAG GitLab (`enterprise-api/` group) is required for full functionality.*
