# Workshop repo for DT architects — API governance with Claude.

## Directory map

- `specs/` — OpenAPI specs under review. `tinas-addressbook.yaml` is the
  v4.0.0 dirty version Lab 1 reviews; `tinas-addressbook-v4.1.0.yaml` is the
  post-fix clean reference for Lab 2/3 negative cases; `incoming.yaml` is
  seeded with violations for Lab 3; `petstore.yaml` is the stretch target.
- `guidelines/` — DT API Standards & Conventions (the guardrails)
- `linting/` — DT Spectral rulesets (gapi, basis, mapi, owasp)
- `.claude/skills/` — Codified guardrails. `any-type-guardrail/` is the 11/11
  worked example for Lab 2. `skill-review/` scores participant skills against
  `labs/SKILL_RUBRIC.md` (mechanical + judgement).
- `adr/` — Architecture Decision Records + `TEMPLATE.md`
- `copilot/` — DT's existing Copilot customization repo (for comparison/porting)
- `labs/` — Lab instruction sheets + `SKILL_RUBRIC.md` (Lab 2 scoring rubric)

## Common commands

```
npx @stoplight/spectral-cli lint specs/<file>.yaml --ruleset linting/gapi-linter-rules.spectral-v2.12.0.yaml
bash scripts/lint-summary.sh specs/<file>.yaml gapi     # short, clickable report
python3 -m venv .venv && .venv/bin/pip install -r .claude/skills/any-type-guardrail/requirements.txt
.venv/bin/python .claude/skills/any-type-guardrail/check.py specs/<file>.yaml
python3 .claude/skills/skill-review/check.py .claude/skills/<name>/SKILL.md
```

## Local checks (optional)

Enable the pre-commit hook once per clone:

```
git config core.hooksPath hooks
```

Rejects any commit where a staged `.claude/skills/*/SKILL.md` scores below 11/11 on the mechanical rubric. CI (`.github/workflows/validate.yml`) enforces the same gate plus spec-level checks — you can skip the local hook but CI will still block the PR.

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
