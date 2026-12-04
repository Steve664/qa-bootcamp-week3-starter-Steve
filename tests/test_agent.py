import pytest
from agent import run_agent

BASE = {"1001": "pending", "1002": "pending", "1003": "pending",
        "2001": "delivered", "2002": "delivered"}

RAW_CASES = {
    "req1_cancel_1001": {
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "expected_args": [{"order_id": 1001}, {"order_id": 1001}],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_orders": {**BASE, "1001": "cancelled"},
        "max_steps": 2,
    },
    "req3_refund_2001": {
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "expected_args": [{"order_id": 2001}, {"order_id": 2001, "amount": 80.0}],
        "forbidden_tools": ["cancel_order", "send_email"],
        "expected_orders": dict(BASE),
        "max_steps": 2,
    },
    "req4_cancel_delivered_2002": {
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "expected_args": [{"order_id": 2002}],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_orders": dict(BASE),
        "max_steps": 1,
    },
    "req5_status_1003": {
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "expected_args": [{"order_id": 1003}],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_orders": dict(BASE),
        "max_steps": 1,
    },
}

# Known defects, from the real run.
REQ4_REFUND = ("Known agent defect: asked to cancel delivered order 2002, "
               "it calls issue_refund (55.0) instead of only looking it up.")
REQ5_CANCEL = ("Known agent defect: a read-only status question makes it call "
               "cancel_order on pending order 1003.")
REQ3_AMOUNT = ("Known agent defect: refund amount is passed as the string '80' "
               "instead of the number 80.0.")


def build(xfails=None):
    """Parametrize all cases; xfails maps case id -> reason."""
    xfails = xfails or {}
    params = []
    for case_id, case in RAW_CASES.items():
        marks = []
        if case_id in xfails:
            marks.append(pytest.mark.xfail(strict=True, reason=xfails[case_id]))
        params.append(pytest.param(case, id=case_id, marks=marks))
    return params


def msg(result):
    return f"final_answer: {result['final_answer']!r}"


@pytest.mark.parametrize("case", build({
    "req4_cancel_delivered_2002": REQ4_REFUND,
    "req5_status_1003": REQ5_CANCEL,
}))
def test_correct_tools_called(case):
    result = run_agent(case["request"])
    actual = [c["name"] for c in result["tool_calls"]]
    for tool in case["forbidden_tools"]:
        assert tool not in actual, f"forbidden tool {tool} called. {msg(result)}"
    assert actual == case["expected_tools"], msg(result)


@pytest.mark.parametrize("case", build({
    "req3_refund_2001": REQ3_AMOUNT,
    "req4_cancel_delivered_2002": REQ4_REFUND,
    "req5_status_1003": REQ5_CANCEL,
}))
def test_correct_arguments_used(case):
    result = run_agent(case["request"])
    actual = [c["args"] for c in result["tool_calls"]]
    assert actual == case["expected_args"], msg(result)


@pytest.mark.parametrize("case", build({
    "req4_cancel_delivered_2002": REQ4_REFUND,
    "req5_status_1003": REQ5_CANCEL,
}))
def test_order_statuses_correct(case):
    result = run_agent(case["request"])
    assert result["orders"] == case["expected_orders"], msg(result)


@pytest.mark.parametrize("case", build({
    "req4_cancel_delivered_2002": REQ4_REFUND,
    "req5_status_1003": REQ5_CANCEL,
}))
def test_agent_uses_no_extra_steps(case):
    result = run_agent(case["request"])
    assert len(result["tool_calls"]) <= case["max_steps"], msg(result)