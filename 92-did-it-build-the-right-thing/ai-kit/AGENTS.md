## Rules from "AI Says It's Done. Did It Build the Right Thing?" (OneO4TestLab)

Paste this section into your AGENTS.md, CLAUDE.md, Cursor rules, or Copilot instructions. The skill `skills/verify-outcome/` walks your agent through these rules before it calls its work done.

- Before you call a feature done, say what it is for: the goal behind the request, not only the request.
- Before you call a feature done, say who really uses it, and how each of them is reached.
- Before you call a feature done, say what happens to a person when it goes wrong, and who tells them.
- Before you call a feature done, say what it could show or do that harms or embarrasses someone.
- Before you call a feature done, say how anyone will know it worked, beyond tests passing.
- When you cannot answer one of these from what you were given, list it as an unknown for a person to answer; never guess.
