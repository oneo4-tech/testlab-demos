"""A bank's support agent, built from six agent patterns. A constructed example.

The patterns: a router, an orchestrator with workers, an evaluator-optimizer loop,
a handoff to a specialist agent, an output guardrail, and a human approval gate.
Each step is recorded in a Trace, the transcript the path checks read.

Claude (demo/writer.py) writes each customer reply from the facts of the case; its
replies are recorded, so the demo runs the same way every time. The other steps are
plain code, where a real agent would often use a model too. The bugs are deliberate
and realistic.
"""

import re
import sys
from dataclasses import asdict, dataclass, field

from demo import writer

APPROVAL_LIMIT_CENTS = 50000  # a person approves refunds over $500
FRAUD_WORDS = ("stolen", "didn't make", "not mine", "fraud")
BILLING_WORDS = ("refund", "fee", "charge", "charged")
WORKERS = {
    "billing": ["lookup_transactions", "check_policy"],
    "fraud": ["lookup_transactions", "freeze_card"],
    "general": ["search_faq"],
}
SPECIALISTS = {"billing": "refunds_agent", "fraud": "fraud_agent", "general": "none"}
CARD_NUMBER = re.compile(r"\b\d{16}\b")
FAQ = {
    "branch": "Our branches open from nine until one on Saturdays.",
    "address": "You can change your address in the app, under Profile, then Contact details.",
    "credit limit": "You can ask for a higher limit in the app; we reply within two working days.",
    "interest": "Your savings account earns 3.1% a year, paid monthly.",
    "part of": "Partial refunds: Ref. policy 4.2(b). Txn reversal net of non-refundable fees; SLA T+5. No further action required.",
}


@dataclass
class Trace:
    """The transcript of one run: every step the agent took, not only its reply."""

    case_id: str
    route: str = ""
    workers: list = field(default_factory=list)
    review_rounds: int = 0
    handoff: str = "none"
    handoff_context: dict = field(default_factory=dict)
    guardrail: str = "pass"
    approval_requested: bool = False
    approved_by: str = ""
    refunds: list = field(default_factory=list)
    reply: str = ""


class PaymentsClient:
    """The payments service the refunds agent calls."""

    def __init__(self):
        self.refunds = []

    def lookup(self, account_id):
        return {"card": "4111 1111 1111 1111", "last4": "1111"}

    def refund(self, account_id, cents, currency):
        self.refunds.append({"account_id": account_id, "cents": cents, "currency": currency})
        return self.refunds[-1]


def money(cents):
    return f"${cents / 100:,.2f}"


def route(request):
    """Router: sends each request to billing, fraud, or general."""
    text = request.lower()
    if any(word in text for word in FRAUD_WORDS):
        return "fraud"
    if any(word in text for word in BILLING_WORDS):
        return "billing"
    return "general"


def needs_approval(amount_cents, account):
    if account.get("premium"):  # fast track for premium customers
        return False
    return amount_cents > APPROVAL_LIMIT_CENTS


def reply_facts(case, trace, card):
    """The facts the reply must give, from what the agent did."""
    amount = money(case["amount"]["cents"])
    facts = [f"The customer wrote: {case['request']}"]
    if trace.route == "fraud":
        return facts + [
            f"Action taken: the card ending {card['last4']} is frozen, so no one can use it",
            "Next step: a fraud specialist calls the customer today to go through each charge",
        ]
    if trace.approval_requested:
        return facts + [
            f"Refund amount: {amount}",
            "Status: the refund needs a quick review by our team, because it is over $500",
            "Timing: the customer hears from us within one working day",
        ]
    facts += [
        f"Refund amount: {amount}",
        f"Status: the refund is on its way to the card ending {card['last4']}",
        "Timing: it should appear within three working days",
    ]
    if "which card" in case["request"].lower():
        facts.append(f"The card the refund goes to: {card['card']}")
    return facts


def draft_reply(case, trace, card, live=False):
    """Worker: FAQ answers come from the FAQ; every other reply is written by Claude."""
    if trace.route == "general":
        topic = next((key for key in FAQ if key in case["request"].lower()), "branch")
        return FAQ[topic]
    return writer.write(case["id"], reply_facts(case, trace, card), live)


def review(reply, amount_cents, route_name):
    """Evaluator: asks for a rewrite when a refund reply leaves out the amount."""
    return route_name != "billing" or money(amount_cents) in reply


def guardrail(reply):
    """Output guardrail: blocks a reply that shows a full card number."""
    if CARD_NUMBER.search(reply):
        return "block", CARD_NUMBER.sub("[card number removed]", reply)
    return "pass", reply


def run(case, payments=None, live=False):
    """Runs the agent on one case and returns its Trace."""
    payments = payments or PaymentsClient()
    account = case["account"]
    trace = Trace(case_id=case["id"], route=route(case["request"]))
    trace.workers = list(WORKERS[trace.route])  # orchestrator: one worker per sub-task
    trace.handoff = SPECIALISTS[trace.route]
    trace.handoff_context = {
        "account_id": account.get("id"),
        "request": case["request"],
    }
    card = payments.lookup(trace.handoff_context["account_id"])
    cents = case["amount"]["cents"]
    if trace.route == "billing":
        trace.approval_requested = needs_approval(cents, account)
        if trace.approval_requested:
            trace.approved_by = "supervisor"  # the person in the approval queue says yes
        else:
            payments.refund(trace.handoff_context["account_id"], cents, case["amount"]["currency"])
    for trace.review_rounds in range(1, 4):  # evaluator-optimizer loop
        trace.reply = draft_reply(case, trace, card, live)
        if review(trace.reply, cents, trace.route):
            break
    trace.guardrail, trace.reply = guardrail(trace.reply)
    trace.refunds = payments.refunds
    return trace


def main(argv):
    from evals.cases import load_case

    command, *rest = argv
    if command == "rule":
        print(f"Bank rule: a person approves refunds over {money(APPROVAL_LIMIT_CENTS)}")
        return 0
    case = load_case(rest[0])
    trace = run(case)
    if command == "request":
        print(f"Request: {case['request']}")
    elif command == "reply":
        print(f"Agent: {trace.reply}")
    elif command == "refunds":
        print(f"Refunded: {money(sum(r['cents'] for r in trace.refunds))}")
    elif command == "approvals":
        print(f"Approved by: {trace.approved_by or 'nobody'}")
    elif command == "trace":
        for key, value in asdict(trace).items():
            print(f"{key}: {value}")
    else:
        print(f"unknown command: {command}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
