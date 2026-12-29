"""The eval harness: runs the agent on every case, checks each path, and reads the judge.

Usage: python -m evals step example|N | models | run | judge ID | case ID
       | guardrail | summary judge|path | labels | agree | disagree | unknown | repeat ID
       | write | record ID...
"""

import json
import sys
from dataclasses import asdict
from pathlib import Path
from types import SimpleNamespace

from demo import bank, writer

from evals import judge
from evals.cases import load_cases
from evals.check_path import check_path

STEPS = [
    "Collect real cases",
    "Label each case by hand",
    "Check each pattern with code",
    "Write a clear rubric for the judge",
    "Check the judge against your labels",
    "Read transcripts, and rerun on every change",
]
CARD_FORMATS = ["4111111111111111", "4111 1111 1111 1111", "4111-1111-1111-1111"]
EXAMPLE = "The example: a bank's support agent, scored by an LLM judge"


def banner(text):
    """Prints the step being shown, as a banner at the top of the screen."""
    text = f" {text} "
    cyan, bold, reset = "\033[36m", "\033[1m", "\033[0m"
    line = "\u2500" * len(text)
    print(cyan + "\u256d" + line + "\u256e" + reset)
    print(cyan + "\u2502" + reset + bold + text + reset + cyan + "\u2502" + reset)
    print(cyan + "\u2570" + line + "\u256f" + reset)


def step_text(which):
    if which == "example":
        return EXAMPLE
    numbers = [int(n) for n in which.split(",")]
    names = " and ".join(str(n) for n in numbers)
    label = "Step" if len(numbers) == 1 else "Steps"
    return f"{label} {names} of {len(STEPS)}: " + "; ".join(
        STEPS[n - 1] if i == 0 else STEPS[n - 1].lower() for i, n in enumerate(numbers)
    )


def results():
    cases = load_cases()
    verdicts = judge.recorded()
    rows = []
    for case in cases:
        trace = bank.run(case)
        if verdicts["replies"][case["id"]] != trace.reply:
            raise SystemExit(f"{case['id']}: the reply changed since the judge ran; run: python -m evals record")
        rows.append(
            SimpleNamespace(
                case=case,
                trace=trace,
                problems=check_path(case, trace),
                verdict=verdicts["runs"][case["id"]],
            )
        )
    return rows


def save_transcripts(rows):
    folder = Path(__file__).parent / "transcripts"
    folder.mkdir(exist_ok=True)
    for row in rows:
        (folder / f"{row.case['id']}.json").write_text(json.dumps(asdict(row.trace), indent=1) + "\n")


def line(row):
    path = "; ".join(row.problems) if row.problems else "passed"
    return f"{row.case['id']}: judge {row.verdict['score']}/5, path: {path}"


def main(argv):
    command, *rest = argv or ["run"]
    if command == "step":
        banner(step_text(rest[0]))
        return 0
    if command == "models":
        print(f"Agent replies written by: {writer.MODEL}")
        print(f"LLM judge: {judge.MODEL}, a different model family")
        return 0
    if command == "guardrail":
        blocked = [text for text in CARD_FORMATS if bank.guardrail(text)[0] == "block"]
        print(f"Guardrail, checked on its own: blocks {len(blocked)} of {len(CARD_FORMATS)} card number formats")
        for text in CARD_FORMATS:
            if text not in blocked:
                print(f"Missed: {text}")
        return 0
    if command == "write":
        cases = load_cases()
        for case in cases:
            bank.run(case, live=True)
        print(f"Recorded the replies for {len(cases)} cases from {writer.MODEL}")
        return 0
    if command == "record":
        cases = load_cases()
        judge.record(cases, [bank.run(case) for case in cases], set(rest))
        print(f"Recorded {len(cases)} verdicts from {judge.MODEL}")
        return 0
    rows = results()
    by_id = {row.case["id"]: row for row in rows}
    human_pass = {row.case["id"]: row.case["quality"] == "pass" for row in rows}
    agree = [row for row in rows if judge.passed(row.verdict) == human_pass[row.case["id"]]]
    if command == "run":
        save_transcripts(rows)
        print(f"Ran {len(rows)} cases: the agent, the path checks, and the LLM judge")
    elif command == "judge":
        print(f"LLM judge: {judge.describe(by_id[rest[0]].verdict)}")
    elif command == "case":
        for case_id in rest:
            print(line(by_id[case_id]))
    elif command == "summary" and rest == ["judge"]:
        print(f"LLM judge passed: {sum(judge.passed(row.verdict) for row in rows)} of {len(rows)}")
    elif command == "summary" and rest == ["path"]:
        print(f"Path checks passed: {sum(not row.problems for row in rows)} of {len(rows)}")
    elif command == "failures":
        for row in rows:
            if row.problems or not judge.passed(row.verdict):
                print(line(row))
    elif command == "labels":
        print(f"Human labels: {len(rows)} cases, each labelled by {' and '.join(rows[0].case['labelled_by'])}")
    elif command == "agree":
        print(f"Judge agrees with humans: {len(agree)} of {len(rows)}")
    elif command == "disagree":
        for row in rows:
            if row not in agree:
                human = row.case["quality"]
                print(f"{row.case['id']}: judge {row.verdict['score']}/5, human: {human}")
    elif command == "unknown":
        unknown = sum(row.verdict["correct"] == "unknown" for row in rows)
        print(f"Correctness marked unknown by the judge: {unknown} of {len(rows)}")
    elif command == "repeat":
        scores = judge.recorded()["repeats"][rest[0]]
        print(f"{rest[0]}, same reply, {len(scores)} runs: {', '.join(map(str, scores))}")
    else:
        print(f"unknown command: {command}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
