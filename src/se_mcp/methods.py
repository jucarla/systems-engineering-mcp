"""Original practice cards. References use the printed INCOSE SE Handbook, 5th edition."""

from typing import NamedTuple


class Card(NamedTuple):
    section: str
    principle: str
    question: str
    deliverable: str
    example: str


CARDS = {
    "tailoring": Card(
        "4.1",
        "Spend effort where uncertainty or failure cost changes a decision.",
        "What is the cheapest observation that could change your plan?",
        "Name the risk and the smallest proportionate check.",
        "A copy edit may need one visual check. A one-line permission change needs negative cases.",
    ),
    "framing": Card(
        "2.3.5.1",
        "Separate the user problem from the proposed mechanism.",
        "What outcome would still matter if the proposed implementation disappeared?",
        "State the current failure, desired outcome and a way to disprove the hypothesis.",
        "The goal is finding a nested document reliably. Replacing the index is one possible solution.",
    ),
    "needs": Card(
        "2.3.5.2",
        "Stakeholders can have different definitions of success.",
        "Who uses, administers or supports this workflow, and whose needs conflict?",
        "Identify an actor, a real task and the decision owner for any conflict.",
        "A user wants one-click setup while an administrator needs control over writes.",
    ),
    "requirements": Card(
        "2.3.5.3",
        "Make each expected behavior observable.",
        "Under what condition should the system produce which measurable result?",
        "Give each behavior an ID. Include a boundary case and a pass criterion.",
        "R1. When a read-only user edits an item, the original item remains unchanged.",
    ),
    "decisions": Card(
        "2.3.4.3",
        "Compare credible alternatives with the same criteria.",
        "Which observation would make the simplest alternative preferable?",
        "Compare the current approach and one alternative on impact, cost and reversibility. Mark unknowns.",
        "Benchmark deeper retrieval with the present index before migrating stored knowledge.",
    ),
    "interfaces": Card(
        "3.2.4",
        "Check the contract from both sides of each boundary.",
        "What if the peer runs an older version or finishes a request whose acknowledgement is lost?",
        "Name both owners, payload, failure semantics and mixed-version behavior.",
        "After a timeout, check whether the destination already accepted the upload before retrying.",
    ),
    "risk": Card(
        "2.3.4.4",
        "Tie uncertainty to a consequence and an action.",
        "What would be difficult to undo, who would notice first, and how?",
        "Name a failure, an observable early signal, mitigation and a recovery owner.",
        "A migration can preserve row counts while losing links. Compare representative linked records.",
    ),
    "verification": Card(
        "2.3.5.9",
        "Check the implementation against a stated requirement.",
        "Which repeatable check could fail if this requirement were broken?",
        "Pair each requirement with a test or inspection, expected result and actual evidence.",
        "Verify the connection status switches to failed after a fresh unsuccessful login.",
    ),
    "validation": Card(
        "2.3.5.11",
        "Evaluate whether the intended user can achieve the goal in context.",
        "What user task could still fail with every automated test green?",
        "Specify the actor, environment, outcome and observation. Keep unobserved outcomes open.",
        "Watch a user diagnose and recover a disconnected integration without help.",
    ),
    "measurement": Card(
        "2.3.4.7",
        "Choose a measure that can change a product decision.",
        "Compared with which baseline and cohort would you keep or undo this change?",
        "Define a measure, baseline, observation window, guardrail and action threshold.",
        "Compare successful retrieval on the same labeled questions, with a latency guardrail.",
    ),
    "transition": Card(
        "2.3.5.10",
        "Deployment changes the environment in stages.",
        "Can the old client complete the workflow during rollout and recovery?",
        "Describe rollout order, stop signal and recovery path, including persisted state.",
        "Shadow the old lookup before switching reads. Retain a tested fallback until validation.",
    ),
}
