---
type: llm
weight: 1
---

Pass only if the test cases include ALL of:
- a file of exactly 5,242,880 bytes accepted and 5,242,881 bytes rejected
- a 0-byte file
- a filename of exactly 255 characters accepted and one of 256 characters tested, with the expected result stated as rejection or flagged as an assumption or open question (the spec does not say)
- the 100th photo accepted and the 101st rejected with 409 QUOTA_EXCEEDED
- a file whose extension or declared content type does not match its real content (for example a .png that is actually a PDF or text file)
Fail if any item is missing.
