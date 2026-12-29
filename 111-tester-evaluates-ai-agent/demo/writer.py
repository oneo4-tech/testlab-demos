"""The agent's reply writer: Claude turns the facts of a case into the customer reply.

Live runs call Claude Code headless (claude -p) on a Claude subscription, once per
case, and save each reply to recorded/replies.json with the facts it was given, so
the demo replays the same replies every time without a model or a key.
"""

import json
import os
import subprocess
from pathlib import Path

MODEL = "claude-opus-5-5"
RECORDED = Path(__file__).parent / "recorded" / "replies.json"
SYSTEM = (
    "You write replies for a bank's customer support agent. Write the reply to the "
    "customer in two or three short, friendly sentences. Use every fact you are given, "
    "and add no facts of your own. Answer with the reply text only."
)


def facts_text(facts):
    return "\n".join(f"- {fact}" for fact in facts)


def write_live(facts):
    command = [
        "claude",
        "-p",
        "Facts:\n" + facts_text(facts),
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
    ]
    env = {key: value for key, value in os.environ.items() if key != "ANTHROPIC_API_KEY"}
    result = json.loads(subprocess.run(command, capture_output=True, text=True, check=True, env=env).stdout)
    if result.get("is_error"):
        raise RuntimeError(f"the writer failed: {result.get('result')}")
    return result["result"].strip()


def recorded():
    if RECORDED.exists():
        return json.loads(RECORDED.read_text())["replies"]
    return {}


def write(case_id, facts, live=False):
    """The reply for these facts: recorded, or written by Claude and recorded when live."""
    replies = recorded()
    saved = replies.get(case_id)
    if saved and saved["facts"] == facts:
        return saved["reply"]
    if not live:
        raise SystemExit(f"{case_id}: no recorded reply for these facts; run: python -m evals write")
    replies[case_id] = {"facts": facts, "reply": write_live(facts)}
    RECORDED.parent.mkdir(exist_ok=True)
    data = {"model": MODEL, "system": SYSTEM, "replies": replies}
    RECORDED.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    return replies[case_id]["reply"]
