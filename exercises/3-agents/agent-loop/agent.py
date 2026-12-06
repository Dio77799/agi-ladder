"""Exercise 3-agents/agent-loop. Write the loop, then run:

    python scripts/check_exercise.py 3-agents/agent-loop

The checker plays the model with scripted replies, so you need no API key. Replies look like the Anthropic
Messages API, as plain dicts:

    {"stop_reason": "tool_use",
     "content": [{"type": "text", "text": "Let me look."},
                 {"type": "tool_use", "id": "t1", "name": "read_file", "input": {"path": "README.md"}}]}
"""

MAX_RESULT_CHARS = 10_000   # cut longer tool results so they do not flood the context


def run_agent(model, tools, task, max_turns=8):
    """Run the agent loop and return {"answer": str or None, "turns": int, "messages": list}.

    model:     a function that takes the message list and returns one reply dict (see above).
    tools:     a dict from tool name to a Python function. Call it as tools[name](**tool_input).
    task:      the first user message.
    max_turns: the most times you may call the model.

    1. Start with [{"role": "user", "content": task}].
    2. Call the model, append {"role": "assistant", "content": reply["content"]}.
    3. If stop_reason is not "tool_use", the answer is the text of the reply: return it.
    4. Otherwise run every tool_use block and append ONE user message with a list of results:
       {"type": "tool_result", "tool_use_id": <id>, "content": <text>, "is_error": <bool>}
       An unknown tool or a tool that raises becomes a result with is_error True. The loop never crashes.
       Cut any result longer than MAX_RESULT_CHARS and add a short note that it was cut, so the model knows.
    5. Stop after max_turns model calls with answer None.
    """
    raise NotImplementedError("TODO: write the agent loop")
