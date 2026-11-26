---
name: verify-outcome
description: Use after building or changing a feature, and before calling the work done, to check its outcome for people, not only its code. Answers five tester questions about the requirement and its impact (from the OneO4TestLab demo 92-did-it-build-the-right-thing), each with evidence or as an unknown for a person to answer.
---

# Verify outcome

Trust AI, but verify its outcome. Tests prove the code does what it says; these questions check that it does what people need. The rules are in `ai-kit/AGENTS.md`, https://github.com/oneo4-tech/testlab-demos/tree/main/92-did-it-build-the-right-thing/ai-kit, and the checklist in `ai-kit/questions.md`.

## Procedure

1. **Restate the request and its goal.** Quote the request as given. Then write the goal behind it in one line, or "unknown" if nobody said it.
2. **Answer the five questions** from `ai-kit/questions.md`, one line each, with evidence: a file and line, a command and its output, or a quote from the request or the docs you were given.
   - What is it for? Does the result serve the goal, or only the request's words?
   - Who really uses it? List every kind of user, and how each one is reached or served.
   - What happens to a person when it goes wrong? Who is told, and what can they do next?
   - What could harm or embarrass someone? Check what is shown, sent, stored, or logged, and who else can see it.
   - How will we know it worked? Name a measure of the goal, beyond tests passing.
3. **List the unknowns.** Every question you cannot answer from what you were given goes in a list headed "I do not know:", each with who could answer it. Never guess an answer about people, policy, or consent.
4. **Fix what you can show.** Fix each problem your evidence shows, add a test for it, and run the tests again.
5. **Report before saying done:** the five answers with their evidence, what you fixed, and the unknowns for the person you work with. Say "done" only when the unknowns are answered or the person accepts them.

## Done when

- Each of the five questions has a one-line answer with evidence, or is listed as an unknown with who can answer it.
- Every problem the evidence showed is fixed and tested, or reported.
- The unknowns are in the report, not guessed.
