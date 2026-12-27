## Rules from "This Reminder Leaks a Secret. Spot It?" (OneO4TestLab)

Paste this section into your AGENTS.md, CLAUDE.md, Cursor rules, or Copilot instructions. The skill `skills/check-who-can-read/` walks your agent through these rules before it calls its work done.

- Before you call a message done, say who else could read it: on a lock screen, a shared inbox, or a log.
- Before you call a message done, remove any detail a stranger should not learn, such as a clinic department.
- Add a test that checks the private detail is absent, not only that the text matches.
