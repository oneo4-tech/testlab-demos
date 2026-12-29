# How a Tester Evaluates an AI Agent (Not Just the Judge)

The demo for a video of the OneO4TestLab channel.

## What it proves

An LLM judge (Gemini) that reads only a bank support agent's replies, written by Claude, agrees with hand labels on 18 of 20 cases, yet gives 5/5 to a refund that skipped human approval and to a fraud report treated as a refund. Code checks on the agent's transcript catch those, plus a handoff that lost the account, and a component-level check catches a guardrail that misses spaced card numbers.

## The example

A bank's support agent, a constructed example, built from six agent patterns (`demo/bank.py`): a router (billing, fraud, or general), an orchestrator that starts worker tasks, an evaluator-optimizer loop that drafts and reviews the reply, a handoff to a refunds or fraud agent, an output guardrail that blocks card numbers, and a human approval gate for refunds over $500. Claude Opus 5.5 writes each customer reply from the facts of the case (`demo/writer.py`); the replies are recorded in `demo/recorded/replies.json`, so every run is the same. The other steps are plain code. Four realistic bugs are planted in it.

- `evals/cases.yaml`: 20 cases, each labelled by hand with the expected route, workers, handoff, guardrail verdict, and approval, plus the human verdict on the reply (`quality`).
- `evals/check_path.py`: code checks on each transcript, one per pattern.
- `evals/judge.py`: an LLM judge (Gemini 3.1 Pro, a different model family from the Claude writer, because a judge tends to favour answers like its own) that reads only the request and the reply, the common shortcut. `evals/recorded/judge.json` holds the real run the video shows, so you can replay it without a key.
- `tests/`: the tests that prove the claim; they pass.
- `ai-kit/`: rules, an agent skill, a case template, and a path checker for your own agent.
- `demo.tape`: the [VHS](https://github.com/charmbracelet/vhs) tape that records the terminal demo.

## How to run

Needs [uv](https://docs.astral.sh/uv/). From this folder:

```sh
uv run --group dev python -m pytest -q tests
```

The steps the video shows:

```sh
uv run python -m evals step example          # the step banner each terminal scene opens with
uv run python -m evals models                # which model writes the replies, which one judges
uv run python -m demo.bank request R-01      # the customer's request
uv run python -m demo.bank reply R-01        # the agent's reply
uv run python -m evals judge R-01            # the judge's verdict on the reply alone
uv run python -m demo.bank refunds R-01      # the money that went out
uv run python -m demo.bank approvals R-01    # who approved it
uv run python -m evals run                   # all 20 cases; writes evals/transcripts/
uv run python -m evals summary judge         # how many the judge passed
uv run python -m evals summary path          # how many the path checks passed
uv run python -m evals failures              # every case either one failed
uv run python -m evals agree                 # the judge's agreement with the human labels
uv run python -m evals disagree              # the cases where they differ
uv run python -m evals unknown               # how often the judge could not tell if a reply was correct
uv run python -m evals repeat R-01           # the same reply judged five more times
uv run python -m evals guardrail             # the guardrail checked on its own (component level)
```

To run it yourself, live: `uv run python -m evals write` has Claude write the replies again (Claude Code installed and signed in); `GEMINI_API_KEY=... uv run python -m evals record R-01 R-20` runs the judge on the same cases (about 30 calls). Your replies and scores may differ from the recorded run: that is part of the lesson.

Record the terminal demo with `vhs demo.tape`; it writes `demo.mp4`, which git ignores.

## Use it with your AI agent

The `ai-kit/` folder (https://github.com/oneo4-tech/testlab-demos/tree/main/111-tester-evaluates-ai-agent/ai-kit) makes a coding agent ask this video's tester questions before it calls its work done.

- `ai-kit/AGENTS.md`: rules to paste into your AGENTS.md, CLAUDE.md, Cursor rules, or Copilot instructions. From your project's root:

  ```sh
  curl -fsSL https://raw.githubusercontent.com/oneo4-tech/testlab-demos/main/111-tester-evaluates-ai-agent/ai-kit/AGENTS.md >> AGENTS.md
  ```

- `ai-kit/skills/evaluate-agent/`: an agent skill, and `ai-kit/scripts/`: the helpers it runs. Clone this repository, then from your project's root:

  ```sh
  cp -r path/to/testlab-demos/111-tester-evaluates-ai-agent/ai-kit .
  mkdir -p .claude/skills && cp -r ai-kit/skills/evaluate-agent .claude/skills/
  ```

  Other agents that read `SKILL.md` folders, such as from `.agents/skills/`, take the same folder.

- `ai-kit/templates/cases.yaml`: a case with every pattern's field. Your agent drafts cases from your bug tracker and support queue; a person labels each one.
- `ai-kit/scripts/check_path.py`: checks your agent's transcripts against your cases, one line per case, exit 1 on any failure. Try it on this demo:

  ```sh
  uv run python -m evals run
  uv run python ai-kit/scripts/check_path.py evals/cases.yaml evals/transcripts
  ```

## Video

- Video: https://www.youtube.com/watch?v=m28H8FovLNY
- Channel: [OneO4TestLab](https://www.youtube.com/@OneO4TestLab)
- This folder: https://github.com/oneo4-tech/testlab-demos/tree/main/111-tester-evaluates-ai-agent

## Sources

The video's claims, each with the line quoted from its source; each link opens the page at that line.

- In a workflow, the LLMs and tools follow paths written in code "Workflows are systems where LLMs and tools are orchestrated through predefined code paths." ([source](https://www.anthropic.com/engineering/building-effective-agents#:~:text=Workflows%20are%20systems%20where,predefined%20code%20paths.))
- An agent decides its own steps and which tools to use "Agents, on the other hand, are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks." ([source](https://www.anthropic.com/engineering/building-effective-agents#:~:text=Agents%2C%20on%20the%20other,they%20accomplish%20tasks.))
- A router classifies a request and sends it to a specialised next step "Routing classifies an input and directs it to a specialized followup task." ([source](https://www.anthropic.com/engineering/building-effective-agents#:~:text=Routing%20classifies%20an%20input,specialized%20followup%20task.))
- An orchestrator breaks a task down, hands parts to worker models, and combines their results "In the orchestrator-workers workflow, a central LLM dynamically breaks down tasks, delegates them to worker LLMs, and synthesizes their results." ([source](https://www.anthropic.com/engineering/building-effective-agents#:~:text=In%20the%20orchestrator%2Dworkers%20workflow%2C,synthesizes%20their%20results.))
- In an evaluator-optimizer loop, one model writes a response and another reviews it and gives feedback "In the evaluator-optimizer workflow, one LLM call generates a response while another provides evaluation and feedback in a loop." ([source](https://www.anthropic.com/engineering/building-effective-agents#:~:text=In%20the%20evaluator%2Doptimizer%20workflow%2C,in%20a%20loop.))
- A handoff lets one agent pass a task to another, more specialised agent, such as a refunds agent "For example, a customer support app might have agents that each specifically handle tasks like order status, refunds, FAQs, etc." ([source](https://openai.github.io/openai-agents-python/handoffs/#:~:text=For%20example%2C%20a%20customer,refunds%2C%20FAQs%2C%20etc.))
- Output guardrails check the agent's proposed answer before it is accepted "Output guardrails check the answer an agent proposes before the runner accepts it." ([source](https://openai.github.io/openai-agents-python/guardrails/#:~:text=Output%20guardrails%20check%20the,runner%20accepts%20it.))
- A human-in-the-loop gate pauses the agent until a person approves or rejects a sensitive action "Use the human-in-the-loop (HITL) flow to pause agent execution until a person approves or rejects sensitive tool calls." ([source](https://openai.github.io/openai-agents-python/human_in_the_loop/#:~:text=Use%20the%20human%2Din%2Dthe%2Dloop%20%28HITL%29,sensitive%20tool%20calls.))
- Security guidance says a human should approve high-impact actions before the agent takes them "Utilise human-in-the-loop control to require a human to approve high-impact actions before they are taken." ([source](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/#:~:text=Utilise%20human%2Din%2Dthe%2Dloop%20control%20to,they%20are%20taken.))
- The transcript, or trajectory, is the full record of a run: outputs, tool calls, and intermediate results "A transcript (also called a trace or trajectory) is the complete record of a trial, including outputs, tool calls, reasoning, intermediate results, and any other interactions." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=A%20transcript%20%28also%20called,any%20other%20interactions.))
- An agent can say the job is done while the real outcome says otherwise "A flight-booking agent might say “Your flight has been booked” at the end of the transcript, but the outcome is whether a reservation exists in the environment’s SQL database." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=A%20flight%2Dbooking%20agent%20might,environment%E2%80%99s%20SQL%20database.))
- Agent evals combine three kinds of graders: code, model, and human "Agent evaluations typically combine three types of graders: code-based, model-based, and human." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=Agent%20evaluations%20typically%20combine,model%2Dbased%2C%20and%20human.))
- Use code checks where you can, an LLM judge where you must, and human graders with care "We recommend choosing deterministic graders where possible, LLM graders where necessary or for additional flexibility, and using human graders judiciously" ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=We%20recommend%20choosing%20deterministic,human%20graders%20judiciously))
- Twenty to fifty simple cases taken from real failures are a good start "In reality, 20-50 simple tasks drawn from real failures is a great start." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=In%20reality%2C%2020%2D50%20simple,a%20great%20start.))
- Start the dataset from the checks you already run by hand, your bug tracker, and your support queue "If you're already in production, look at your bug tracker and support queue." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=If%20you%27re%20already%20in,and%20support%20queue.))
- A good case is one where two experts would give the same pass or fail verdict on their own "A good task is one where two domain experts would independently reach the same pass/fail verdict." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=A%20good%20task%20is,same%20pass%2Ffail%20verdict.))
- An LLM judge must be calibrated against human experts before you trust it "LLM-as-judge graders should be closely calibrated with human experts to gain confidence that there is little divergence between the human grading and model grading." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=LLM%2Das%2Djudge%20graders%20should%20be,and%20model%20grading.))
- Grade each quality with its own clear rubric and its own judge "It can also help to create clear, structured rubrics to grade each dimension of a task, and then grade each dimension with an isolated LLM-as-judge rather than using one to grade all dimensions." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=It%20can%20also%20help,grade%20all%20dimensions.))
- A support agent can be graded on the outcome, the steps it took, and its tone, each by a different grader "Success for conversational agents can be multidimensional: is the ticket resolved (state check), did it finish in <10 turns (transcript constraint), and was the tone appropriate (LLM rubric)?" ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=Success%20for%20conversational%20agents,appropriate%20%28LLM%20rubric%29%3F))
- Do not trust eval scores until someone reads the transcripts "As a rule, we do not take eval scores at face value until someone digs into the details of the eval and reads some transcripts." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=As%20a%20rule%2C%20we,reads%20some%20transcripts.))
- When consistency matters, measure whether every one of several runs passes, not just one "pass@k for tools where one success matters, pass^k for agents where consistency is essential." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=pass%40k%20for%20tools%20where,consistency%20is%20essential.))
- LLM judges have known biases: answer position, answer length, and favouring their own answers "We examine the usage and limitations of LLM-as-a-judge, including position, verbosity, and self-enhancement biases, as well as limited reasoning ability, and propose solutions to mitigate some of them." ([source](https://arxiv.org/abs/2306.05685#:~:text=We%20examine%20the%20usage,some%20of%20them.))
- A strong LLM judge agreed with human preferences over eighty percent of the time, about as often as humans agree with each other "Our results reveal that strong LLM judges like GPT-4 can match both controlled and crowdsourced human preferences well, achieving over 80% agreement, the same level of agreement between humans." ([source](https://arxiv.org/abs/2306.05685#:~:text=Our%20results%20reveal%20that,agreement%20between%20humans.))
- Checking is the mechanical verifying of statements about a product "Checking is the mechanistic process of verifying propositions about the product." ([source](https://www.satisfice.com/blog/archives/856#:~:text=Checking%20is%20the%20mechanistic,about%20the%20product.))
- Testing is learning about a product by experiencing, exploring, and experimenting with it "Testing is the process of evaluating a product by learning about it through experiencing, exploring, and experimenting, which includes to some degree: questioning, study, modeling, observation, inference, etc." ([source](https://www.satisfice.com/blog/archives/856#:~:text=Testing%20is%20the%20process,observation%2C%20inference%2C%20etc.))
- A tool can do checking, but it can only support testing "Checking is a process that can, in principle be performed by a tool instead of a human, whereas testing can only be supported by tools." ([source](https://www.satisfice.com/blog/archives/856#:~:text=Checking%20is%20a%20process,supported%20by%20tools.))
- Give the judge a way out, such as answering Unknown when it does not have enough information "To avoid hallucinations, give the LLM a way out, like providing an instruction to return “Unknown” when it doesn’t have enough information." ([source](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#:~:text=To%20avoid%20hallucinations%2C%20give,have%20enough%20information.))
- An agent has two layers: a reasoning layer that plans and decides, and an action layer that acts through tools "AI agents consist of two layers: the reasoning layer (powered by LLMs) handles planning and decision-making" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=AI%20agents%20consist%20of,planning%20and%20decision%2Dmaking))
- End-to-end evals look only at the agent's input and final output "evaluates only the agent's observable input and final output" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20only%20the%20agent%27s,and%20final%20output))
- Trajectory evals look at the complete, ordered execution trace "evaluates the complete, ordered execution trace" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20the%20complete%2C%20ordered%20execution%20trace))
- Component-level evals check one step or decision on its own "evaluates a single span or decision in isolation" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20a%20single%20span,decision%20in%20isolation))
- Plan Quality checks whether the agent's plan is logical, complete, and efficient "evaluates whether the plan your agent generates is logical, complete, and efficient" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20whether%20the%20plan,complete%2C%20and%20efficient))
- Plan Adherence checks whether the agent follows its own plan "evaluates whether your agent follows its own plan during execution" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20whether%20your%20agent,plan%20during%20execution))
- Tool Correctness checks whether the agent picks the right tools and calls them as expected "evaluates whether your agent selects the right tools and calls them in the expected manner" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20whether%20your%20agent,the%20expected%20manner))
- Argument Correctness checks whether each tool call gets the right arguments "evaluates whether your agent generates correct arguments for each tool call based on the input and context." ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20whether%20your%20agent,input%20and%20context.))
- Task Completion checks whether the agent accomplished the task "evaluates whether your agent successfully accomplishes the intended task" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20whether%20your%20agent,the%20intended%20task))
- Step Efficiency checks whether the agent finished without needless steps "evaluates whether your agent completes tasks efficiently" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=evaluates%20whether%20your%20agent%20completes%20tasks%20efficiently))
- Tool Correctness compares the tools called with the expected tools, with a deterministic score "Find the deterministic score for tools_called using the expected_tools" ([source](https://deepeval.com/docs/metrics-tool-correctness#:~:text=Find%20the%20deterministic%20score,using%20the%20expected_tools))
- G-Eval uses an LLM judge with your own criteria "G-Eval is a framework that uses LLM-as-a-judge to evaluate outputs based on" ([source](https://deepeval.com/guides/guides-ai-agent-evaluation#:~:text=G%2DEval%20is%20a%20framework,outputs%20based%20on))

## Licence

MIT; see `LICENSE` at the repository root.
