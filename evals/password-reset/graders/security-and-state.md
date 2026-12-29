---
type: llm
weight: 1
---

Pass only if the test cases include AT LEAST FOUR of:
- an email with no account gives the same visible response as a real one (no account enumeration)
- a tampered, malformed or random token is rejected
- requesting a second reset link: what happens to the first token (stated as an assumption or question if the spec is silent)
- after reset, sessions on other devices/browsers are signed out, and the current one behaves as specified
- email input variations: different letter case, surrounding spaces, or invalid email format
- the email service failing or being slow
- the rate-limit window rolling over (a request allowed again after an hour)
Fail if fewer than four are present.
