---
name: any-type-guardrail
description: Check an OpenAPI spec for use of the "Any" type ({} or untyped object) — DT API Standard violation.
---

# Any-Type Guardrail

## Rule (from DT API Standards & Conventions)

The "Any" type and similar constructs with `{}` **MUST NOT** be used in any API.
Untyped schemas can't be validated and are a PSA security violation.

## What to check

In any OpenAPI spec, flag:
- A schema defined as `{}` (empty object)
- `type: object` with no `properties` and no `additionalProperties: false`
- `additionalProperties: true` or `additionalProperties: {}`
- Any parameter or response body with no schema at all

## How to check

1. Run `python .claude/skills/any-type-guardrail/check.py <spec.yaml>` for a mechanical scan.
2. Read the output. For each hit, also read the surrounding spec context — sometimes an empty schema is a `$ref` placeholder that resolves elsewhere.
3. Report: file, JSON-pointer path, why it violates, one-line fix.

## What a fix looks like

Replace the untyped schema with an explicit one. If the shape is genuinely dynamic, use a discriminated `oneOf` and document each variant.

## Reference

`guidelines/any-type.md` — full DT standard with rationale and examples.
