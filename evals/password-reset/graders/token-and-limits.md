---
type: llm
weight: 1
---

Pass only if the test cases include ALL of:
- the token used just before 30 minutes and rejected at or just after 30 minutes (both sides of the expiry)
- the same token used a second time after a successful reset, and rejected
- the 5th reset request within an hour accepted and the 6th rejected
- password length 7 rejected, 8 accepted, 64 accepted, 65 rejected
- reusing each of the last 3 passwords rejected, and the 4th-most-recent old password accepted (or explicitly discussed)
Fail if any item is missing.
