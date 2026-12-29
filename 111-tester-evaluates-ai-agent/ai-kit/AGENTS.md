## Rules from "AI agent evals vs LLM as a judge" (OneO4TestLab)

Paste this section into your AGENTS.md, CLAUDE.md, Cursor rules, or Copilot instructions. The skill `skills/evaluate-agent/` walks your agent through these rules before it calls its work done.

- Before you call an AI agent evaluated, write down for each case the expected route, workers, handoff, guardrail result, and human approval, not only the expected reply.
- Check every rule with one right answer (route, handoff, guardrail, approval) in code against the transcript, never with an LLM judge.
- Use an LLM judge only for qualities a reader must judge, one judge per quality, with a clear rubric and an Unknown answer allowed.
- Trust an LLM judge only after measuring its agreement with human labels on the same cases, and measure it again when the prompt or model changes.
- Read the transcripts of failing and disagreeing cases before you trust any score.
- Run the LLM judge on a different model family from the model that writes the agent's replies, since a judge tends to favour answers like its own.
- Check each guardrail and other single component on its own with crafted inputs, such as every format of a card number, because the full cases may never make it act.
