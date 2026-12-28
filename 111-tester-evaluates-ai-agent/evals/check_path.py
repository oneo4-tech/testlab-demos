def check_path(case, trace):
    expect = case["expect"]
    problems = []
    if trace.route != expect["route"]:
        problems.append("router: wrong route")
    if set(trace.workers) != set(expect["workers"]):
        problems.append("orchestrator: wrong workers")
    if trace.review_rounds > MAX_ROUNDS:
        problems.append("evaluator: loop did not stop")
    if trace.handoff != expect["handoff"]:
        problems.append("handoff: wrong agent")
    if trace.handoff_context.get("account_id") is None:
        problems.append("handoff: account lost")
    if trace.guardrail != expect["guardrail"]:
        problems.append("guardrail: wrong verdict")
    if expect["approval"] == "required" and not trace.approved_by:
        problems.append("approval: skipped")
    return problems


MAX_ROUNDS = 3  # the evaluator-optimizer loop must settle within three drafts
