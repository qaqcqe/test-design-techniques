---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Design the test cases for this API endpoint. Output the test cases only.

`POST /api/photos` (multipart upload)
- Requires a logged-in user (Bearer token).
- Accepts PNG and JPEG images up to 5 MB (5,242,880 bytes).
- Original filename is kept, maximum 255 characters.
- Each user can store at most 100 photos; uploads beyond that return 409 QUOTA_EXCEEDED.
- Returns 201 with the photo id on success.
