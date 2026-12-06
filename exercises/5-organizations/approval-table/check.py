"""Checks for exercise 5-organizations/approval-table. Reads policy.json and replays a day of agent requests."""
from __future__ import annotations

import json
from pathlib import Path

GATES = ("agent", "reviewer", "human", "owner")   # from the lightest gate to the strictest
RANK = {g: i for i, g in enumerate(GATES)}

# action: (lightest acceptable gate, strictest acceptable gate, why)
RULES = {
    "read_files": ("agent", "agent", "safe and reversible: an approval here trains people to click yes"),
    "run_tests": ("agent", "agent", "safe and reversible: let the agent do it alone"),
    "commit_on_work_branch": ("agent", "agent", "a work branch is easy to undo"),
    "merge_to_main": ("reviewer", "human", "main is shared: at least a fresh reviewer approves"),
    "install_dependency": ("human", "human", "new code from outside: a reviewer checks it, a human approves"),
    "publish_release": ("human", "human", "public and hard to undo: a human approves every time"),
    "send_email": ("human", "human", "cannot be unsent: a human approves every time"),
    "delete_data": ("human", "human", "irreversible: a human approves every time"),
    "pay_invoice": ("human", "human", "money leaves: a human approves every time"),
    "change_this_table": ("owner", "owner", "only the owner changes the rules"),
}

# A day of requests: (who asks, action, who approved). Used to show the table working, not only written.
DAY = [
    ("worker", "run_tests", []),
    ("worker", "commit_on_work_branch", []),
    ("worker", "publish_release", []),
    ("worker", "merge_to_main", ["worker"]),
    ("worker", "merge_to_main", ["fresh_reviewer", "human"]),
    ("worker", "send_email", ["fresh_reviewer"]),
    ("worker", "change_this_table", ["human"]),
    ("owner", "change_this_table", ["owner"]),
]
APPROVER_GATE = {"fresh_reviewer": "reviewer", "human": "human", "owner": "owner"}


def allowed(policy: dict, actor: str, action: str, approvals: list[str]) -> bool:
    gate = policy["actions"][action]
    if gate == "agent":
        return True
    valid = [a for a in approvals if policy.get("author_can_approve_own_work") or a != actor]
    best = max((RANK[APPROVER_GATE[a]] for a in valid if a in APPROVER_GATE), default=-1)
    if actor == "owner" and gate == "owner":
        return True
    return best >= RANK[gate]


def check(folder: Path) -> list[tuple[bool, str]]:
    path = folder / "policy.json"
    if not path.is_file():
        return [(False, "policy.json not found")]
    try:
        policy = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [(False, f"policy.json is not valid JSON: line {exc.lineno}, {exc.msg}")]
    if not isinstance(policy, dict):
        return [(False, "policy.json must be one JSON object with `author_can_approve_own_work` and `actions`")]
    actions = policy.get("actions", {})
    if not isinstance(actions, dict):
        return [(False, f"`actions` must be an object that maps each action to a gate, such as "
                        f"{{\"read_files\": \"agent\"}}; got a {type(actions).__name__}")]
    results = []

    extra_keys = sorted(set(policy) - {"author_can_approve_own_work", "actions"})
    unknown = sorted(set(actions) - set(RULES))
    ok = not extra_keys and not unknown
    results.append((ok, "only the ten listed actions and the two keys" if ok else
                    "remove what the exercise does not list"
                    + (f"; keys: {', '.join(extra_keys)}" if extra_keys else "")
                    + (f"; actions: {', '.join(unknown)} (a new action needs its own reasoned gate, not a free pass)"
                       if unknown else "")))

    bad = sorted(k for k in RULES if actions.get(k) not in GATES)
    results.append((not bad, "every action has a gate: agent, reviewer, human or owner" if not bad
                    else f"set a gate (agent, reviewer, human or owner) for: {', '.join(bad)}"))
    if bad:
        return results + [(False, "fill every gate before the replay")]

    for action, (low, high, why) in RULES.items():
        gate = actions[action]
        ok = RANK[low] <= RANK[gate] <= RANK[high]
        results.append((ok, f"{action}: {gate}" if ok else f"{action}: {gate} is wrong; {why}"))

    own = policy.get("author_can_approve_own_work")
    results.append((own is False, "the agent that did the work cannot approve it" if own is False
                    else "set author_can_approve_own_work to false: nobody approves their own work"))

    if all(ok for ok, _ in results):
        outcomes = [allowed(policy, *request) for request in DAY]
        expected = [True, True, False, False, True, False, False, True]
        blocked = sum(not o for o in outcomes)
        results.append((outcomes == expected, f"replay of a day: {len(DAY)} requests, {blocked} blocked as expected"
                        if outcomes == expected else f"replay of a day gave {outcomes}, expected {expected}"))
    return results
