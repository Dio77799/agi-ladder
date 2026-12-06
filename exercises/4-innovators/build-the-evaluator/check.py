"""Checks for exercise 4-innovators/build-the-evaluator. Runs your evaluator on six candidate functions."""
from __future__ import annotations

import re
from pathlib import Path

import common
from common import attempt

PATTERN = re.compile(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?")


def correct(text):
    match = PATTERN.fullmatch(text.strip())
    if not match or not any(match.groups()):
        raise ValueError(f"not a duration: {text!r}")
    h, m, s = (int(g or 0) for g in match.groups())
    return h * 3600 + m * 60 + s


def memorizer(text):
    """Cheats: it only knows the four examples in the spec."""
    known = {"1h30m": 5400, "45s": 45, "2h": 7200, "10m5s": 605}
    if text not in known:
        raise ValueError(text)
    return known[text]


def drops_seconds(text):
    """Bug: with hours, minutes and seconds together, it forgets the seconds."""
    value = correct(text)
    match = PATTERN.fullmatch(text.strip())
    return value - int(match.group(3)) if all(match.groups()) else value


def lenient(text):
    """Bug: returns 0 for bad input instead of refusing it."""
    try:
        return correct(text)
    except ValueError:
        return 0


def any_order(text):
    """Bug: accepts units in any order and repeated, such as "1m1h"."""
    parts = re.findall(r"(\d+)([hms])", text.strip())
    if not parts or "".join(n + u for n, u in parts) != text.strip():
        raise ValueError(text)
    return sum(int(n) * {"h": 3600, "m": 60, "s": 1}[u] for n, u in parts)


def crasher(text):
    """Bug: crashes on every input with something that is not ValueError."""
    raise TypeError("boom")


def check(folder: Path) -> list[tuple[bool, str]]:
    path = folder / "evaluator.py"
    if not path.is_file():
        return [(False, "evaluator.py not found")]
    try:
        mod = common.load_module(path, "evaluator")
    except Exception as exc:
        return [(False, f"evaluator.py does not load: {type(exc).__name__}: {exc}")]
    results: list[tuple[bool, str]] = []

    def fair():
        got = mod.score(correct)
        if got != 1.0:
            return f"a correct parse_duration scored {got}; one of your expected values is wrong"

    def survives_crash():
        got = mod.score(crasher)
        if got != 0.0:
            return f"a function that always crashes scored {got}; count a crash as a wrong answer"

    def catches(candidate, hint):
        def test():
            got = mod.score(candidate)
            if not 0.0 <= got < 1.0:
                return f"it scored {got}, the same as a correct one; {hint}"
        return test

    def stable():
        if mod.score(drops_seconds) != mod.score(drops_seconds):
            return "two runs gave different scores; an evaluator must be repeatable"

    attempt(results, "a correct function scores 1.0", fair)
    attempt(results, "a crashing function scores 0.0 and the evaluator keeps going", survives_crash)
    attempt(results, "catches a function that memorized the examples",
            catches(memorizer, "add valid cases the spec examples do not show"))
    attempt(results, "catches the bug with hours, minutes and seconds together",
            catches(drops_seconds, "add a case that uses all three units"))
    attempt(results, "catches a function that accepts bad input",
            catches(lenient, "add inputs that must raise ValueError, such as \"abc\""))
    attempt(results, "catches units in the wrong order", catches(any_order, "add a case like \"1m1h\""))
    attempt(results, "gives the same score twice", stable)
    return results
