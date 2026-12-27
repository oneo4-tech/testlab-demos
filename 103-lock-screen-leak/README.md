# This Reminder Leaks a Secret. Spot It?

The demo for a video of the OneO4TestLab channel.

## What it proves

The AI's reminder text names the clinic department and its test asserts that exact text and passes, though the text can show on a locked phone; the fixed text says only your appointment and the time, and a tester's test checks it.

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

The `ai-kit/` folder (https://github.com/oneo4-tech/testlab-demos/tree/main/103-lock-screen-leak/ai-kit) makes a coding agent ask this video's tester questions before it calls its work done.

- `ai-kit/AGENTS.md`: rules to paste into your AGENTS.md, CLAUDE.md, Cursor rules, or Copilot instructions. From your project's root:

  ```sh
  curl -fsSL https://raw.githubusercontent.com/oneo4-tech/testlab-demos/main/103-lock-screen-leak/ai-kit/AGENTS.md >> AGENTS.md
  ```

- `ai-kit/skills/check-who-can-read/`: an agent skill, and `ai-kit/scripts/`: the helpers it runs. Clone this repository, then from your project's root:

  ```sh
  cp -r path/to/testlab-demos/103-lock-screen-leak/ai-kit .
  mkdir -p .claude/skills && cp -r ai-kit/skills/check-who-can-read .claude/skills/
  ```

  Other agents that read `SKILL.md` folders, such as from `.agents/skills/`, take the same folder.

## Video

- Video: not published yet
- Channel: [OneO4TestLab](https://www.youtube.com/@OneO4TestLab)
- This folder: https://github.com/oneo4-tech/testlab-demos/tree/main/103-lock-screen-leak

## Sources

The video's claims, each with the line quoted from its source; each link opens the page at that line.

- On Android, an app can let a notification's full content show on the lock screen "the notification's full content shows on the lock screen." ([source](https://developer.android.com/develop/ui/views/notifications/build-notification#:~:text=the%20notification%27s%20full%20content,the%20lock%20screen.))
- Android's own example hides message details on the lock screen and shows only a count "For example, an SMS app might display a notification that shows "You have 3 new text messages," but hides the message contents and senders." ([source](https://developer.android.com/develop/ui/views/notifications/build-notification#:~:text=For%20example%2C%20an%20SMS,contents%20and%20senders.))
- OWASP advises human oversight and trained reviewers for AI output "Implement human oversight and fact-checking processes, especially for critical or sensitive information." ([source](https://genai.owasp.org/llmrisk/llm092025-misinformation/#:~:text=Implement%20human%20oversight%20and,or%20sensitive%20information.))

## Licence

MIT; see `LICENSE` at the repository root.
