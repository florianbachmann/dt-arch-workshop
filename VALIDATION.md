# Validation — pre-ship checks

Run on 2026-04-14. Spectral CLI v6.15.1.

---

## 1. Spectral lint — `specs/tinas-addressbook.yaml` (gapi ruleset)

> ⚠️ **This is the placeholder stub**, not the real DT spec (auth-gated — see file header). Re-run after Saima supplies the real file.

```
npx @stoplight/spectral-cli lint specs/tinas-addressbook.yaml --ruleset linting/gapi-linter-rules.spectral-v2.11.1.yaml
```

**Result:** ✖ 24 problems (5 errors, 13 warnings, 4 infos, 2 hints)

First 5:
```
10:1  information  externalDocs                     externalDocs COULD be use for some external documentation...
10:1  information  externalDocs                     ...The document must be truthy
10:1  hint         openapi-tags                     OpenAPI object must have non-empty "tags" array.
10:1  warning      security-global                  Global security MUST be defined.
11:6  error        info-contact                     Info object must have "contact" object.
```

## 2. Spectral lint — `specs/petstore.yaml` (gapi ruleset)

```
npx @stoplight/spectral-cli lint specs/petstore.yaml --ruleset linting/gapi-linter-rules.spectral-v2.11.1.yaml
```

**Result:** ✖ 306 problems (24 errors, 279 warnings, 3 infos, 0 hints)

First 5:
```
1:1   warning      security-global                  Global security MUST be defined.
2:6   error        info-x-api-category              Please enter category of API in "info.x-api-category"...
2:6   warning      info-x-mira-capability           The field `x-mira-capability` should be present...
2:6   information  info-x-segment                   Info `x-segment` COULD be defined...
2:6   information  info-x-segment                   ...property must exist
```

## 3. Any-type guardrail check

```
python3 .claude/skills/any-type-guardrail/check.py specs/petstore.yaml
```
```
clean — no Any-type usage found
```
*(Petstore's only `type: object` without `properties` is `/store/inventory` GET 200 — but it has typed `additionalProperties: {type: integer}`, i.e. a valid map, so correctly not flagged.)*

```
python3 .claude/skills/any-type-guardrail/check.py specs/incoming.yaml
```
```
/components/schemas/NotificationPreference
    `additionalProperties: true` / `{}`
/components/schemas/Metadata
    empty schema `{}`

2 violation(s)
```
**exit code 1** — at least one spec produces hits ✅ (seeded in `incoming.yaml` per BUILD_SPEC §2).

## 4. Demo dry-run — `adr/DDS_ADR.md`

### Prompt A: "Review adr/DDS_ADR.md for internal consistency"

Claude's response (verbatim):

> - **Option number mismatch (line 34):** "Chosen option 1: Datendrehscheibe" — but option 1 is CloudWalker, option 2 is Datendrehscheibe. Should read "option 2".
> - **Spelling inconsistency (line 15):** "Datendrehschreibe" — elsewhere consistently spelled "Datendrehscheibe" (lines 7, 30, 34, 62).
> - **Decision driver tension:** "Based on standard protocol" is listed as a driver, yet the chosen option "relies only on SFTP" with "No HTTP API" — worth clarifying whether SFTP satisfies "standard protocol" in DT's API-first context.
> - **Grammar nits:** line 15 "these are two" → "there are two"; line 34 "already have" → "already has"; line 74 "No HTTP API exist" → "exists".
> - **Date format inconsistency:** Due date `01.08.2024` vs Review History `2024. 05. 04.` — two different formats.

✅ **Catches the option-number typo unprompted.** Demo script needs no adjustment.

### Prompt B: "Does the DDS decision align with DT API guidelines in guidelines/?"

Claude's response (verbatim):

> **No — there's clear tension.** DT's guidelines are HTTP/REST-centric: media-types mandates `application/json` + `Content-Type`/`Accept` headers for all resource representations; status-codes mandates documented HTTP responses; any-type governs JSON schemas. DDS is **SFTP-only with "No HTTP API exist"** (ADR Cons line 74), so none of these guardrails can apply — there's no OpenAPI spec, no media types, no status codes, no schema validation.
>
> The ADR also lists CloudWalker's "HTTP only" as a *Con* and drops TARDIS declarative-approach support — both run counter to an API-first posture. The decision optimises for operational scale (1230 users, 162GB/day) over API governance alignment, and the ADR doesn't acknowledge or waiver this deviation.

✅ **Surfaces the API-first deviation unprompted.** Demo script needs no adjustment.

## 5. Path sanity — every path in `labs/*.md` exists

```
OK   .claude/skills/any-type-guardrail/
OK   .claude/skills/any-type-guardrail/check.py
OK   adr/TEMPLATE.md
OK   copilot/prompts/fixAPISpec.prompt.md
OK   guidelines/date-headers/
OK   guidelines/error-message/
OK   guidelines/http-status-codes/
OK   guidelines/media-types/
OK   guidelines/pagination/
OK   guidelines/rate-limits.md
OK   labs/LAB2_MENU.md
OK   linting/gapi-linter-rules.spectral-v2.11.1.yaml
OK   linting/owasp-linter-rules.spectral-v2.11.1.yaml
OK   specs/incoming.yaml
OK   specs/petstore.yaml
OK   specs/tinas-addressbook.yaml
```

`labs/our-governance-map.md` is intentionally absent — Lab 3 Part B has participants create it.

---

## Blocked / follow-up

- **`specs/tinas-addressbook.yaml`** — real spec is auth-gated behind the developer.telekom.de SPA; placeholder shipped. **Get the real file from Saima and drop it in before the workshop**, then re-run checks 1 and 3.
