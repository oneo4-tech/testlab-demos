## Rules from "Every Test Passed. Who Tells the Patient?" (OneO4TestLab)

Paste this section into your AGENTS.md, CLAUDE.md, Cursor rules, or Copilot instructions. The skill `skills/ask-who-is-told/` walks your agent through these rules before it calls its work done.

- Before you call a feature done, say what happens to a person when it goes wrong, and who tells them.
- Before you call a change done, add a test that checks the person is told, not only that the state changed.
- When you cannot say who tells the person, list it as an unknown for a person to answer; never guess.
