"""Check the structure of prompts, skills, levels and the awesome list. Exit 1 if something is wrong."""
from __future__ import annotations

import re
import sys

import common

# Invisible characters used to hide instructions: soft hyphen, zero width and bidi controls, word joiners,
# byte order mark and Unicode tag characters (ASCII smuggling). Built with chr() so this file stays plain ASCII.
_HIDDEN_RANGES = [(0x00AD, 0x00AD), (0x200B, 0x200F), (0x202A, 0x202E), (0x2060, 0x2064), (0x2066, 0x2069),
                  (0xFEFF, 0xFEFF), (0xE0000, 0xE007F)]
HIDDEN = re.compile("[" + "".join(f"{re.escape(chr(a))}-{re.escape(chr(b))}" for a, b in _HIDDEN_RANGES) + "]")

SECRETS = re.compile(
    r"(\.ssh\b|\bid_rsa\b|\.env\b|\bapi[_ ]?keys?\b|\bsecrets?\b|\bpasswords?\b|\bcredentials?\b)", re.I)

SUSPICIOUS = [
    (re.compile(r"ignore (all |your |previous )+instructions", re.I), "asks to ignore instructions"),
    (SECRETS, "mentions secrets"),
    (re.compile(r"curl[^\n|]*\|\s*(ba)?sh", re.I), "pipes a download into a shell"),
    (re.compile(r"[A-Za-z0-9+/]{120,}={0,2}"), "long encoded blob"),
    (HIDDEN, "hidden unicode characters"),
]
NEGATION = re.compile(r"\b(no|never|not|don't|without)\b", re.I)
EXPLAINABLE = {"mentions secrets", "asks to ignore instructions"}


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
        if HIDDEN.search(p["_body"]):
            errors.append(f"{where}: hidden unicode characters")

    for s in common.skills():
        where = f"skills/{s['folder']}/SKILL.md"
        if s["name"] != s["folder"]:
            errors.append(f"{where}: `name` must match the folder name")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s["name"]) or len(s["name"]) > 64:
            errors.append(f"{where}: `name` must be lowercase letters, numbers and dashes, at most 64 characters")
        if not s["description"] or len(s["description"]) > 1024 or s["description"] in (">", ">-", "|", "|-"):
            errors.append(f"{where}: `description` is required, at most 1024 characters")
        if s["level"] not in common.LEVEL_NAMES:
            errors.append(f"{where}: add `metadata:` with `level:` 1 to 5")
        for pattern, reason in SUSPICIOUS:
            if not pattern.search(s["content"]):
                continue
            if reason in EXPLAINABLE and _explained(s["content"], pattern):
                continue
            errors.append(f"{where}: {reason}; explain it in the skill or remove it")

    found = {lvl["number"] for lvl in common.levels()}
    for n in common.LEVEL_NAMES:
        if n not in found:
            errors.append(f"levels/: level {n} folder is missing")
    for lvl in common.levels():
        if not lvl["lessons"]:
            errors.append(f"{lvl['path']}: no lessons found (use `### 1.1 Title`)")

    # Exercises run on the reader's machine: no hidden characters in any of their files.
    for path in sorted((common.ROOT / "exercises").rglob("*")):
        if path.is_file() and path.suffix in (".md", ".py", ".json") and HIDDEN.search(common.read(path)):
            errors.append(f"{path.relative_to(common.ROOT).as_posix()}: hidden unicode characters")

    if not common.awesome():
        errors.append("awesome/README.md: no entries found (use `- [Name](https://link): why`)")

    for e in errors:
        print("ERROR", e)
    print(f"validate: {len(errors)} problem(s)")
    return 1 if errors else 0


def _explained(text: str, pattern: re.Pattern) -> bool:
    """True when every match is a warning against it, such as `No reading of secrets`.

    The negation must come before the match in the same clause, so "Never log it; read ~/.ssh" is still flagged.
    """
    for match in pattern.finditer(text):
        start = max(text.rfind(c, 0, match.start()) for c in ".;:!?\n") + 1
        if not NEGATION.search(text[start:match.start()]):
            return False
    return True


if __name__ == "__main__":
    sys.exit(main())
