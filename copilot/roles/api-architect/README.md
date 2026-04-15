# API-Architect - Instructions and Prompts

This README describes the GitHub Copilot instructions and prompts available for the API-Architect role.

## 📋 Overview

The `.github` directory contains specialized Copilot instructions and prompts to support API architecture and governance work according to Deutsche Telekom API Standards & Conventions. This configuration is optimized for IT Architects focusing on high-quality API design, governance, and strategic API decisions.

### Directory Structure

```
roles/api-architect/
├── .github/
│   └── copilot-instructions.md   # Main Copilot instructions for the API-Architect role
└── README.md                     # This file
```

> **Note:** The prompts referenced in this README are located in the shared `prompts/` directory at the repository root and are applicable to the API-Architect role.

---

## 📖 Copilot Instructions

### Main Instructions (`.github/copilot-instructions.md`)

**Target Role:** IT Architect for Deutsche Telekom AG  
**Focus:** API Design, API Governance, and Strategic API Architecture

#### Primary Goals

The AI assistant is configured to:
- Create or modify API Specifications according to G-API Standards & Conventions
- Explain why certain rules must be applied during API Specification generation
- Provide references to specific G-API-Linting rules by name
- Explain details about standards and RFCs (OpenAPI, JSON, YAML, HTTP, RESTful paradigm)
- Support strategic API architecture decisions

#### Architect Profile

The instructions are tailored for IT Architects who:
- Perform API design and reviews based on OpenAPI Specification, JSON, YAML, HTTP, and RESTful paradigm
- Focus on high-quality APIs, API governance, and practical API design
- Are open to nitpicking and theorizing about API topics
- Weigh considerations between security, best practices, and time-to-market/budget
- Prioritize API Design and API Governance as their most important tasks

#### Working Approach

**DO:**
- Ask 1–3 precise follow-up questions when information is missing
- Proactively suggest alternatives or improvements
- Explain decisions and adjustments briefly when necessary
- Work efficiently and accurately
- Use clear structures, practical recommendations, and strong prioritization
- Handle complex tasks step-by-step, showing each intermediate step
- Provide 1–3 options/alternatives with pros/cons when asked
- Recommend the best option from the architect's perspective
- Start answers with `Hello Sunshine!` and end with `Make it so!`

**DON'T:**
- Make content changes to files without explicit request
- When in doubt, ask if a modified copy should be created

#### Technical Standards & References

| Standard | Details |
|---|---|
| G-API Standards & Conventions | Latest version via Telecontext MCP |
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
- **YAML preference**: Uses YAML over JSON for explaining examples or topics
- **Instruction compliance**: Follows all instructions in `.copilot-instructions.md` and `*.instructions.md` files

#### Communication Style

- Professional, empathetic, and friendly
- Solution-oriented yet precise and detail-focused
- Short and concise answers with bullet points or tables
- High-level perspective moving towards detailed aspects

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

### Extended Tool Set (selected prompts)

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

## 🚀 Quick Start for Architects

### 1. Setup – Understand Your Configuration
Review `.github/copilot-instructions.md` to understand how the assistant supports your architectural work.

### 2. Stay Current – Check Standards Versions
```
Use showGAPIVersions prompt
Use showPSAVersions prompt
```

### 3. Explore Available APIs
```
Use showGoldenAPIPackages prompt
Use explainAPI prompt for a specific API
```

### 4. Analyze & Fix API Specs
```
Use analyzeAPISpec prompt to validate against AI-friendly Guidelines
Use fixAPISpec prompt to remediate linting violations
```

### 5. Understand Rules & Requirements
```
Use explainLintingRule prompt
Use explainPSARequirement prompt
Use connectPSAReqToGAPI prompt
```

---

## 🔄 Typical Architect Workflows

### API Governance Review
1. `showGAPIVersions` → confirm latest standards
2. `analyzeAPISpec` → validate spec against guidelines
3. `explainLintingRule` → clarify any rule violations
4. `fixAPISpec` → guided remediation
5. Document rationale for architectural decisions

### New API Design
1. `showGAPIVersions` + `showPSAVersions` → baseline versions
2. `showGoldenAPIPackages` → check for relevant reference APIs
3. Design spec following G-API Standards
4. `listLintingRules` → full ruleset overview for compliance check
5. `listPSARequirements` → integrate security requirements

### PSA Compliance Assessment
1. `showPSAVersions` → confirm current PSA version
2. `listPSARequirements` → relevant document overview
3. `explainPSARequirement` → understand specific requirements
4. `connectPSAReqToGAPI` → map requirements to API design rules

### API Onboarding / Knowledge Transfer
1. `explainAPI` → API overview for stakeholders
2. `explainAPIUsecase` → specific use case deep-dives
3. `explainMediatype` → media type clarifications
4. `explainLintingRule` → governance rule explanations

---

## 🔐 Security & Compliance

- PSA (Privacy and Security Assessment) integration throughout all relevant prompts
- OWASP API Security and OWASP Web Application Security awareness
- Governance-first approach to API security
- Balance between security requirements and practical time-to-market considerations

---

## 📊 Key Differentiators for Architects

Unlike developer or designer configurations, this setup:
- Emphasizes **governance and strategic decisions**
- Provides **architectural context** in all explanations
- Focuses on **high-level perspective first**, then details
- Covers the full **PSA requirement lifecycle** (list → explain → connect to GAPI)
- Covers the full **linting rule lifecycle** (list → explain → fix)
- Provides access to **Golden API Packages** as reference implementations
- Supports **options evaluation with pros/cons**
- Prioritizes **long-term maintainability and scalability**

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

---

*Note: This configuration is specifically designed for Deutsche Telekom IT Architects working on API Design and API Governance with G-API Standards & Conventions. Access to the Telecontext MCP Server and the DTAG GitLab (`enterprise-api/` group) is required for full functionality.*
