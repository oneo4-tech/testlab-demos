"""Loads the hand-labelled cases."""

from pathlib import Path

import yaml

CASES = Path(__file__).with_name("cases.yaml")


def load_cases(path=CASES):
    return yaml.safe_load(Path(path).read_text())


def load_case(case_id, path=CASES):
    return next(case for case in load_cases(path) if case["id"] == case_id)
