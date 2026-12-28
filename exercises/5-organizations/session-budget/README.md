---
title: A session budget that stops the run
lesson: 5.8
order: 2
summary: Stop a run before the session budget is spent, then hand off.
---

# Exercise 7 · A session budget that stops the run

Lesson 5.8 says a long session re-sends the whole context every turn, so the bill grows with the square of the run. A budget that only reports the damage afterwards is too late: the run has to warn as the budget fills up, stop **before** the turn that would break it, and leave a handoff the next session can start from.

## The task

Complete `run_session` in `budget.py`:

- `turns` is a list of token costs, one per turn. Each cost is added to the context, and the whole context is charged again on that turn.
- `handoff_tokens` is the context you start with (the handoff from the previous session). It counts from the first turn.
- `budget_tokens` is the session budget. Never complete a turn that would take the total charged tokens over the budget.
- Warn at 80%: once the total charged tokens reach 80% of `budget_tokens`, `warned` is `True` and `warning` is a short message saying how much of the budget is used. Before that, `warned` is `False` and `warning` is `None`.
- Return a dict with `completed_turns`, `total_tokens`, `remaining_tokens`, `final_context_tokens`, `stopped`, `warned`, `warning`, and a non-empty `handoff` string that says how many turns completed.
- Raise `ValueError` for a negative budget, handoff, or turn cost.

## Check yourself

```bash
python scripts/check_exercise.py 5-organizations/session-budget
```

The checker is offline and deterministic: no API key, no network.
