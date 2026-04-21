---
name: any-type-guardrail
description: Checks an OpenAPI spec for "Any" type usage (`{}`, `type: object` with no properties, `additionalProperties: true`) — a DT API Standard MUST-NOT and a PSA violation. Use when reviewing a spec against DT API standards, or when the user mentions any-type, empty schemas, untyped objects, `additionalProperties`, or PSA compliance.
---

# Any-Type Guardrail

## Rule

> The "Any" type and similar constructs with `{}` **MUST NOT** be used in any API.
> *— `guidelines/any-type.md`, Statement*

Rationale: untyped schemas can't be validated, so inputs/outputs can't be constrained. PSA 3.02-12/9.0 — requests and responses must be validated against a detailed specification.

## What to check

Flag any of the following in the spec:

- Schema defined as `{}` (empty object)
- `type: object` with no `properties` and no `additionalProperties: false` (or typed `additionalProperties`)
- `additionalProperties: true` or `additionalProperties: {}`
- Any parameter, header, or response body with `content: {}` / `schema: {}`
- `paths: {}` or a path value `{}` with no operations

Out of scope (let other skills handle these): `components.securitySchemes: {}`, empty `security: []`.

## How to check

Two mechanical checks, in this order:

1. **Spectral rule `no-empty-or-incomplete-schemas`** (gapi v2.12.0+) catches `{}` and `type: object` without properties:

   ```
   npx @stoplight/spectral-cli lint specs/<file>.yaml --ruleset linting/gapi-linter-rules.spectral-v2.12.0.yaml | grep no-empty-or-incomplete-schemas
   ```

2. **`check.py` catches what Spectral misses** — primarily `additionalProperties: true` and `additionalProperties: {}`, which the Spectral rule does not flag:

   ```
   python3 -m venv .venv
   .venv/bin/pip install -r .claude/skills/any-type-guardrail/requirements.txt
   .venv/bin/python .claude/skills/any-type-guardrail/check.py specs/<file>.yaml
   ```

   Exits 1 on violations, 0 on clean.

3. Read each hit in its surrounding context. Two common false-positive shapes:
   - `$ref` placeholders that look empty but resolve elsewhere
   - Map-like schemas: `type: object` + *typed* `additionalProperties: {type: integer}` — a valid map, not an any-type

4. Report each real hit as: JSON pointer path, why it violates, one-line fix.

> **Why both?** `no-empty-or-incomplete-schemas` was added in gapi v2.12.0 and now covers the first two bullets of "What to check." `check.py` remains the only check for `additionalProperties: true/{}`. If a future gapi release absorbs that too, `check.py` can be retired.

## What a fix looks like

Replace the untyped schema with an explicit one. If the shape really is dynamic, use a discriminated `oneOf`:

```yaml
# Before
Metadata:
  type: object          # any-type violation

# After
Metadata:
  oneOf:
    - $ref: "#/components/schemas/CustomerMetadata"
    - $ref: "#/components/schemas/OrderMetadata"
  discriminator:
    propertyName: kind
```

## Testing

Positive (must fire):
- `specs/incoming.yaml` → 2 hits (`NotificationPreference` with `additionalProperties: true`, `Metadata` empty schema)

Negative (must stay silent):
- `specs/petstore.yaml` → clean (has `additionalProperties: {type: integer}` on `/store/inventory` — valid map, correctly not flagged)
- `specs/tinas-addressbook-v4.1.0.yaml` → clean

## Reference

- `guidelines/any-type.md` — full DT standard with the categories of forbidden constructs and examples.
- PSA 3.02-12/9.0 — web service validation requirement.
