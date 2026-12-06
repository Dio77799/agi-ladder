"""Checks for exercise 1-chatbots/prompt-anatomy. Reads prompt.md; no model is called."""
from __future__ import annotations

import re
from pathlib import Path

PARTS = ("Role", "Context", "Task", "Format", "Example")
VAGUE = re.compile(r"\b(something|stuff|things?|good|nice|short|long|better|professional|etc)\b", re.I)
NEGATIVE = re.compile(r"\b(do not|don't|never|avoid)\b", re.I)


def sections(text: str) -> dict[str, str]:
    out, current = {}, None
    for line in text.replace("\r\n", "\n").splitlines():
        heading = re.match(r"^##\s+(.+?)\s*$", line)
        if heading:
            current = heading.group(1).strip().title()
            out[current] = ""
        elif current and not line.strip().startswith("TODO"):   # a TODO line does not count as content
            out[current] += line + "\n"
    return {k: v.strip() for k, v in out.items()}


def check(folder: Path) -> list[tuple[bool, str]]:
    path = folder / "prompt.md"
    if not path.is_file():
        return [(False, "prompt.md not found")]
    text = path.read_text(encoding="utf-8")
    parts = sections(text)
    results = []

    missing = [p for p in PARTS if not parts.get(p)]
    results.append((not missing, "all five parts are filled" if not missing
                    else f"fill these parts: {', '.join(missing)}"))
    results.append(("TODO" not in text, "no TODO left" if "TODO" not in text
                    else "replace every TODO line with your own text"))

    role = parts.get("Role", "")
    results.append((role.lower().startswith("you are") and len(role.split()) >= 5,
                    "role starts with \"You are\" and says what kind of expert"
                    if role.lower().startswith("you are") and len(role.split()) >= 5
                    else "start the role with \"You are\" and name the expert (5 words or more)"))

    words = len(parts.get("Context", "").split())
    results.append((words >= 20,
                    f"context has {words} words" if words >= 20
                    else f"context has {words} words; say who reads it and what they know (20 or more)"))

    vague = sorted({m.group(0).lower() for p in ("Task", "Format") for m in VAGUE.finditer(parts.get(p, ""))})
    has_task = bool(parts.get("Task"))
    if not has_task:
        results.append((False, "write the task: what exactly should the model do?"))
    else:
        results.append((not vague, "task and format use checkable words" if not vague
                        else f"replace vague words in task or format: {', '.join(vague)}"))

    fmt = parts.get("Format", "")
    has_number = bool(re.search(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten)\b", fmt, re.I))
    results.append((has_number, "format has a number you can check" if has_number
                    else "give the format a number: words, paragraphs, bullets or lines"))

    example = re.search(r"<example>\s*(\S.*?)\s*</example>", parts.get("Example", ""), re.S)
    results.append((bool(example), "example is inside <example> tags" if example
                    else "add at least one example between <example> and </example>"))

    body = "\n".join(parts.get(p, "") for p in ("Role", "Context", "Task", "Format"))
    sentences = [s for s in re.split(r"[.!?\n]+", body) if s.strip()]
    negative = sum(bool(NEGATIVE.search(s)) for s in sentences)
    positive = len(sentences) - negative
    if not sentences:
        results.append((False, "write the role, context, task and format first"))
    else:
        results.append((positive > negative, f"{positive} sentences say what to do, {negative} say what not to do"
                        if positive > negative else "rewrite \"do not\" lines as what you want instead"))
    return results
