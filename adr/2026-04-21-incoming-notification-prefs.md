# Customer Notification Preferences API — ARB Review

| | |
|---|---|
| **Status** | FINAL |
| **Stakeholders** | Notification Preferences team; ARB |
| **Outcome** | Require-fix — resubmit before approval |
| **Due date** | 2026-05-05 |
| **Owner** | flori (reviewer, Lab 3 dry-run) |
| **Type** | ADR |
| **Comment** | Pre-publication review of `specs/incoming.yaml` v1.0.0 |

## Context and Problem Statement

A new API spec — `specs/incoming.yaml`, *Customer Notification Preferences API* v1.0.0 — arrived at the ARB for pre-publish review. The review chained three tools:

1. **Intake:** `bash scripts/lint-summary.sh specs/incoming.yaml gapi` → headline: **45 findings (6 error, 34 warning, 4 info, 1 hint)**.
2. **Check (skill):** `.venv/bin/python .claude/skills/any-type-guardrail/check.py specs/incoming.yaml` → **2 violations** at `/components/schemas/NotificationPreference` and `/components/schemas/Metadata`.
3. **Qualitative review** against `guidelines/` for semantic drift Spectral can't catch.

This ADR records the findings, the decision, and the rationale.

## Decision Drivers

- **PSA 3.02-12/9.0.** Requests and responses MUST be validated against a detailed specification — rules out `Any` shapes.
- **DT G-API Standards.** Every operation MUST declare `400` and `500`; `info.x-api-category` MUST be set; global `security` MUST be defined.
- **RFC9457 / `guidelines/error-message/`.** Error responses MUST use `application/problem+json` with the DT Error schema.
- **`guidelines/pagination/`.** List endpoints MUST use offset-based paging with `X-Total-Count`.

## Considered Options

1. **Accept as-is.**
2. **Accept-with-waiver for non-blocking warnings.**
3. **Require-fix and resubmit.** ← chosen

## Decision Outcome

Chosen option 3: **Require-fix**, because the spec has multiple PSA- and G-API-blocking issues that cannot be waivered, and remediation is mechanical (<1 day of work).

### Blockers (MUST-fix)

| # | Finding | Source | Location |
|---|---|---|---|
| 1 | `additionalProperties: true` — untyped extension | any-type-guardrail + gapi `no-empty-or-incomplete-schemas` | `/components/schemas/NotificationPreference` |
| 2 | `Metadata: {}` — empty schema | any-type-guardrail + gapi `no-empty-or-incomplete-schemas` | `/components/schemas/Metadata` |
| 3 | Missing `500` response on all three operations | gapi `response-servererror` | `/preferences` GET/POST, `/preferences/{id}` GET |
| 4 | Missing `400` response on `getPreference` | gapi `response-clienterror` | `/preferences/{id}` GET |
| 5 | `info.x-api-category` absent | gapi `info-x-api-category` | `info` |
| 6 | Global `security` not defined (anonymous access) | gapi `security-global` | root |
| 7 | `400` on `createPreference` uses `type: string` not RFC9457 Error | gapi `response-errorobject-mediatype-4xx-5xx-oas3` | `/preferences` POST `400` |

### Warnings (SHOULD-fix; eligible for written waiver)

| # | Finding | Source | Location |
|---|---|---|---|
| 8 | `X-Business-Context` header not declared on any operation | gapi `request-/response-headers-X-Business-Context-OAS3` | all paths |
| 9 | Operation `description` missing or < 64 chars | gapi `operation-description`, `-format` | 3 operations |
| 10 | `listPreferences` returns array without pagination; MUST use offset-based paging | gapi `pagination-headers-and-parameters-not-correct` + `guidelines/pagination/` | `/preferences` GET |
| 11 | Missing `X-Total-Count`, `X-Result-Count` headers | gapi `pagination-header-for-*` | `/preferences` GET |
| 12 | `200` returns array directly, not a resource object | gapi `response-object` | `/preferences` GET |
| 13 | `info.x-standard-reference`, `x-mira-capability` missing | gapi `info-x-standard-reference`, `info-x-mira-capability` | `info` |
| 14 | `415` response missing on `createPreference` | gapi `response-status-415` | `/preferences` POST |

### Nits (info)

- `externalDocs` absent; tag has no description; `info-x-segment` advisory.

## Consequences

- Team resubmits a corrected spec before the ARB re-reviews.
- The any-type pair (#1, #2) is a PSA gate — cannot ship even with a waiver.
- Replacing the bare-array response with an offset-paged resource object is a breaking change — doing it pre-v1.0.0 avoids paying the breaking-change tax later.
- The rework checklist **is** the intake output above; the reviewer does not need to recompile one.

## Pros and Cons of the Options

### Option 1: Accept as-is

**Pros:** Fastest path to publish.
**Cons:** Fails PSA 3.02-12/9.0; 6 Spectral errors; sets a precedent the ARB would regret.

### Option 2: Accept-with-waiver on warnings

**Pros:** Unblocks the team on structural items.
**Cons:** Doesn't change the PSA blockers, so ship date isn't actually moved forward. Waivered items rarely get fixed.

### Option 3: Require-fix (chosen)

**Pros:** Clean baseline for v1.0.0; all findings are mechanical with no remediation ambiguity; the lint-summary output **is** the checklist.
**Cons:** ~1 day delay.

## Review History

- 2026-04-21 — Lab 3 dry-run. Tools: `scripts/lint-summary.sh` (Spectral gapi v2.12.0) + `.claude/skills/any-type-guardrail/` + Claude Opus 4.7. Reviewer: flori.
