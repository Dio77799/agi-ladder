"""Check the structure of prompts, skills, levels and the awesome list. Exit 1 if something is wrong."""
from __future__ import annotations

import re
import sys

import common

SUSPICIOUS = [
    (re.compile(r"ignore (all |your |previous )+instructions", re.I), "asks to ignore instructions"),
    (re.compile(r"(\.ssh|id_rsa|\.env\b|api[_ ]?key|secret|token)", re.I), "mentions secrets"),
    (re.compile(r"curl[^\n|]*\|\s*(ba)?sh", re.I), "pipes a download into a shell"),
    (re.compile(r"[A-Za-z0-9+/]{120,}={0,2}"), "long encoded blob"),
    (re.compile(r"[​-‏‪-‮⁦-⁩]"), "hidden unicode characters"),
]


def main() -> int:
    errors: list[str] = []

    for p in common.prompts():
        where = f"prompts/{p['file']}"
        for key in ("title", "level", "tags", "summary"):
            if not p["_meta"].get(key):
                errors.append(f"{where}: missing `{key}` in front matter")
        if p["level"] not in common.LEVEL_NAMES:
            errors.append(f"{where}: level must be 1 to 5")
        elif not p["file"].startswith(f"{p['level']}-"):
            errors.append(f"{where}: file name must start with `{p['level']}-`")
        if not re.fullmatch(r"\d-[a-z0-9]+(-[a-z0-9]+)*\.md", p["file"]):
            errors.append(f"{where}: name it like `1-short-name.md`")
        for heading in ("Prompt", "Example"):
            if not common.section(p["_body"], heading):
                errors.append(f"{where}: missing `## {heading}` section")

    for s in common.skills():
        where = f"skills/{s['folder']}/SKILL.md"
        if s["name"] != s["folder"]:
            errors.append(f"{where}: `name` must match the folder name")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s["name"]) or len(s["name"]) > 64:
            errors.append(f"{where}: `name` must be lowercase letters, numbers and dashes, at most 64 characters")
        if not s["description"] or len(s["description"]) > 1024:
            errors.append(f"{where}: `description` is required, at most 1024 characters")
        if s["level"] not in common.LEVEL_NAMES:
            errors.append(f"{where}: add `metadata:` with `level:` 1 to 5")
        for pattern, reason in SUSPICIOUS:
            if pattern.search(s["content"]) and not _explained(s["content"], pattern):
                errors.append(f"{where}: {reason}; explain it in the skill or remove it")

    found = {lvl["number"] for lvl in common.levels()}
    for n in common.LEVEL_NAMES:
        if n not in found:
            errors.append(f"levels/: level {n} folder is missing")
    for lvl in common.levels():
        if not lvl["lessons"]:
            errors.append(f"{lvl['path']}: no lessons found (use `### 1.1 Title`)")

    if not common.awesome():
        errors.append("awesome/README.md: no entries found (use `- [Name](https://link): why`)")

    for e in errors:
        print("ERROR", e)
    print(f"validate: {len(errors)} problem(s)")
    return 1 if errors else 0


def _explained(text: str, pattern: re.Pattern) -> bool:
    """Allow safety rules that mention secrets to warn against them, such as `No reading of secrets`."""
    for match in pattern.finditer(text):
        line = text[text.rfind("\n", 0, match.start()) + 1: text.find("\n", match.end())]
        if not re.search(r"\b(no|never|not|do not|don't)\b", line, re.I):
            return False
    return True


if __name__ == "__main__":
    sys.exit(main())
