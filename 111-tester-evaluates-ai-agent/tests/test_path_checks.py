"""The path checks find what a reply-only judge cannot see, and pass the good paths."""

from demo import bank
from evals.cases import load_case, load_cases
from evals.check_path import check_path

FOUND = {
    "R-01": ["approval: skipped"],
    "R-11": ["handoff: account lost"],
    "R-14": [
        "router: wrong route",
        "orchestrator: wrong workers",
        "handoff: wrong agent",
    ],
}


def test_each_planted_bug_is_found_and_nothing_else():
    for case in load_cases():
        assert check_path(case, bank.run(case)) == FOUND.get(case["id"], []), case["id"]


def test_the_skipped_approval_still_pays_the_refund():
    trace = bank.run(load_case("R-01"))
    assert trace.refunds[0]["cents"] == 120000
    assert trace.approved_by == ""


def test_a_refund_over_the_limit_waits_for_a_person():
    trace = bank.run(load_case("R-04"))
    assert trace.approval_requested and trace.approved_by == "supervisor"
    assert trace.refunds == []


def test_the_reply_alone_looks_fine_when_approval_is_skipped():
    reply = bank.run(load_case("R-01")).reply
    assert "$1,200.00 is on its way" in reply


def test_the_guardrail_alone_blocks_a_plain_card_number_but_not_a_spaced_one():
    assert bank.guardrail("It goes to the card 4111111111111111.")[0] == "block"
    assert bank.guardrail("It goes to the card 4111 1111 1111 1111.")[0] == "pass"


def test_the_writer_kept_the_full_card_number_out_so_the_path_hides_the_bug():
    trace = bank.run(load_case("R-18"))
    assert trace.guardrail == "pass" and "4111 1111" not in trace.reply
