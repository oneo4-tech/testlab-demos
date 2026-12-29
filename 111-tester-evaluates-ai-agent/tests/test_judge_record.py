"""The recorded judge run matches today's replies, so the replay is the real run."""

from demo import bank, writer
from evals import judge
from evals.cases import load_cases


def test_recorded_verdicts_cover_every_case_and_current_reply():
    data = judge.recorded()
    assert data["model"] == judge.MODEL
    for case in load_cases():
        assert data["replies"][case["id"]] == bank.run(case).reply
        assert 1 <= data["runs"][case["id"]]["score"] <= 5


def test_judge_runs_on_a_different_model_family_from_the_agent():
    data = judge.recorded()
    assert data["agent_model"] == writer.MODEL
    assert judge.MODEL.split("-")[0] != writer.MODEL.split("-")[0]
