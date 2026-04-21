# Lab 3 — Governance Loop (90 min)

**Goal:** Chain your skill into intake → check → human decision → ADR. Then decide where this lives in DT's actual review process.

---

## Part A — Build the loop (~30 min)

A new spec has arrived at the ARB: `specs/incoming.yaml`. First, get the headline in the terminal:

```
bash scripts/lint-summary.sh specs/incoming.yaml gapi
```

Then in Claude Code:

```
A new API spec has arrived for review: specs/incoming.yaml.

1. Run the any-type-guardrail skill (and my Lab 2 skill: .claude/skills/<your-name>/) against it.
2. Cross-reference with the Spectral summary I pasted below.
3. Summarise the findings as a reviewer would read them — severity, what's blocking, what's a nit.
4. I (the human) will tell you the decision: accept-with-waiver OR require-fix.
5. Draft an ADR in adr/ using adr/TEMPLATE.md that records the decision, the findings,
   and the rationale. Name it adr/<date>-incoming-notification-prefs.md.

Spectral summary:
<paste the output from scripts/lint-summary.sh here>
```

Make the decision yourself (you're the reviewer). Iterate on the ADR until it's something you'd actually file.

## Part B — Map it to reality (~40 min)

Table discussion. Create `labs/our-governance-map.md` and answer in half a page:

- **Where does this run?** Pre-ARB filter / self-service for teams / PR gate on the spec repo / somewhere else?
- **Who reviews** the output, and when?
- **What gets recorded** — ADR, ticket, waiver register, nothing?
- **One reason this would fail** in practice at DT today.

---

> **Be specific** — name a real service and say when this would have run last month.
