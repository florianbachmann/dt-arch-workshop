# Lab 2 — Guardrail Menu

Pick **one** row. Encode the **one MUST** listed — nothing else.

| Guardrail | Difficulty | Guideline | The one MUST to encode | Hint |
|---|---|---|---|---|
| Media Types | 🟢 easy | `guidelines/media-types/` | Correct media type per HTTP method | Start with `application/json` on request bodies — flag anything else unless the guideline whitelists it. |
| RateLimits | 🟢 easy | `guidelines/rate-limits.md` | 429 responses must include rate-limit headers | Walk every operation; if it can return `429`, check `responses.429.headers` for `RateLimit-*` / `Retry-After`. |
| Error Message | 🟡 medium | `guidelines/error-message/` | Error responses must use RFC9457 or TMF schema | Compare 4xx/5xx response schemas against `error-rfc-basic.oas.yaml` / `error-tmf-basic.oas.yaml` — look for `type`/`title`/`detail` or `code`/`reason`. |
| HTTP Status Codes | 🟡 medium | `guidelines/http-status-codes/` | Response payload must match the status code's semantics | `204` must have **no** body; `201` should have a body or `Location` header. Pick one code and enforce just that. |
| Date Headers | 🟠 tricky | `guidelines/date-headers/` | Date/Expires/Last-Modified use RFC5322 pattern, NOT `format: date-time` | RFC5322 ≠ RFC3339. Check the header schema's `pattern`, not its `format`. See `date-expires-last-modified.oas.yaml` for the right regex. |
| Pagination | 🔴 hard | `guidelines/pagination/` | List endpoints MUST use offset-based paging with X-Total-Count | The doc describes three methods; only **offset-based** is the MUST — ignore cursor/time-based. A "list endpoint" = GET returning an array. |
| **Port a Copilot prompt** | 🟡 medium | `copilot/prompts/fixAPISpec.prompt.md` | Convert this Copilot prompt to a Claude skill — compare the two | The Copilot prompt is imperative ("do X"); a Claude skill is declarative (rule + check + fix). Add a "How to check" step the Copilot version lacks. |
