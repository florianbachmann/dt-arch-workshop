# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Workshop repo for DT architects — API governance with Claude. Three labs, one arc:
**detect** (Lab 1: review a spec against DT standards) → **codify** (Lab 2: turn one
MUST into a `.claude/skills/` skill) → **govern** (Lab 3: chain intake → check →
human decision → ADR). See `README.md` and `labs/LAB{1,2,3}.md` for the lab flow.

## Directory map

- `specs/` — OpenAPI specs under review (`tinas-addressbook.yaml`, `petstore.yaml`,
  `incoming.yaml`). `incoming.yaml` is intentionally seeded with violations for Lab 3.
- `guidelines/` — DT API Standards & Conventions (the guardrails). Some are single
  `.md` files, some are directories containing the prose plus reference OAS fragments
  (e.g. `guidelines/error-message/error-rfc-basic.oas.yaml`).
- `linting/` — DT Spectral rulesets: `gapi`, `basis`, `mapi`, `owasp`
  (all `*.spectral-v2.11.1.yaml`). The ruleset is the source of truth; the rule's
  `description` may diverge from what its `given`/`then` actually checks.
- `.claude/skills/` — Codified guardrails. `any-type-guardrail/` is the worked example
  (SKILL.md + a Python `check.py`); Lab 2 participants add more alongside it.
- `adr/` — Architecture Decision Records. Use `adr/TEMPLATE.md` for new ADRs.
  Lab 3 writes `adr/<date>-incoming-notification-prefs.md`.
- `copilot/` — DT's existing Copilot customization repo (`roles/`, `prompts/`,
  `skills/`). Kept for comparison and porting into Claude-native skills; not wired
  into this repo's tooling.
- `labs/` — Participant-facing lab sheets. `LAB2_MENU.md` lists the guardrails
  participants can pick from. `labs/our-governance-map.md` is intentionally absent
  — Lab 3 Part B has participants create it.
- `VALIDATION.md` — pre-ship check log (Spectral output + demo dry-run) from
  2026-04-14. Re-run checks 1 and 3 if `specs/tinas-addressbook.yaml` is replaced
  with the real (auth-gated) spec.

## Common commands

Lint a spec against a DT ruleset:

```
npx @stoplight/spectral-cli lint specs/<file>.yaml --ruleset linting/gapi-linter-rules.spectral-v2.11.1.yaml
```

Run the any-type guardrail check (exits 1 on violations):

```
python3 .claude/skills/any-type-guardrail/check.py specs/<file>.yaml
```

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
