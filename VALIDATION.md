# Validation — pre-ship checks

Run on 2026-04-21. Spectral CLI v6.15.1.

---

## 1. Spectral lint — `specs/tinas-addressbook.yaml` (gapi ruleset)

> Still the placeholder/dirty v4.0.0 — see file header. Re-run after Saima supplies the real file.

```
npx @stoplight/spectral-cli lint specs/tinas-addressbook.yaml --ruleset linting/gapi-linter-rules.spectral-v2.12.0.yaml
```

**Result:** ✖ 2 problems (0 errors, 2 warnings) — both `oas3-unused-component` for `403Forbidden`, `415WrongMediatype`.

*The pedagogy of Lab 1 depends on Claude finding ~11 drift items against `guidelines/` that Spectral misses. See the session log for the full list.*

## 2. Spectral lint — `specs/tinas-addressbook-v4.1.0.yaml` (gapi ruleset, clean reference)

```
npx @stoplight/spectral-cli lint specs/tinas-addressbook-v4.1.0.yaml --ruleset linting/gapi-linter-rules.spectral-v2.12.0.yaml
```

**Result:** `No results with a severity of 'error' found!` — fully clean. Used as the negative-case reference for Lab 2 skills.

## 3. Spectral lint — `specs/petstore.yaml` (gapi ruleset)

```
npx @stoplight/spectral-cli lint specs/petstore.yaml --ruleset linting/gapi-linter-rules.spectral-v2.12.0.yaml
```

**Result:** ✖ 306 problems (24 errors, 279 warnings, 3 infos). Stretch target for Lab 1 Step 3; exposes what a Spectral-heavy result looks like.

## 4. Any-type guardrail (Lab 2 worked example)

Requires a venv with pyyaml:

```
python3 -m venv .venv
.venv/bin/pip install -r .claude/skills/any-type-guardrail/requirements.txt
```

```
.venv/bin/python .claude/skills/any-type-guardrail/check.py specs/incoming.yaml
```
```
/components/schemas/NotificationPreference
    `additionalProperties: true` / `{}`
/components/schemas/Metadata
    empty schema `{}`

2 violation(s)
```
**exit code 1** — positive case fires ✅

```
.venv/bin/python .claude/skills/any-type-guardrail/check.py specs/petstore.yaml
```
```
clean — no Any-type usage found
```
**exit code 0** — negative case stays silent ✅

```
.venv/bin/python .claude/skills/any-type-guardrail/check.py specs/tinas-addressbook-v4.1.0.yaml
```
```
clean — no Any-type usage found
```
**exit code 0** — second negative case stays silent ✅

## 5. Skill-review checker (Lab 2 rubric)

```
python3 .claude/skills/skill-review/check.py .claude/skills/any-type-guardrail/SKILL.md
```

**Result:** `11/11 mechanical checks passed` — worked example is gold-standard ✅

```
python3 .claude/skills/skill-review/check.py .claude/skills/skill-review/SKILL.md
```

**Result:** `11/11 mechanical checks passed` — reviewer dogfoods its own rubric ✅

## 6. Demo dry-run — `adr/DDS_ADR.md`

### Prompt A: "Review adr/DDS_ADR.md for internal consistency"

Previously verified (2026-04-14): catches option-number mismatch, "Datendrehschreibe" typo, driver/decision tension, grammar nits, date format inconsistency — all unprompted. No re-run needed; ADR file unchanged.

### Prompt B: "Does the DDS decision align with DT API guidelines in guidelines/?"

Previously verified (2026-04-14): surfaces the API-first deviation (SFTP-only, no HTTP API, no media types, no schema validation) unprompted. No re-run needed; ADR + guidelines unchanged.

## 7. Lab 3 end-to-end dry-run — `specs/incoming.yaml` → ADR

Run on 2026-04-21 against v2.12.0 rulesets and the upgraded any-type-guardrail.

Steps exercised:
1. **Intake:** `bash scripts/lint-summary.sh specs/incoming.yaml gapi` → 45 findings (6 err / 34 warn / 4 info / 1 hint), top rules and clickable locations.
2. **Check:** `any-type-guardrail/check.py specs/incoming.yaml` → 2 violations.
3. **Decision:** `require-fix` (PSA blockers cannot be waivered).
4. **ADR:** Drafted at `adr/2026-04-21-incoming-notification-prefs.md` using `adr/TEMPLATE.md`.

The ADR categorizes findings as blockers / warnings / nits and cites the exact rule + location for each. It is the reference Lab 3 output; participants can crib from it or diverge (e.g. choose accept-with-waiver) to practice variation.

## 8. Path sanity — every path in `labs/*.md` exists

```
OK   .claude/skills/any-type-guardrail/
OK   .claude/skills/any-type-guardrail/check.py
OK   .claude/skills/any-type-guardrail/requirements.txt
OK   .claude/skills/skill-review/
OK   .claude/skills/skill-review/SKILL.md
OK   .claude/skills/skill-review/check.py
OK   .github/workflows/validate.yml
OK   adr/2026-04-21-incoming-notification-prefs.md       (Lab 3 dry-run output)
OK   adr/DDS_ADR.md
OK   adr/TEMPLATE.md
OK   copilot/prompts/fixAPISpec.prompt.md
OK   guidelines/any-type.md
OK   guidelines/date-headers/
OK   guidelines/error-message/
OK   guidelines/http-status-codes/
OK   guidelines/media-types/
OK   guidelines/pagination/
OK   guidelines/rate-limits.md
OK   hooks/pre-commit
OK   labs/LAB1.md
OK   labs/LAB2.md
OK   labs/LAB2_MENU.md
OK   labs/LAB3.md
OK   labs/SKILL_RUBRIC.md
OK   linting/gapi-linter-rules.spectral-v2.12.0.yaml
OK   linting/owasp-linter-rules.spectral-v2.12.0.yaml
OK   scripts/lint-summary.sh
OK   scripts/lint-summary.py
OK   specs/incoming.yaml
OK   specs/petstore.yaml
OK   specs/tinas-addressbook.yaml                        (dirty v4.0.0, Lab 1)
OK   specs/tinas-addressbook-v4.0.0.yaml                 (duplicate of above)
OK   specs/tinas-addressbook-v4.1.0.yaml                 (clean reference)
```

`labs/our-governance-map.md` is intentionally absent — Lab 3 Part B has participants create it.

---

## Blocked / follow-up

- **`specs/tinas-addressbook.yaml`** — real DT spec is auth-gated; placeholder shipped. **Get the real file from Saima and drop it in before the workshop**, then re-run check 1.
- **`specs/tinas-addressbook-v4.0.0.yaml`** — duplicate of `tinas-addressbook.yaml`; consider deleting after the workshop or merging into a single canonical dirty copy.
