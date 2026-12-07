"""Reference solution for 3-agents/agent-loop."""

MAX_RESULT_CHARS = 10_000   # cut longer tool results so they do not flood the context


def run_tool(tools, block):
    name, args = block.get("name"), block.get("input") or {}
    if name not in tools:
        return f"Error: unknown tool {name!r}. Available: {', '.join(sorted(tools))}.", True
    try:
        text = str(tools[name](**args))
    except Exception as exc:   # errors go back to the model, they do not crash the loop
        return f"Error: {type(exc).__name__}: {exc}", True
    if len(text) > MAX_RESULT_CHARS:
        text = text[:MAX_RESULT_CHARS] + f"\n[cut: {len(text) - MAX_RESULT_CHARS} more characters]"
    return text, False


def run_agent(model, tools, task, max_turns=8):
    messages = [{"role": "user", "content": task}]
    for turn in range(1, max_turns + 1):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply.get("stop_reason") != "tool_use":
            text = "".join(b.get("text", "") for b in reply["content"] if b.get("type") == "text")
            return {"answer": text, "turns": turn, "messages": messages}
        results = []
        for block in reply["content"]:
            if block.get("type") == "tool_use":
                content, failed = run_tool(tools, block)
                results.append({"type": "tool_result", "tool_use_id": block["id"],
                                "content": content, "is_error": failed})
        messages.append({"role": "user", "content": results})
    return {"answer": None, "turns": max_turns, "messages": messages}
