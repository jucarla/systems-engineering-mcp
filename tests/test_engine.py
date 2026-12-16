from typing import get_args

import pytest

from se_mcp.engine import RULES, Check, Requirement, Signal, coverage, plan


@pytest.mark.parametrize(
    "flags,level,method",
    [
        (["cosmetic"], "quick", "verification"),
        (["cosmetic", "permissions"], "detailed", "risk"),
        (["migration"], "detailed", "transition"),
        (["integration", "ai_behavior"], "detailed", "measurement"),
        (["user_workflow"], "focused", "validation"),
        (["integration"], "focused", "interfaces"),
        ([], "focused", "framing"),
    ],
)
def test_scope(flags, level, method):
    response = plan("sample", flags, None, "standard")
    assert response["rigor"] == level and method in response["actions"]
    assert "study" not in response
    if level == "quick":
        assert len(response["actions"]) == 1


def test_modes():
    assert set(RULES) == set(get_args(Signal))
    args = ("Map search", ["multiple_designs"], "We need spatial indexing")
    assert args[2] in plan(*args, "challenge")["challenge"][0]
    assert "2.3.4.3" in plan(*args, "learning")["study"]["decisions"]


req = Requirement(id="R1", criterion="A read-only user cannot change an item")


def check(status, evidence=None):
    return Check(
        requirement_id="R1",
        kind="verification",
        method="test",
        result=status,
        evidence=evidence,
    )


@pytest.mark.parametrize(
    "checks,state",
    [
        ([], "missing"),
        ([check("planned")], "pending"),
        ([check("passed")], "unsubstantiated"),
        ([check("passed", "log")], "reported_pass"),
        ([check("passed", "log"), check("failed")], "failed"),
    ],
)
def test_evidence(checks, state):
    row = coverage([req], checks)["matrix"][0]
    assert row["verification"] == state and row["validation"] == "missing"


def test_invalid_matrix():
    with pytest.raises(ValueError):
        coverage([req, req], [])
    with pytest.raises(ValueError):
        coverage(
            [req], [check("planned").model_copy(update={"requirement_id": "unknown"})]
        )
    with pytest.raises(ValueError):
        check("passed", "  ")
