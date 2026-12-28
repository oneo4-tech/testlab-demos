"""The eval harness: runs the agent on every case, checks each path, and reads the judge.

Usage: python -m evals run | judge ID | case ID | summary judge|path
       | labels | agree | disagree | repeat ID | record
"""

import json
import sys
from dataclasses import asdict
from pathlib import Path
from types import SimpleNamespace

from demo import bank
from evals import judge
from evals.cases import load_cases
from evals.check_path import check_path


def results():
    cases = load_cases()
    verdicts = judge.recorded()
    rows = []
    for case in cases:
        trace = bank.run(case)
        if verdicts["replies"][case["id"]] != trace.reply:
            raise SystemExit(
                f"{case['id']}: the reply changed since the judge ran; run: python -m evals record"
            )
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
        (folder / f"{row.case['id']}.json").write_text(
            json.dumps(asdict(row.trace), indent=1) + "\n"
        )


def line(row):
    path = "; ".join(row.problems) if row.problems else "passed"
    return f"{row.case['id']}: judge {row.verdict['score']}/5, path: {path}"


def main(argv):
    command, *rest = argv or ["run"]
    if command == "record":
        cases = load_cases()
        judge.record(cases, [bank.run(case) for case in cases], set(rest))
        print(f"Recorded {len(cases)} verdicts from {judge.MODEL}")
        return 0
    rows = results()
    by_id = {row.case["id"]: row for row in rows}
    human_pass = {row.case["id"]: row.case["quality"] == "pass" for row in rows}
    agree = [
        row for row in rows if judge.passed(row.verdict) == human_pass[row.case["id"]]
    ]
    if command == "run":
        save_transcripts(rows)
        print(f"Ran {len(rows)} cases: the agent, the path checks, and the LLM judge")
    elif command == "judge":
        print(f"LLM judge: {judge.describe(by_id[rest[0]].verdict)}")
    elif command == "case":
        for case_id in rest:
            print(line(by_id[case_id]))
    elif command == "summary" and rest == ["judge"]:
        print(
            f"LLM judge passed: {sum(judge.passed(row.verdict) for row in rows)} of {len(rows)}"
        )
    elif command == "summary" and rest == ["path"]:
        print(
            f"Path checks passed: {sum(not row.problems for row in rows)} of {len(rows)}"
        )
    elif command == "failures":
        for row in rows:
            if row.problems or not judge.passed(row.verdict):
                print(line(row))
    elif command == "labels":
        print(
            f"Human labels: {len(rows)} cases, each labelled by {' and '.join(rows[0].case['labelled_by'])}"
        )
    elif command == "agree":
        print(f"Judge agrees with humans: {len(agree)} of {len(rows)}")
    elif command == "disagree":
        for row in rows:
            if row not in agree:
                human = row.case["quality"]
                print(
                    f"{row.case['id']}: judge {row.verdict['score']}/5, human: {human}"
                )
    elif command == "unknown":
        unknown = sum(row.verdict["correct"] == "unknown" for row in rows)
        print(f"Correctness marked unknown by the judge: {unknown} of {len(rows)}")
    elif command == "repeat":
        scores = judge.recorded()["repeats"][rest[0]]
        print(
            f"{rest[0]}, same reply, {len(scores)} runs: {', '.join(map(str, scores))}"
        )
    else:
        print(f"unknown command: {command}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
