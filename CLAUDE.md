# Workshop repo for DT architects — API governance with Claude.

## Directory map

- `specs/` — OpenAPI specs under review (tinas-addressbook, petstore, incoming)
- `guidelines/` — DT API Standards & Conventions (the guardrails)
- `linting/` — DT Spectral rulesets (gapi, basis, mapi, owasp)
- `.claude/skills/` — Codified guardrails (worked example: `any-type-guardrail/`)
- `adr/` — Architecture Decision Records + `TEMPLATE.md`
- `copilot/` — DT's existing Copilot customization repo (for comparison/porting)
- `labs/` — Lab instruction sheets

## House rules

- When asked to check a spec against a **guideline**, read the guideline file in
  `guidelines/` first; cite the exact MUST/SHOULD clause you're checking against.
- When asked to check a spec against a **linting rule**, read the rule's source
  in `linting/*.yaml`, not just its description — the description is a summary
  and may diverge from what the rule actually enforces.
- Generated ADRs go in `adr/` and follow `adr/TEMPLATE.md`.
- When a finding or decision admits alternatives, present **1–3 options** with
  brief pros/cons and recommend one — don't hand back a flat verdict. (DT house
  convention; see `copilot/roles/*/copilot-instructions.md`.)
