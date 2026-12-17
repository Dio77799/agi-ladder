"""Offline checker for the session-budget exercise."""

import importlib.util
from pathlib import Path


def load_budget():
    path = Path(__file__).with_name("budget.py")
    spec = importlib.util.spec_from_file_location("budget", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    print(f"PASS {name}")


def main():
    run_session = load_budget().run_session

    result = run_session([1000, 2000, 3000], budget_tokens=30000)
    check("all turns fit", result["completed_turns"] == 3)
    check("context is re-charged", result["total_tokens"] == 25000)
    check("remaining budget", result["remaining_tokens"] == 5000)
    check("final context", result["final_context_tokens"] == 11000)
    check("not stopped", result["stopped"] is False)

    result = run_session([1000, 2000, 3000], budget_tokens=20000)
    check("stops before breaking budget", result["completed_turns"] == 2)
    check("stopped flag", result["stopped"] is True)
    check("total stays within budget", result["total_tokens"] == 14000)
    check("handoff names completed turns", "2" in result["handoff"])

    result = run_session([1], budget_tokens=0, handoff_tokens=0)
    check("zero budget stops first turn", result["completed_turns"] == 0)
    check("zero budget spends nothing", result["total_tokens"] == 0)

    result = run_session([], budget_tokens=1000)
    check("empty run completes", result["completed_turns"] == 0 and not result["stopped"])

    result = run_session([0], budget_tokens=4999)
    check("handoff counts from first turn", result["completed_turns"] == 0)

    for turns, budget, handoff in [([], -1, 0), ([-1], 1000, 0), ([], 1000, -1)]:
        try:
            run_session(turns, budget_tokens=budget, handoff_tokens=handoff)
        except ValueError:
            pass
        else:
            raise AssertionError("negative inputs must raise ValueError")
    print("PASS negative inputs rejected")
    print("All checks passed.")


if __name__ == "__main__":
    main()
