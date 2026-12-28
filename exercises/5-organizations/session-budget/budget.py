"""A session budget that stops the run (lesson 5.8).

Complete run_session. Each turn adds its cost to the context, and the
whole context is charged again on that turn, so a long session pays
roughly the square of its length. Warn once 80% of the budget is used.
Stop before the turn that would take the total charged tokens over the
budget, and leave a handoff.
"""


def run_session(turns, budget_tokens, handoff_tokens=5000):
    """Run turns until the budget would break.

    turns: token cost added to the context on each turn.
    budget_tokens: maximum total charged tokens for the session.
    handoff_tokens: context inherited from the previous session.

    Return a dict with completed_turns, total_tokens, remaining_tokens,
    final_context_tokens, stopped, warned, warning, and handoff.
    warned is True once total_tokens reaches 80% of budget_tokens, and
    warning is then a short message (None before that). Raise ValueError
    for negative inputs.
    """
    raise NotImplementedError("complete run_session")


def main():
    result = run_session([8000, 12000, 20000, 30000], budget_tokens=50000)
    print(result)


if __name__ == "__main__":
    main()
