# GitHub Copilot Instructions Templates

A collection of GitHub Copilot instructions, agents, prompts, and skills for Deutsche Telekom IT roles.  
Pick the role that matches your work, copy the `.github/` folder to your project, and customize as needed.

## 🔗 Setup

- [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/copilot/overview)
- [GitHub Copilot Customization](https://code.visualstudio.com/docs/copilot/customization/overview)
- [Set up GitHub Copilot at Deutsche Telekom](https://docs.devops.telekom.de/docs/AI/copilot)
- [Set up Telecontext for GitHub Copilot](https://docs.devops.telekom.de/docs/AI/telecontext)

---

## 📁 Repository Structure

```
github-copilot-instructions-templates/
├── prompts/                          # Shared prompts for all roles → prompts/README.md
├── skills/                           # Shared skill files for agents → skills/README.md
├── templates/
│   └── copilot-instructions.md       # Base template for new roles
└── roles/
    ├── api-architect/                # IT Architect – API Design & Governance
    ├── api-designer/                 # API Designer – API Design & Reviews
    ├── api-developer/                # IT Developer – API Implementation
    ├── api-linting-helper/           # DevOps – Spectral Linting (agent-based)
    ├── api-linting-helper-skills/    # DevOps – Spectral Linting (skill-enhanced)
    ├── architecure-as-code/          # Architect – API Documentation & Analysis
    └── psa-helper/                   # IT Security – PSA Compliance
```

---

## 🧩 Component Types

| Type | File Pattern | Location | Purpose |
|---|---|---|---|
| Copilot Instructions | `copilot-instructions.md` | `.github/` | Main behavior configuration per role |
| Agent | `*.agent.md` | `.github/agents/` | Specialized AI assistant with workflows |
| Prompt | `*.prompt.md` | `.github/prompts/` or `prompts/` | Reusable task templates |
| Instruction | `*.instructions.md` | `.github/instructions/` | File-type-specific coding standards |
| Skill | `SKILL.md` | `.github/skills/*/` | Reusable sub-task instructions for agents |

---

## 👤 Roles Overview

| Role | Instructions | Agent | Skills | Prompts | Focus |
|---|---|---|---|---|---|
| **api-architect** | ✅ | – | – | 13 shared | API Design & Governance, PSA, strategic decisions |
| **api-designer** | ✅ | ✅ API-Architect | – | 13 shared | API Design & Reviews, YAML/JSON standards |
| **api-developer** | ✅ | – | – | 13 shared | API Implementation, linting fixes, TARDIS |
| **api-linting-helper** | – | ✅ API-Linter-Helper | – | 13 shared | Spectral install, lint, validate |
| **api-linting-helper-skills** | – | ✅ API-Linter-Helper | ✅ 5 skills | 13 shared | Skill-enhanced Spectral linting |
| **architecure-as-code** | – | – | – | 4 local | API documentation analysis, Golden API Packages |
| **psa-helper** | ✅ | – | – | 13 shared | PSA compliance, OWASP, IT Security Governance |

> Each role has a detailed `README.md` in its directory.  
> The 13 shared prompts are documented in [`prompts/README.md`](prompts/README.md).  
> The 5 shared skills are documented in [`skills/README.md`](skills/README.md).

---

## 🚀 How to Use

1. **Choose a role** from `roles/` that matches your work
2. **Copy** the `.github/` folder to your project root
3. **Customize** `copilot-instructions.md` for your project context
4. **Add prompts** from `prompts/` to your project's `.github/prompts/` as needed
5. GitHub Copilot will automatically pick up the instructions

---

## 🤝 Contact

GAPI-Team via DevOps or email: api@telekom.de
