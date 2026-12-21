"""Reference solution: a session budget that stops the run."""


def run_session(turns, budget_tokens, handoff_tokens=5000):
    if budget_tokens < 0:
        raise ValueError("budget_tokens must not be negative")
    if handoff_tokens < 0:
        raise ValueError("handoff_tokens must not be negative")

    context = handoff_tokens
    total = 0
    completed = 0
    stopped = False

    for cost in turns:
        if cost < 0:
            raise ValueError("turn costs must not be negative")
        next_context = context + cost
        if total + next_context > budget_tokens:
            stopped = True
            break
        total += next_context
        context = next_context
        completed += 1

    warned = budget_tokens > 0 and total >= 0.8 * budget_tokens
    warning = (
        f"Warning: {total} of {budget_tokens} tokens used "
        f"({total / budget_tokens:.0%} of the budget)."
        if warned
        else None
    )
    if stopped:
        handoff = (
            f"Handoff: completed {completed} turns; "
            f"total charged {total} tokens of a {budget_tokens} token budget; "
            f"final context {context} tokens. "
            "Start a new session from this handoff instead of continuing this one."
        )
    else:
        handoff = (
            f"Handoff: completed {completed} turns; "
            f"total charged {total} tokens of a {budget_tokens} token budget; "
            f"final context {context} tokens."
        )
    return {
        "completed_turns": completed,
        "total_tokens": total,
        "remaining_tokens": budget_tokens - total,
        "final_context_tokens": context,
        "stopped": stopped,
        "warned": warned,
        "warning": warning,
        "handoff": handoff,
    }
