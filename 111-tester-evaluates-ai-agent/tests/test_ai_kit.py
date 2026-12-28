"""The kit's checker flags the same paths as the demo's checks, from saved transcripts."""

import json
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

from demo import bank
from evals.cases import CASES, load_cases

ROOT = Path(__file__).parents[1]


def test_kit_checker_flags_the_skipped_approval(tmp_path):
    for case in load_cases():
        (tmp_path / f"{case['id']}.json").write_text(json.dumps(asdict(bank.run(case))))
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "ai-kit/scripts/check_path.py"),
            str(CASES),
            str(tmp_path),
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert "R-01: approval: skipped" in result.stdout
    assert "R-11: handoff: account lost" in result.stdout
    assert "Path checks passed: 16 of 20" in result.stdout


def test_kit_template_has_every_pattern_field():
    import yaml

    case = yaml.safe_load((ROOT / "ai-kit/templates/cases.yaml").read_text())[0]
    assert {"route", "workers", "handoff", "guardrail", "approval"} <= set(
        case["expect"]
    )
    assert {"labelled_by", "quality"} <= set(case)
