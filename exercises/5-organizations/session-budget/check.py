"""Checks for exercise 5-organizations/session-budget: offline, no API key."""
from __future__ import annotations

import random
import re
from pathlib import Path

import common
from common import attempt


def expected(turns, budget_tokens, handoff_tokens):
    """The checker's own reference run, whatever the student module says."""
    context = handoff_tokens
    total = 0
    completed = 0
    stopped = False
    for cost in turns:
        next_context = context + cost
        if total + next_context > budget_tokens:
            stopped = True
            break
        total += next_context
        context = next_context
        completed += 1
    return {
        "completed_turns": completed,
        "total_tokens": total,
        "remaining_tokens": budget_tokens - total,
        "final_context_tokens": context,
        "stopped": stopped,
        "warned": budget_tokens > 0 and total >= 0.8 * budget_tokens,
    }


def check(folder: Path) -> list[tuple[bool, str]]:
    path = folder / "budget.py"
    if not path.is_file():
        return [(False, "budget.py not found")]
    try:
        mod = common.load_module(path, "budget")
    except Exception as exc:
        return [(False, f"budget.py does not load: {type(exc).__name__}: {exc}")]
    run = mod.run_session

    def fits():
        result = run([1000, 2000, 3000], budget_tokens=30000)
        assert result["completed_turns"] == 3, result
        assert result["total_tokens"] == 25000, result
        assert result["remaining_tokens"] == 5000, result
        assert result["final_context_tokens"] == 11000, result
        assert result["stopped"] is False, result

    def stops_before_breaking():
        result = run([1000, 2000, 3000], budget_tokens=20000)
        assert result["completed_turns"] == 2, result
        assert result["total_tokens"] == 14000, result
        assert result["stopped"] is True, result
        assert re.search(r"\b2\s+turns?\b", result["handoff"]), result["handoff"]

    def warns_at_eighty_percent():
        result = run([6000, 4000], budget_tokens=20000, handoff_tokens=0)
        assert result["total_tokens"] == 16000, result
        assert result["warned"] is True, result
        assert result["warning"] and "80%" in result["warning"], result
        quiet = run([1000], budget_tokens=20000)
        assert quiet["warned"] is False, quiet
        assert quiet["warning"] is None, quiet

    def empty_and_zero():
        result = run([], budget_tokens=10000)
        assert result["completed_turns"] == 0, result
        assert result["total_tokens"] == 0, result
        assert result["stopped"] is False, result
        assert result["warned"] is False, result
        result = run([1000], budget_tokens=0, handoff_tokens=0)
        assert result["completed_turns"] == 0, result
        assert result["stopped"] is True, result

    def negatives_raise():
        for call in (
            lambda: run([1000], budget_tokens=-1),
            lambda: run([1000], budget_tokens=10000, handoff_tokens=-1),
            lambda: run([-1000], budget_tokens=10000),
        ):
            try:
                call()
            except ValueError:
                continue
            raise AssertionError("negative input did not raise ValueError")

    def random_budgets_match_reference():
        rng = random.Random(20261221)
        for _ in range(25):
            turns = [rng.randrange(0, 9001, 500) for _ in range(rng.randrange(0, 7))]
            budget = rng.randrange(0, 60001, 1000)
            handoff = rng.randrange(0, 10001, 500)
            result = run(turns, budget_tokens=budget, handoff_tokens=handoff)
            want = expected(turns, budget, handoff)
            for key, value in want.items():
                assert result[key] == value, (turns, budget, handoff, key, result, want)
            assert (result["warning"] is None) == (not result["warned"]), result
            pattern = rf"\b{want['completed_turns']}\s+turns?\b"
            assert re.search(pattern, result["handoff"]), result["handoff"]

    return [
        attempt("all turns fit and the context is re-charged", fits),
        attempt("stops before breaking the budget, handoff says the turns", stops_before_breaking),
        attempt("warns at 80% of the budget, quiet below it", warns_at_eighty_percent),
        attempt("empty turns and a zero budget", empty_and_zero),
        attempt("negative inputs raise ValueError", negatives_raise),
        attempt("random budgets match the reference run", random_budgets_match_reference),
    ]
