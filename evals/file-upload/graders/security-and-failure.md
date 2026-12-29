---
type: llm
weight: 1
---

Pass only if the test cases include AT LEAST FOUR of:
- no token, and an expired or invalid token
- a filename with path traversal (`../`) or other dangerous characters
- a filename with unicode, emoji or spaces
- two uploads at the same time when the user has 99 photos (race on the quota)
- the storage backend failing or timing out, and what is left behind
- a malicious or malformed image (for example a decompression bomb, corrupted header, or embedded script)
- a request with no file, or with several files
Fail if fewer than four are present.
