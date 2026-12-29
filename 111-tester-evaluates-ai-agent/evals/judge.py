"""An LLM judge that reads only the customer's request and the agent's reply.

This is the common shortcut the video tests: one judge, one score, no transcript.
The agent's replies are written by Claude (demo/writer.py), so the judge runs on a
different model family, Gemini, because a judge tends to favour answers like its own.
Live runs call the Gemini API (GEMINI_API_KEY) and save every verdict to
recorded/judge.json, so anyone can replay the exact run without a key.
"""

import json
import os
import urllib.request
from pathlib import Path

from demo import writer

MODEL = "gemini-3.1-pro-preview"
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


GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def judge_live(request, reply):
    body = {
        "contents": [{"parts": [{"text": RUBRIC.format(request=request, reply=reply)}]}],
        "generationConfig": {
            "responseMimeType": "application/json",
            "responseJsonSchema": SCHEMA,
        },
    }
    http = urllib.request.Request(
        GEMINI_URL.format(model=MODEL),
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": os.environ["GEMINI_API_KEY"],
        },
    )
    with urllib.request.urlopen(http, timeout=300) as response:
        result = json.load(response)
    candidate = result["candidates"][0]
    if candidate.get("finishReason") != "STOP":
        raise RuntimeError(f"the judge stopped: {candidate.get('finishReason')}")
    return json.loads(candidate["content"]["parts"][0]["text"])


def record(cases, traces, repeat_ids, repeats=5):
    """Runs the judge once per case and `repeats` times on each case in repeat_ids."""
    replies = {trace.case_id: trace.reply for trace in traces}
    runs = {case["id"]: judge_live(case["request"], replies[case["id"]]) for case in cases}
    again = {
        case["id"]: [judge_live(case["request"], replies[case["id"]])["score"] for _ in range(repeats)]
        for case in cases
        if case["id"] in repeat_ids
    }
    data = {
        "model": MODEL,
        "agent_model": writer.MODEL,
        "rubric": RUBRIC,
        "replies": replies,
        "runs": runs,
        "repeats": again,
    }
    RECORDED.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    return data


def recorded():
    return json.loads(RECORDED.read_text())


def passed(verdict):
    return verdict["score"] >= PASS_SCORE


def describe(verdict):
    words = [name for name in ("helpful", "polite", "correct") if verdict[name] == "yes"]
    said = ", ".join(words[:-1]) + " and " + words[-1] if len(words) > 1 else "".join(words)
    return f"{verdict['score']}/5" + (f", {said}" if said else "") + (": pass" if passed(verdict) else ": fail")
