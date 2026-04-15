# DT Architecture Workshop — API Governance with Claude

A hands-on repo for DT architects. Three labs, one arc: **detect → codify → govern**.

- **Lab 1 — Compliance Review.** Point Claude at a real OpenAPI spec and DT's API guardrails; find drift; compare against Spectral.
- **Lab 2 — Codify a Guardrail.** Turn one DT API standard into a `.claude/skills/<name>/` and prove it fires.
- **Lab 3 — Governance Loop.** Chain your skill into intake → check → human decision → auto-generated ADR.

**Start here:** `labs/LAB1.md`

## Prerequisites

- [ ] Claude Code installed and authenticated
- [ ] `npx @stoplight/spectral-cli --version` works
- [ ] This repo cloned and `cd`'d into
