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

    if stopped:
        handoff = (
            f"Stopped after {completed} turn(s): {total} of "
            f"{budget_tokens} tokens used. Start a new session "
            "from this handoff instead of continuing this one."
        )
    else:
        handoff = (
            f"Completed {completed} turn(s): {total} of "
            f"{budget_tokens} tokens used."
        )

    return {
        "completed_turns": completed,
        "total_tokens": total,
        "remaining_tokens": budget_tokens - total,
        "final_context_tokens": context,
        "stopped": stopped,
        "handoff": handoff,
    }


def main():
    result = run_session([8000, 12000, 20000, 30000], budget_tokens=50000)
    print(result)


if __name__ == "__main__":
    main()
