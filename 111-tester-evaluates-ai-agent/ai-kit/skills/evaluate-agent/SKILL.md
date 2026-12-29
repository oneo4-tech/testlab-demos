---
name: evaluate-agent
description: Use when building, changing, or reviewing the evals of an AI agent or agent workflow (router, orchestrator, evaluator-optimizer, handoff, guardrail, human approval), or before calling an agent evaluated or ready. Maps each pattern to a code check on the transcript, drafts hand-labelled cases, keeps the LLM judge for reader qualities, and checks the judge against human labels (from the OneO4TestLab demo 111-tester-evaluates-ai-agent).
---

# Evaluate agent

The rules come from `ai-kit/AGENTS.md`, https://github.com/oneo4-tech/testlab-demos/tree/main/111-tester-evaluates-ai-agent/ai-kit.

## Procedure

1. **Map the agent:** list each pattern it uses and the transcript field that shows it:
   - router: the route chosen; orchestrator: the workers started; evaluator-optimizer: the review rounds;
   - handoff: the agent reached and the context passed (account or customer id);
   - guardrail: its verdict (pass or block); human approval: who approved, for which actions.
   A pattern with no field in the transcript cannot be checked: say so, and ask for it to be logged.
2. **Draft the cases** from `ai-kit/templates/cases.yaml`, taken from the bug tracker, the support queue, and the checks people already run by hand: 20 to 50 to start. Fill every `expect` field. Leave `labelled_by` and `quality` empty and ask the person to label each case by hand; never label them yourself, as your labels would share the judge's blind spots.
3. **Check the path in code:** run `uv run --with pyyaml python3 ai-kit/scripts/check_path.py <cases.yaml> <transcripts-dir>`, or add its checks to the project's test suite. Every rule with one right answer (route, handoff, approval over a limit, a guardrail verdict) is a code check, never a judge question. Then check each guardrail and other single component on its own with crafted inputs (every format of a card number, say), since the cases may never make it act.
4. **Keep the judge for reader qualities:** one judge per quality (such as tone, clarity, accuracy against the expected reply), each with a written rubric for every score and an `unknown` answer allowed. Run the judge on a different model family from the model that writes the agent's replies. Save the model and prompt with every result.
5. **Calibrate the judge:** compare its pass or fail with the human `quality` label on every case; report the agreement (such as 17 of 20) and list each disagreement. Run one case several times and report the spread. Recheck whenever the prompt or model changes.
6. **Read the transcripts** of every failing and disagreeing case before reporting a score.
7. **Report** each rule of `ai-kit/AGENTS.md` with its answer and evidence (a command and its output, or a file and line), the path check result, the judge's agreement with humans, and what is still unchecked.

## Done when

- Every pattern the agent uses has a code check on the transcript, or is listed as unchecked.
- Every case is labelled by a person, and the judge's agreement with those labels is measured.
- Every rule has a one-line answer with evidence.
