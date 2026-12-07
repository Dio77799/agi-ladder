---
title: Write the agent loop
order: 2
lesson: "3.1"
summary: Write the tool use loop from lesson 3.1 and test it against a scripted model, offline and without an API key.
---

# Exercise 4 · Write the agent loop

Lessons: [3.1 Tool use](../../../levels/3-agents/README.md#31-tool-use) and
[3.6 Context engineering](../../../levels/3-agents/README.md#36-context-engineering-what-goes-in-the-window).

## The situation

The model never runs anything itself. Your loop does: it sends messages, runs the tools the model asks for and
sends the results back. Most agent bugs live here, not in the model.

## Your task

Write `run_agent` in [`agent.py`](agent.py). The docstring has the five rules. In short: run every tool the model
asks for, send all results back in one message, turn errors into `is_error: true` instead of crashing, cut long
results to 10,000 characters with a note that says so, and stop after `max_turns`.

## Check it

```bash
python scripts/check_exercise.py 3-agents/agent-loop
```

The checker plays the model with scripted replies in the same shape as the
[Anthropic Messages API](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview). It tries six runs: a
normal one, a tool that fails, a tool that does not exist, two tools in one reply, a model that never stops and a
tool that returns 50,000 characters.

When it passes, swap the fake for a real client: the lesson 3.1 example sends the same messages.
Stuck? Compare with the [reference solution](../../solutions/3-agents/agent-loop/agent.py) after you try.
