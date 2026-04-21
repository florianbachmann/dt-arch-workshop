# Skill Rubric — Lab 2 self-check

Score your skill 0/1 on each row. Copy the table into your commit message.
Anything < 9/11 and you should iterate before committing.

Source: Anthropic Skill authoring best practices, filtered to what applies to
guardrail skills (linting a spec against one MUST). See `.claude/skills/any-type-guardrail/`
for the worked example that scores 11/11.

## Discovery (the metadata that makes Claude find your skill)

| ✅ | Rule | Notes |
|---|---|---|
| ☐ | `name` is lowercase-hyphens, ≤64 chars, no reserved words (`claude`, `anthropic`) | e.g. `rate-limit-headers`, not `RateLimitHeaders` |
| ☐ | `description` is **third person** and includes both *what* and *when* | "Checks 429 responses for RateLimit headers. Use when reviewing a spec against DT API standards or when the user mentions rate limits or 429 responses." |

## Structure (the 5 sections Lab 2 requires)

| ✅ | Rule | Notes |
|---|---|---|
| ☐ | **Rule** — one sentence, quotes the DT MUST verbatim | Cite the guideline file |
| ☐ | **What to check** — enumerates the specific shapes to flag | Be concrete: what YAML/JSON patterns count as a hit? |
| ☐ | **How to check** — references a script *or* a Spectral rule *or* a manual walkthrough | One of these, not all three |
| ☐ | **What a fix looks like** — shows a valid replacement | A short YAML snippet the participant can paste |
| ☐ | **Reference** — links the guideline file under `guidelines/` | Just a path — Claude follows it |

## Conciseness & freedom

| ✅ | Rule | Notes |
|---|---|---|
| ☐ | SKILL.md body under 500 lines (most guardrail skills: under 60) | If you're near the limit, split reference material into a sibling file |
| ☐ | No explanation of things Claude already knows (YAML, OpenAPI, HTTP) | "Don't tell Claude what a 429 is." |
| ☐ | Degrees of freedom match rule fragility | Fragile rule (exact header names) → low freedom, specific script. Judgment rule (pattern vs intent) → high freedom, prose. |

## Testing

| ✅ | Rule | Notes |
|---|---|---|
| ☐ | Fires on `specs/incoming.yaml` at least once (real violation) | If it doesn't, either the spec is clean of your rule or your rule is too narrow — seed a violation and re-run |
| ☐ | Does **not** fire on a clean reference (e.g. `specs/tinas-addressbook-v4.1.0.yaml`) | False positives kill trust; try the fixed reference and confirm silence |

---

## How to use

1. Build your skill per `LAB2.md`.
2. Run the skill-review skill on your own SKILL.md: ask Claude *"Review `.claude/skills/<my-skill>/SKILL.md` against `labs/SKILL_RUBRIC.md`."*
3. Paste the score table into your commit message. Under 9/11 = iterate.

## Anti-patterns (automatic 0)

- First-person voice ("I will check...", "You can use this to...") — the description gets injected into the system prompt; POV mismatch breaks discovery.
- Vague names: `helper`, `checker`, `api-tool`. Use the rule, not the action: `rate-limit-headers`, not `lint-rate-limits`.
- "Check everything in the guideline" — the whole point of Lab 2 is **one MUST**. If your `What to check` has more than three bullets, split the skill.
- Duplicating Spectral. If a gapi ruleset rule already catches it mechanically, your skill should wrap/complement that rule (e.g. explain the fix), not reimplement it.
