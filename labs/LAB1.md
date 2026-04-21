# Lab 1 — Compliance Review (85 min)

**Goal:** Produce a gap report on a real spec against real DT standards, then see where Claude and Spectral disagree.

---

## Step 1 — Claude reviews the spec against the guidelines

Open Claude Code in this repo and paste:

```
Review specs/tinas-addressbook.yaml against the DT API standards in guidelines/.
For each deviation: name the guideline file + the exact MUST/SHOULD clause it violates,
the JSON-pointer path in the spec, and a one-line fix. Output as a table.
```

Keep the output — you'll compare it in Step 2.

## Step 2 — Spectral lints the same spec

Run in your terminal:

```
npx @stoplight/spectral-cli lint specs/tinas-addressbook.yaml --ruleset linting/gapi-linter-rules.spectral-v2.12.0.yaml
```

Then back in Claude Code:

```
Here is Spectral's output for the same spec:
<paste the spectral output here>

Compare these findings against your Step 1 review. What did Spectral catch that you
missed, what did you catch that Spectral missed, and why? For each Spectral rule that
fired, read its source in linting/gapi-linter-rules.spectral-v2.12.0.yaml — does the
rule's *description* match what its *given/then* actually checks?
```

## Step 3 — Stretch (if time)

- Repeat Steps 1–2 on `specs/petstore.yaml`.
- Swap the ruleset: `--ruleset linting/owasp-linter-rules.spectral-v2.12.0.yaml`.
- Ask Claude: `Generate a mermaid diagram comparing the current tinas-addressbook structure vs a fully guideline-compliant version.`
- **Find the internal DT contradiction.** Read `guidelines/error-message/error-message.md` — it says the Error `type` property SHOULD use `format: uri`. Now search the v2.12.0 gapi ruleset for `format-uri-reference-preferred` — it says use `format: uri-reference`. Guideline prose vs ruleset **disagree**. Ask Claude which wins, per this repo's house rule. (Answer: the ruleset — see `CLAUDE.md`.)

## Note on the Spectral/Claude gap (v2.12.0)

The gapi ruleset grew four rules between v2.11.1 and v2.12.0: `no-empty-or-incomplete-schemas`, `info-x-standard-reference`, `format-uri-reference-preferred`, `no-extensible-enum`. Some drift items Claude used to find alone are now caught by Spectral. The remaining gap — version-vs-URL mismatches, placeholder strings, cross-schema ID-type inconsistencies, broken markup in descriptions — still requires Claude. The workshop's thesis ("Spectral and Claude are complementary, not redundant") is intact; the surface area has shifted.

---

> **At 10:40** — someone from your table shouts one finding that surprised you.
