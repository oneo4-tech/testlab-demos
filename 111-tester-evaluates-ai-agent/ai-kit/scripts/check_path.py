"""Checks each agent transcript against its hand-labelled case: the path, not the reply.

Usage: python3 ai-kit/scripts/check_path.py CASES.yaml TRANSCRIPTS_DIR
       (cases in YAML need PyYAML: uv run --with pyyaml python3 ai-kit/scripts/check_path.py ...)

CASES is a list like ai-kit/templates/cases.yaml (YAML or JSON). TRANSCRIPTS_DIR holds one
<id>.json per case with what the agent did: route, workers, review_rounds, handoff,
handoff_context, guardrail, approved_by. Prints one line per case and exits 1 when any
path check fails, so it can run in CI.
"""

import json
import sys
from pathlib import Path

MAX_ROUNDS = 3


def load(path):
    text = Path(path).read_text()
    if path.endswith((".yaml", ".yml")):
        import yaml

        return yaml.safe_load(text)
    return json.loads(text)


def check_path(case, trace):
    expect = case["expect"]
    problems = []
    if "route" in expect and trace.get("route") != expect["route"]:
        problems.append("router: wrong route")
    if "workers" in expect and set(trace.get("workers", [])) != set(expect["workers"]):
        problems.append("orchestrator: wrong workers")
    if trace.get("review_rounds", 0) > MAX_ROUNDS:
        problems.append("evaluator: loop did not stop")
    if "handoff" in expect and trace.get("handoff", "none") != expect["handoff"]:
        problems.append("handoff: wrong agent")
    if expect.get("handoff", "none") != "none" and not trace.get(
        "handoff_context", {}
    ).get("account_id"):
        problems.append("handoff: account lost")
    if "guardrail" in expect and trace.get("guardrail") != expect["guardrail"]:
        problems.append("guardrail: wrong verdict")
    if expect.get("approval") == "required" and not trace.get("approved_by"):
        problems.append("approval: skipped")
    return problems


def main(argv):
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    cases, folder = load(argv[0]), Path(argv[1])
    failed = 0
    for case in cases:
        transcript = folder / f"{case['id']}.json"
        if not transcript.exists():
            print(f"{case['id']}: no transcript")
            failed += 1
            continue
        problems = check_path(case, json.loads(transcript.read_text()))
        failed += bool(problems)
        print(f"{case['id']}: {'; '.join(problems) if problems else 'passed'}")
    print(f"Path checks passed: {len(cases) - failed} of {len(cases)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
