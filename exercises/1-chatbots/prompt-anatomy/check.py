"""Checks for exercise 1-chatbots/prompt-anatomy. Reads prompt.md; no model is called.

These are checks of form, not of taste: they catch an empty, vague or padded prompt, and leave the wording to you.
"""
from __future__ import annotations

import re
from pathlib import Path

PARTS = ("Role", "Context", "Task", "Format", "Example")
VAGUE = re.compile(r"\b(something|stuff|things?|good|nice|great|amazing|awesome|fine|whatever|short|long|better|"
                   r"professional|etc|maybe)\b", re.I)
NEGATIVE = re.compile(r"\b(do not|don't|never|avoid)\b", re.I)
TODO = re.compile(r"\btodo\b", re.I)
NUMBER = r"(?:[1-9]\d*|one|two|three|four|five|six|seven|eight|nine|ten|twelve|twenty|fifty|hundred)"
UNIT = r"(?:words?|sentences?|paragraphs?|bullets?|bullet points?|lines?|items?|points?|characters?|sections?|" \
       r"examples?|questions?|steps?|rows?|columns?|options?|tweets?|slides?)"
MEASURE = re.compile(rf"\b{NUMBER}\s+(?:\w+\s+){{0,2}}{UNIT}\b", re.I)   # "120 words", "three short paragraphs"


def sections(text: str) -> dict[str, str]:
    out, current = {}, None
    for line in text.replace("\r\n", "\n").splitlines():
        heading = re.match(r"^##\s+(.+?)\s*$", line)
        if heading:
            current = heading.group(1).strip().title()
            out[current] = ""
        elif current and not TODO.match(line.strip()):   # a TODO line does not count as content
            out[current] += line + "\n"
    return {k: v.strip() for k, v in out.items()}


def real_words(text: str) -> set[str]:
    """Different words of three letters or more: repeating one word does not make a longer text."""
    return {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z']{2,}", text)}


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
    todo = bool(TODO.search(text))
    results.append((not todo, "no TODO left" if not todo else "replace every TODO (in any case) with your own text"))

    role = parts.get("Role", "")
    role_words = real_words(role[7:]) if role.lower().startswith("you are") else set()
    ok = len(role_words) >= 3
    results.append((ok, "role starts with \"You are\" and says what kind of expert" if ok
                    else "start the role with \"You are\" and name the expert in three or more real words"))

    context = parts.get("Context", "")
    distinct = len(real_words(context))
    ok = len(context.split()) >= 20 and distinct >= 12
    results.append((ok, f"context has {len(context.split())} words, {distinct} different ones" if ok
                    else f"context has {distinct} different words; say who reads it and what they already know "
                         "(20 words or more, 12 or more different)"))

    task = parts.get("Task", "")
    # "three short paragraphs" or "120 words long" is measured, so words inside a measure do not count as vague.
    plain = " ".join(parts.get(p, "") for p in ("Task", "Format"))
    plain = re.sub(r"\b(words?|lines?|paragraphs?)\s+long\b", r"\1", plain, flags=re.I)
    plain = MEASURE.sub(" ", plain)
    vague = sorted({m.group(0).lower() for m in VAGUE.finditer(plain)})
    if len(real_words(task)) < 5:
        results.append((False, "write the task in a full sentence: what exactly should the model do?"))
    else:
        results.append((not vague, "task and format use checkable words" if not vague
                        else f"replace vague words in task or format: {', '.join(vague)}"))

    measure = MEASURE.search(parts.get("Format", ""))
    results.append((bool(measure), f"format has a measure you can check: \"{measure.group(0)}\"" if measure
                    else "give the format a number with its unit, such as \"120 words\" or \"three bullets\""))

    example = re.search(r"<example>\s*(\S.*?)\s*</example>", parts.get("Example", ""), re.S)
    ok = bool(example) and len(real_words(example.group(1))) >= 5 and not TODO.search(example.group(1))
    results.append((ok, "example is inside <example> tags" if ok
                    else "add one real example of five words or more between <example> and </example>"))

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
