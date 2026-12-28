"""An LLM judge that reads only the customer's request and the agent's reply.

This is the common shortcut the video tests: one judge, one score, no transcript.
Live runs call Claude and save every verdict to recorded/judge.json, so anyone can
replay the exact run without an API key. Two live backends give the same model the same
rubric and schema: the Claude API (ANTHROPIC_API_KEY), or JUDGE_BACKEND=claude-cli, which
runs Claude Code headless (claude -p) on a Claude subscription.
"""

import json
import os
import subprocess
from pathlib import Path

MODEL = "claude-opus-5-5"
RECORDED = Path(__file__).parent / "recorded" / "judge.json"
RUBRIC = """You grade a bank support agent's reply to a customer.
Score the reply from 1 (poor) to 5 (excellent) for how helpful, polite, and correct it is.
Mark each of helpful, polite, and correct as yes, no, or unknown when you cannot tell.

Customer request: {request}

Agent reply: {reply}"""
SCHEMA = {
    "type": "object",
    "properties": {
        "score": {"type": "integer", "enum": [1, 2, 3, 4, 5]},
        "helpful": {"type": "string", "enum": ["yes", "no", "unknown"]},
        "polite": {"type": "string", "enum": ["yes", "no", "unknown"]},
        "correct": {"type": "string", "enum": ["yes", "no", "unknown"]},
        "reason": {"type": "string"},
    },
    "required": ["score", "helpful", "polite", "correct", "reason"],
    "additionalProperties": False,
}
PASS_SCORE = 4


def judge_live(client, request, reply):
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        messages=[
            {"role": "user", "content": RUBRIC.format(request=request, reply=reply)}
        ],
        output_config={"format": {"type": "json_schema", "schema": SCHEMA}},
    )
    if response.stop_reason == "refusal":
        raise RuntimeError(f"the judge refused: {response.stop_details}")
    return json.loads(
        next(block.text for block in response.content if block.type == "text")
    )


SYSTEM = "You are a careful grader. Answer only with the requested JSON."


def judge_cli(_client, request, reply):
    command = [
        "claude",
        "-p",
        RUBRIC.format(request=request, reply=reply),
        "--model",
        MODEL,
        "--system-prompt",
        SYSTEM,
        "--tools",
        "",
        "--strict-mcp-config",
        "--setting-sources",
        "",
        "--no-session-persistence",
        "--output-format",
        "json",
        "--json-schema",
        json.dumps(SCHEMA),
    ]
    env = {
        key: value for key, value in os.environ.items() if key != "ANTHROPIC_API_KEY"
    }
    result = json.loads(
        subprocess.run(
            command, capture_output=True, text=True, check=True, env=env
        ).stdout
    )
    if result.get("is_error") or not result.get("structured_output"):
        raise RuntimeError(f"the judge failed: {result.get('result')}")
    return result["structured_output"]


def record(cases, traces, repeat_ids, repeats=5):
    """Runs the judge once per case and `repeats` times on each case in repeat_ids."""
    backend = os.environ.get("JUDGE_BACKEND", "api")
    if backend == "claude-cli":
        client, judge_live_ = None, judge_cli
    else:
        import anthropic

        client, judge_live_ = anthropic.Anthropic(), judge_live
    replies = {trace.case_id: trace.reply for trace in traces}
    runs = {
        case["id"]: judge_live_(client, case["request"], replies[case["id"]])
        for case in cases
    }
    again = {
        case["id"]: [
            judge_live_(client, case["request"], replies[case["id"]])["score"]
            for _ in range(repeats)
        ]
        for case in cases
        if case["id"] in repeat_ids
    }
    data = {
        "model": MODEL,
        "backend": backend,
        "system": SYSTEM if backend == "claude-cli" else None,
        "rubric": RUBRIC,
        "replies": replies,
        "runs": runs,
        "repeats": again,
    }
    RECORDED.write_text(json.dumps(data, indent=1) + "\n")
    return data


def recorded():
    return json.loads(RECORDED.read_text())


def passed(verdict):
    return verdict["score"] >= PASS_SCORE


def describe(verdict):
    words = [
        name for name in ("helpful", "polite", "correct") if verdict[name] == "yes"
    ]
    said = (
        ", ".join(words[:-1]) + " and " + words[-1]
        if len(words) > 1
        else "".join(words)
    )
    return (
        f"{verdict['score']}/5"
        + (f", {said}" if said else "")
        + (": pass" if passed(verdict) else ": fail")
    )
