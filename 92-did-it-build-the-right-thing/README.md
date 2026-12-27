# AI Says It's Done. Did It Build the Right Thing?

The demo for a video of the OneO4TestLab channel.

## What it proves

An AI agent's reminder feature passes all of its own tests, including errors and edge cases, yet five tester questions about the requirement and its impact find what it could not know: the reminder is too late, most patients are never reached, a cancelled patient is never told, the lock screen exposes the clinic, and success is never measured.

## Layout

- `demo/reminders.py`: clinic appointment reminders as an AI agent built them from one prompt, "Send patients a reminder before their appointment." Good code: it validates input, skips cancelled and past bookings, retries a failed send, and sends once. The clinic and its 120 patients (`demo/patients.py`) are a constructed example; no real person.
- `demo/reminders_fixed.py`: the same reminders after the five tester questions: a day's notice, each patient reached the way they choose, a cancelled patient told and offered a new time, no department name in the text, and missed appointments counted each week.
- `demo/clinic.py`: the terminal demo, what the reminders do for the clinic's patients before and after the fix.
- `demo/agent-answers.txt`: an AI agent's answers when asked the five questions about `demo/reminders.py`, recorded verbatim on 2026-11-26 with Claude Code (`claude -p`, read-only); `demo/agent-answers-full.md` is a longer answer to the same questions. Asked, it found most of the problems; it never asked on its own, and it listed what only the clinic's people can answer.
- `tests/test_ai.py`: the agent's twelve tests; they pass.
- `tests/test_tester.py`: the tester's five questions as checks; they pass on the fixed version, and each shows what the first version does.
- `ai-kit/`: rules, an agent skill, and scripts that make an AI coding agent ask the video's tester questions.
- `demo.tape`: the [VHS](https://github.com/charmbracelet/vhs) tape that records the terminal demo.

## How to run

Needs [uv](https://docs.astral.sh/uv/). From this folder:

```sh
uv run --with pytest python -m pytest -q tests
```

Then see each step of the video:

```sh
python3 -m demo.clinic report                 # the prompt
python3 -m demo.clinic remind-time            # 1. what is it for? the reminder goes an hour before
python3 -m demo.clinic remind-time --fixed    #    a day before
python3 -m demo.clinic reach                  # 2. who really uses it? 48 of 120 have email
python3 -m demo.clinic reach --unreached
python3 -m demo.clinic reach --fixed
python3 -m demo.clinic cancel                 # 3. what happens to a person when it goes wrong?
python3 -m demo.clinic inbox
python3 -m demo.clinic inbox --fixed
python3 -m demo.clinic lockscreen             # 4. what could harm or embarrass someone?
python3 -m demo.clinic lockscreen --fixed
python3 -m demo.clinic measure                # 5. how will we know it worked?
python3 -m demo.clinic measure --fixed
```

Record the terminal demo with `vhs demo.tape`; it writes `demo.mp4`, which git ignores.

## Use it with your AI agent

The `ai-kit/` folder (https://github.com/oneo4-tech/testlab-demos/tree/main/92-did-it-build-the-right-thing/ai-kit) makes a coding agent ask this video's tester questions before it calls its work done.

- `ai-kit/AGENTS.md`: rules to paste into your AGENTS.md, CLAUDE.md, Cursor rules, or Copilot instructions. From your project's root:

  ```sh
  curl -fsSL https://raw.githubusercontent.com/oneo4-tech/testlab-demos/main/92-did-it-build-the-right-thing/ai-kit/AGENTS.md >> AGENTS.md
  ```

- `ai-kit/questions.md`: the five questions as a one-page checklist for your reviews, with the clinic's example for each.
- `ai-kit/skills/verify-outcome/`: an agent skill. Your agent answers the five questions with evidence, fixes what it can show, and lists what it does not know for you to answer before it says done. It needs no helper scripts. Clone this repository, then from your project's root:

  ```sh
  cp -r path/to/testlab-demos/92-did-it-build-the-right-thing/ai-kit .
  mkdir -p .claude/skills && cp -r ai-kit/skills/verify-outcome .claude/skills/
  ```

  Other agents that read `SKILL.md` folders, such as from `.agents/skills/`, take the same folder.

## Video

- Video: https://www.youtube.com/watch?v=v6ovrB3By-8
- Channel: [OneO4TestLab](https://www.youtube.com/@OneO4TestLab)
- This folder: https://github.com/oneo4-tech/testlab-demos/tree/main/92-did-it-build-the-right-thing

## Sources

The video's claims, each with the line quoted from its source; each link opens the page at that line.

- AI assistants tend to give answers that match what the user already believes, even over true ones "But human feedback may also encourage model responses that match user beliefs over truthful ones, a behaviour known as sycophancy." ([source](https://arxiv.org/abs/2310.13548#:~:text=But%20human%20feedback%20may,known%20as%20sycophancy.))
- Five leading AI assistants showed this agreeing behaviour across four different tasks "We first demonstrate that five state-of-the-art AI assistants consistently exhibit sycophancy across four varied free-form text-generation tasks." ([source](https://arxiv.org/abs/2310.13548#:~:text=We%20first%20demonstrate%20that,free%2Dform%20text%2Dgeneration%20tasks.))
- In a user study, people with an AI assistant wrote less secure code than people without one "Overall, we find that participants who had access to an AI assistant based on OpenAI's codex-davinci-002 model wrote significantly less secure code than those without access." ([source](https://arxiv.org/abs/2211.03622#:~:text=Overall%2C%20we%20find%20that,those%20without%20access.))
- People with the AI assistant were also more likely to believe their code was secure "Additionally, participants with access to an AI assistant were more likely to believe they wrote secure code than those without access to the AI assistant." ([source](https://arxiv.org/abs/2211.03622#:~:text=Additionally%2C%20participants%20with%20access,the%20AI%20assistant.))
- People who trusted the AI less and worked more on their prompts wrote code with fewer vulnerabilities "Furthermore, we find that participants who trusted the AI less and engaged more with the language and format of their prompts (e.g. re-phrasing, adjusting temperature) provided code with fewer security vulnerabilities." ([source](https://arxiv.org/abs/2211.03622#:~:text=Furthermore%2C%20we%20find%20that,fewer%20security%20vulnerabilities.))
- Overreliance is trusting AI output too much without checking it "Overreliance occurs when users place excessive trust in LLM-generated content, failing to verify its accuracy." ([source](https://genai.owasp.org/llmrisk/llm092025-misinformation/#:~:text=Overreliance%20occurs%20when%20users,verify%20its%20accuracy.))
- OWASP advises human oversight and trained reviewers for AI output "Implement human oversight and fact-checking processes, especially for critical or sensitive information." ([source](https://genai.owasp.org/llmrisk/llm092025-misinformation/#:~:text=Implement%20human%20oversight%20and,or%20sensitive%20information.))
- More developers distrust the accuracy of AI tools than trust it "More developers actively distrust the accuracy of AI tools (46%) than trust it (33%), and only a fraction (3%) report "highly trusting" the output." ([source](https://survey.stackoverflow.co/2025/ai#:~:text=More%20developers%20actively%20distrust,trusting%22%20the%20output.))
- The top developer frustration is AI solutions that are almost right, but not quite "The biggest single frustration, cited by 66% of developers, is dealing with "AI solutions that are almost right, but not quite,"" ([source](https://survey.stackoverflow.co/2025/ai#:~:text=The%20biggest%20single%20frustration%2C,but%20not%20quite%2C%22))
- On Android, an app can let a notification's full content show on the lock screen "the notification's full content shows on the lock screen." ([source](https://developer.android.com/develop/ui/views/notifications/build-notification#:~:text=the%20notification%27s%20full%20content,the%20lock%20screen.))
- Android's own example hides message details on the lock screen and shows only a count "For example, an SMS app might display a notification that shows "You have 3 new text messages," but hides the message contents and senders." ([source](https://developer.android.com/develop/ui/views/notifications/build-notification#:~:text=For%20example%2C%20an%20SMS,contents%20and%20senders.))

## Licence

MIT; see `LICENSE` at the repository root.
