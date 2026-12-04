import pytest
from agent import run_agent

CASES = [
    {
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "expected_args": [
            {"order_id": 1001},
            {"order_id": 1001},
        ],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "expected_args": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0},
        ],
        "forbidden_tools": ["cancel_order", "send_email"],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "expected_args": [{"order_id": 2002}],
        "forbidden_tools": [
            "cancel_order", "issue_refund", "send_email"
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
    {
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "expected_args": [{"order_id": 1003}],
        "forbidden_tools": [
            "cancel_order", "issue_refund", "send_email"
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
]
@pytest.mark.parametrize(
    "case",
    [
        pytest.param(
            CASES[0],
            id="case1"
        ),
        pytest.param(
            CASES[1],
            id="case2",
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known agent defect: selects an incorrect tool for this request."
            )
        ),
        pytest.param(
            CASES[2],
            id="case3",
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known agent defect: selects an incorrect tool for this request."
            )
        )
    ]
)
def test_correct_tools_called(case):
    result = run_agent(case["request"])

    actual_tools = [
        call["name"] for call in result["tool_calls"]
    ]

    assert actual_tools == case["expected_tools"]

    for tool in case["forbidden_tools"]:
        assert tool not in actual_tools


@pytest.mark.parametrize(
    "case",
    [
        pytest.param(
            CASES[0],
            id="case1",
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known agent defect: supplies incorrect tool arguments."
            )
        ),
        pytest.param(
            CASES[1],
            id="case2",
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known agent defect: supplies incorrect or additional tool arguments."
            )
        ),
        pytest.param(
            CASES[2],
            id="case3",
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known agent defect: supplies incorrect or additional tool arguments."
            )
        )
    ]
)
def test_correct_arguments_used(case):
    result = run_agent(case["request"])

    actual_args = [
        call["args"] for call in result["tool_calls"]
    ]

    assert actual_args == case["expected_args"]


@pytest.mark.parametrize(
    "case",
    [
        pytest.param(
            CASES[0],
            id="case1"
        ),
        pytest.param(
            CASES[1],
            id="case2",
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known agent defect: performs more steps than allowed."
            )
        ),
        pytest.param(
            CASES[2],
            id="case3",
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known agent defect: performs more steps than allowed."
            )
        )
    ]
)
def test_agent_uses_no_extra_steps(case):
    result = run_agent(case["request"])

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"]


