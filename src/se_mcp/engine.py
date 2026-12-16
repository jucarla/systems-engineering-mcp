from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, StringConstraints

from .methods import CARDS

Text = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)
]
Mode = Literal["standard", "learning", "challenge"]
Signal = Literal[
    "cosmetic",
    "unclear_need",
    "integration",
    "permissions",
    "migration",
    "ai_behavior",
    "hard_to_reverse",
    "multiple_designs",
    "user_workflow",
]
RULES = {
    "cosmetic": [],
    "unclear_need": ["framing", "needs"],
    "integration": ["interfaces", "risk"],
    "permissions": ["needs", "risk", "interfaces"],
    "migration": ["decisions", "interfaces", "transition", "risk"],
    "ai_behavior": ["framing", "measurement", "risk"],
    "hard_to_reverse": ["risk", "decisions", "transition"],
    "multiple_designs": ["decisions"],
    "user_workflow": ["needs"],
}
HIGH = {"permissions", "migration", "hard_to_reverse"}


def plan(task, signals, hypothesis, mode):
    flags = set(signals)
    if flags == {"cosmetic"}:
        level, methods = "quick", ["verification"]
        stop = "Inspect the changed UI in context. Stop if appearance is correct and behavior is unchanged."
    else:
        level = (
            "detailed"
            if flags & HIGH or {"integration", "ai_behavior"} <= flags
            else "focused"
        )
        methods = [m for flag, names in RULES.items() if flag in flags for m in names]
        if not flags or not hypothesis:
            methods.insert(0, "framing")
        methods = list(
            dict.fromkeys(methods + ["requirements", "verification", "validation"])
        )
        stop = (
            "Identify a recovery path and unresolved risks before rollout. "
            if level == "detailed"
            else ""
        )
        stop += "Resolve only decisions that affect implementation. Report verification and pending validation separately."
    result = {
        "task": task,
        "hypothesis": hypothesis,
        "mode": mode,
        "rigor": level,
        "basis": sorted(flags) or ["unknown scope, default to focused"],
        "actions": {m: CARDS[m].deliverable for m in methods},
        "stop_when": stop,
    }
    if mode == "learning":
        result["study"] = {
            m: f"INCOSE §{CARDS[m].section} — {CARDS[m].principle}"
            for m in ["tailoring", *methods]
        }
        result["exercise"] = CARDS[methods[0]].question
    if mode == "challenge":
        result["challenge"] = [
            f"What evidence would disprove '{hypothesis}'?"
            if hypothesis
            else "Which assumption drives the proposed solution?",
            CARDS[methods[0]].question,
            "State the strongest case for keeping the current behavior and what evidence would settle it.",
        ]
    return result


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Requirement(Strict):
    id: Text
    criterion: Text


class Check(Strict):
    requirement_id: Text
    kind: Literal["verification", "validation"]
    method: Text
    result: Literal["planned", "passed", "failed"] = "planned"
    evidence: Text | None = None


def coverage(requirements, checks):
    ids = [r.id for r in requirements]
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("Provide at least one requirement and unique IDs.")
    if unknown := {c.requirement_id for c in checks} - set(ids):
        raise ValueError(f"Unknown requirement IDs: {sorted(unknown)}")
    rows = []
    for req in requirements:
        row = req.model_dump()
        for kind in ("verification", "validation"):
            group = [c for c in checks if c.requirement_id == req.id and c.kind == kind]
            if not group:
                state = "missing"
            elif any(c.result == "failed" for c in group):
                state = "failed"
            elif any(c.result == "planned" for c in group):
                state = "pending"
            elif any(not c.evidence for c in group):
                state = "unsubstantiated"
            else:
                state = "reported_pass"
            row[kind] = state
        rows.append(row)
    return {
        "matrix": rows,
        "gaps": [
            f"{r['id']} {k}: {r[k]}"
            for r in rows
            for k in ("verification", "validation")
            if r[k] != "reported_pass"
        ],
        "scope": "Caller-reported evidence only. No tests executed or evidence independently validated.",
    }
