# Lab 2 — Codify a Guardrail (90 min)

**Goal:** Ship one DT standard as a `.claude/skills/<name>/` and prove it catches a violation in `specs/`.

---

## Reference

Look at `.claude/skills/any-type-guardrail/` — yours should look like this by lunch.
It has a `SKILL.md` (rule, what to check, how to check, fix, reference) and a small
`check.py` helper. Run it to see it fire:

```
python .claude/skills/any-type-guardrail/check.py specs/incoming.yaml
```

## Pick your guardrail

Choose one row from `labs/LAB2_MENU.md`. Tables can't all pick the same one.

## Build it

1. **Read the guideline.** Open the file under `guidelines/` for your guardrail. Find the MUST statements.
2. **Write `SKILL.md`.** Create `.claude/skills/<your-name>/SKILL.md` with five sections:
   Rule / What to check / How to check / What a fix looks like / Reference.
3. **(Optional) Write a checker.** Either a small `check.py`, or wrap the matching
   Spectral rule from `linting/` (call `npx @stoplight/spectral-cli` with a one-rule ruleset).
4. **Test it.** Run your skill against `specs/incoming.yaml` and `specs/petstore.yaml`.
   It must catch at least one real violation (positive case) and stay silent on a
   known-clean spec like `specs/tinas-addressbook-v4.1.0.yaml` (negative case).
   If the positive case doesn't fire, your rule is too narrow or the spec is clean —
   seed a violation into `specs/incoming.yaml` and re-run.
5. **Score yourself.** Run the rubric:

   ```
   python3 .claude/skills/skill-review/check.py .claude/skills/<your-name>/SKILL.md
   ```

   Then in Claude Code: *"Review `.claude/skills/<your-name>/SKILL.md` against `labs/SKILL_RUBRIC.md`."* — triggers the `skill-review` skill and gets you a full scored report. Under 9/11 = iterate.

---

> **Pick ONE MUST statement from the guideline. Encode that. Ignore everything else.**

---

**12:25** — Commit your skill to `.claude/skills/`. Paste your rubric score into the commit message. Write your skill name on the board.
