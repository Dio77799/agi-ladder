"""Checks for exercise 3-agents/agent-loop. A scripted fake model drives the loop: offline, no API key."""
from __future__ import annotations

import copy
import re
from pathlib import Path

import common
from common import attempt


RESULT_LIMIT = 10_000   # the checker's own limit, whatever the student module says
CUT_NOTE = re.compile(r"cut|truncat|omitted|more characters|shortened", re.I)


class ScriptedModel:
    """Plays the model: returns scripted replies and records what it was sent. Stops runaway loops at 50 calls."""

    def __init__(self, replies):
        self.replies, self.calls, self.seen = list(replies), 0, []

    def __call__(self, messages):
        self.calls += 1
        if self.calls > 50:
            raise RuntimeError("the model was called more than 50 times: does your loop respect max_turns?")
        self.seen.append(copy.deepcopy(messages))
        if not self.replies:
            return use("again", "read_file", {"path": "README.md"})
        reply = self.replies.pop(0)
        return reply(messages) if callable(reply) else reply


def use(id_, name, args, *more):
    blocks = [{"type": "text", "text": "Let me check."}, {"type": "tool_use", "id": id_, "name": name, "input": args}]
    for extra in more:
        blocks.append({"type": "tool_use", "id": extra[0], "name": extra[1], "input": extra[2]})
    return {"stop_reason": "tool_use", "content": blocks}


def done(text):
    return {"stop_reason": "end_turn", "content": [{"type": "text", "text": text}]}


def last_results(model):
    """The tool results the loop sent on the latest call."""
    last = model.seen[-1][-1]
    return last["content"] if last.get("role") == "user" and isinstance(last.get("content"), list) else None


def check(folder: Path) -> list[tuple[bool, str]]:
    path = folder / "agent.py"
    if not path.is_file():
        return [(False, "agent.py not found")]
    try:
        mod = common.load_module(path, "agent")
    except Exception as exc:
        return [(False, f"agent.py does not load: {type(exc).__name__}: {exc}")]
    files = {"README.md": "# Demo\n## Setup\n1. Install Python\n2. Run make\n"}

    def read_file(path):
        if path not in files:
            raise FileNotFoundError(path)
        return files[path]

    results: list[tuple[bool, str]] = []

    def happy_path():
        model = ScriptedModel([use("t1", "read_file", {"path": "README.md"}), done("Install Python, then run make.")])
        out = mod.run_agent(model, {"read_file": read_file}, "List the setup steps.")
        if out.get("answer") != "Install Python, then run make.":
            return f"expected the final text as the answer, got {out.get('answer')!r}"
        if out.get("turns") != 2:
            return f"two model calls should give turns 2, got {out.get('turns')}"
        sent = last_results(model)
        if not sent or sent[0].get("tool_use_id") != "t1" or "Run make" not in str(sent[0].get("content")):
            return "the second call should end with a user message holding the tool_result for t1"
        if sent[0].get("is_error") is not False:
            return "a tool that worked should send is_error False"
        roles = [m["role"] for m in out.get("messages", [])]
        if roles != ["user", "assistant", "user", "assistant"]:
            return f"messages should alternate user, assistant, user, assistant; got {roles}"

    def tool_error():
        model = ScriptedModel([use("t1", "read_file", {"path": "SETUP.md"}), done("No setup file.")])
        mod.run_agent(model, {"read_file": read_file}, "Read SETUP.md.")
        sent = last_results(model)
        if not sent or sent[0].get("is_error") is not True or "SETUP.md" not in str(sent[0].get("content")):
            return "a tool that raises should send is_error True with the error message, and the loop goes on"

    def unknown_tool():
        model = ScriptedModel([use("t1", "delete_everything", {}), done("I cannot do that.")])
        out = mod.run_agent(model, {"read_file": read_file}, "Clean up.")
        sent = last_results(model)
        if not sent or sent[0].get("is_error") is not True or out.get("answer") != "I cannot do that.":
            return "a tool that does not exist should come back as is_error True, never run, never crash"

    def two_tools_one_message():
        model = ScriptedModel([use("a", "read_file", {"path": "README.md"}, ("b", "read_file", {"path": "x.md"})),
                               done("Done.")])
        mod.run_agent(model, {"read_file": read_file}, "Read both.")
        sent = last_results(model)
        ids = [r.get("tool_use_id") for r in sent or []]
        if ids != ["a", "b"]:
            return f"two tool_use blocks need two results in ONE user message, in order; got ids {ids}"

    def respects_max_turns():
        model = ScriptedModel([])   # never stops asking for tools
        out = mod.run_agent(model, {"read_file": read_file}, "Loop forever.", max_turns=3)
        if model.calls != 3 or out.get("answer") is not None or out.get("turns") != 3:
            return f"with max_turns 3, call the model 3 times and return answer None; model calls: {model.calls}"

    def cuts_long_output():
        model = ScriptedModel([use("t1", "dump", {}), done("ok")])
        mod.run_agent(model, {"dump": lambda: "x" * 50_000}, "Dump it.")
        sent = last_results(model)
        text = str(sent[0].get("content")) if sent else ""
        if not sent or len(text) > RESULT_LIMIT + 200:   # fixed limit: your MAX_RESULT_CHARS cannot raise it
            return (f"a 50,000 character result reached the model with {len(text)} characters; "
                    f"cut it to {RESULT_LIMIT:,} or fewer")
        if not CUT_NOTE.search(text):
            return "the result was cut silently; add a short note such as \"[cut: 40000 more characters]\""

    attempt(results, "reads a file and returns the final answer", happy_path)
    attempt(results, "a failing tool becomes is_error True", tool_error)
    attempt(results, "an unknown tool is refused, not run", unknown_tool)
    attempt(results, "two tool calls get two results in one message", two_tools_one_message)
    attempt(results, "stops at max_turns", respects_max_turns)
    attempt(results, "cuts long tool results and says so", cuts_long_output)
    return results
