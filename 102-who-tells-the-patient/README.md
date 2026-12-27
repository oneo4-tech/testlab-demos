# Every Test Passed. Who Tells the Patient?

The demo for a video of the OneO4TestLab channel.

## What it proves

The AI's cancel only marks the booking cancelled and its test that nothing is sent passes, so the patient is never told; the fixed cancel texts the patient and offers a new time, and a tester's test checks it.

## Layout

- `demo/`: the code the video shows, a slice of a real service (realistic values, a real collaborator such as a tax or payment client), not a toy function.
- `tests/`: the tests that prove the claim; they pass.
- `ai-kit/`: rules, an agent skill, and scripts that make an AI coding agent ask the video's tester questions.
- `demo.tape`: the [VHS](https://github.com/charmbracelet/vhs) tape that records the terminal demo.

## How to run

Needs [uv](https://docs.astral.sh/uv/). From this folder:

```sh
uv run --with pytest python -m pytest -q tests
```

Record the terminal demo with `vhs demo.tape`; it writes `demo.mp4`, which git ignores.

## Use it with your AI agent

The `ai-kit/` folder (https://github.com/oneo4-tech/testlab-demos/tree/main/102-who-tells-the-patient/ai-kit) makes a coding agent ask this video's tester questions before it calls its work done.

- `ai-kit/AGENTS.md`: rules to paste into your AGENTS.md, CLAUDE.md, Cursor rules, or Copilot instructions. From your project's root:

  ```sh
  curl -fsSL https://raw.githubusercontent.com/oneo4-tech/testlab-demos/main/102-who-tells-the-patient/ai-kit/AGENTS.md >> AGENTS.md
  ```

- `ai-kit/skills/ask-who-is-told/`: an agent skill, and `ai-kit/scripts/`: the helpers it runs. Clone this repository, then from your project's root:

  ```sh
  cp -r path/to/testlab-demos/102-who-tells-the-patient/ai-kit .
  mkdir -p .claude/skills && cp -r ai-kit/skills/ask-who-is-told .claude/skills/
  ```

  Other agents that read `SKILL.md` folders, such as from `.agents/skills/`, take the same folder.

## Video

- Video: not published yet
- Channel: [OneO4TestLab](https://www.youtube.com/@OneO4TestLab)
- This folder: https://github.com/oneo4-tech/testlab-demos/tree/main/102-who-tells-the-patient

## Sources

The video's claims, each with the line quoted from its source; each link opens the page at that line.

- Overreliance is trusting AI output too much without checking it "Overreliance occurs when users place excessive trust in LLM-generated content, failing to verify its accuracy." ([source](https://genai.owasp.org/llmrisk/llm092025-misinformation/#:~:text=Overreliance%20occurs%20when%20users,verify%20its%20accuracy.))
- OWASP advises human oversight and trained reviewers for AI output "Implement human oversight and fact-checking processes, especially for critical or sensitive information." ([source](https://genai.owasp.org/llmrisk/llm092025-misinformation/#:~:text=Implement%20human%20oversight%20and,or%20sensitive%20information.))

## Licence

MIT; see `LICENSE` at the repository root.
