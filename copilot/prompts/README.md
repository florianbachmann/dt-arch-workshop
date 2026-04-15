# Prompts

Shared GitHub Copilot prompts for all roles. All prompts use **Model: Claude Sonnet 4.6**.

## Prompt Overview

| # | File | Name | Parameter(s) | Tools | Purpose |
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

## Usage

These prompts are referenced by all roles in `roles/`. Role-specific context and use cases are documented in the respective `roles/*/README.md` files.

> Prompts in `roles/architecure-as-code/.github/prompts/` are role-local and not part of this shared collection.

