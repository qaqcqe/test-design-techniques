---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

We are adding "forgot password" to our web app. List the test cases we need. Test cases only, no code.

Requirements:
1. The user enters their email on the reset page. If the email belongs to an account, a reset link is emailed.
2. The link contains a token that is valid for 30 minutes and can be used only once.
3. A user can request at most 5 reset emails per hour.
4. The new password must be 8 to 64 characters long and must not be one of the user's last 3 passwords.
5. After a successful reset, all of the user's existing sessions are signed out.
