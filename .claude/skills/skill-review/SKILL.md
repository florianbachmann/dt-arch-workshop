---
name: skill-review
description: Scores a Lab 2 guardrail skill against labs/SKILL_RUBRIC.md and reports what to add, what to cut, and where the skill falls short. Use when the user asks to review, score, audit, or critique a SKILL.md file, or when the user wants feedback on a guardrail skill they built for Lab 2.
---

# Skill Review

Scores a guardrail skill against the Lab 2 rubric and returns a concrete, prioritized fix list.

## Rule

A Lab 2 guardrail skill scores ≥ 9/11 on `labs/SKILL_RUBRIC.md` before it can be committed. Under 9/11, iterate.

## What to check

Eleven rubric rows, grouped:

- **Discovery (2 rows):** `name` format, `description` third-person + *what* + *when*.
- **Structure (5 rows):** Rule / What to check / How to check / What a fix looks like / Reference — each as an `## H2` section.
- **Conciseness & freedom (3 rows):** body < 500 lines, no Claude-already-knows explanations, degrees-of-freedom match rule fragility.
- **Testing (2 rows):** named positive case (real violation in `specs/incoming.yaml` or seeded); named negative case (clean spec stays silent).

7 of those are deterministic; 4 are judgement.

## How to check

1. **Run the mechanical checker:**

   ```
   python3 .claude/skills/skill-review/check.py .claude/skills/<target-skill>/SKILL.md
   ```

   It returns 7 deterministic rows. Use its output verbatim — don't re-litigate.

2. **Load the rubric + worked example:**
   - `labs/SKILL_RUBRIC.md` — source of truth
   - `.claude/skills/any-type-guardrail/SKILL.md` — the 11/11 reference

3. **Score the 4 judgement rows** 0 or 1: description includes *what* + *when*, "What to check" is concrete, degrees-of-freedom fit the rule's fragility, testing names positive + negative cases. No half-points.

4. **Write the report** in this exact shape:

   ```
   ## Skill review: <target-name> — <score>/11

   | ✅ | Axis | Finding |
   |---|---|---|
   | ☐ | ... | ... |
   ...

   ### Top fixes (ranked)

   1. <shortest-path change to bump score>
   2. ...

   ### Already good

   - <cite a specific line>
   ```

5. **If score < 9/11, refuse to approve.** Say: "Iterate before committing. Smallest lift: <top fix>."

6. **Never edit the target `SKILL.md`.** This skill reviews; it does not refactor. The author makes the changes.

## What a fix looks like

Typical findings + the one-line remediation:

- **First-person description** ("I check...", "You can use...") → rewrite third person: "Checks X. Use when Y."
- **Camel-case or underscored name** (`RateLimitHeaders`) → rename dir to `rate-limit-headers`.
- **Vague "What to check"** ("Check for rate limits") → enumerate exact shapes: "Flag any operation where a 429 response is declared but `responses.429.headers` is missing `RateLimit-Limit` or `Retry-After`."
- **No negative test** → add one line under Testing: "`specs/petstore.yaml` → stays silent (no 429 responses declared)."
- **`check.py` with non-stdlib imports and no `requirements.txt`** → add `requirements.txt`, wrap imports in try/except with an actionable install message.
- **Two MUSTs encoded in one skill** → split into two skills; rubric rewards one MUST per skill.

## Reference

- `labs/SKILL_RUBRIC.md` — the rubric (source of truth).
- `.claude/skills/any-type-guardrail/SKILL.md` — the 11/11 worked example. See also `guidelines/any-type.md` for the rule it encodes.
- `labs/LAB2.md` — the lab brief this rubric serves.
