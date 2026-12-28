"""Checks for exercise 4-innovators/build-the-evaluator. Runs your evaluator on seven candidate functions.

Every candidate reaches your evaluator with the same name and the same wrapper source, in a new random order on
each run, so the only way to tell them apart is to call them.
"""
from __future__ import annotations

import random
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


def correct_by_hand(text):
    """Also correct, written without a regular expression."""
    rest, total, last = text.strip(), 0, -1
    if not rest:
        raise ValueError("empty")
    while rest:
        digits = len(rest) - len(rest.lstrip("0123456789"))
        if digits == 0 or len(rest) == digits:
            raise ValueError(f"not a duration: {text!r}")
        unit = "hms".find(rest[digits])
        if unit <= last:
            raise ValueError(f"not a duration: {text!r}")
        total += int(rest[:digits]) * (3600, 60, 1)[unit]
        rest, last = rest[digits + 1:], unit
    return total


def wrap(impl):
    """Hide which candidate this is: same name and same source for all of them."""
    def parse_duration(text):
        return impl(text)
    return parse_duration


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
    candidates = {"correct": correct, "correct_by_hand": correct_by_hand, "crasher": crasher,
                  "memorizer": memorizer, "drops_seconds": drops_seconds, "lenient": lenient, "any_order": any_order}

    def evaluate(name):
        got = mod.score(wrap(candidates[name]))
        if name in ("correct", "correct_by_hand"):
            if got != 1.0:
                return f"a correct parse_duration scored {got}; one of your expected values is wrong"
        elif name == "crasher":
            if got != 0.0:
                return f"a function that always crashes scored {got}; count a crash as a wrong answer"
        elif not isinstance(got, (int, float)) or not 0.0 <= got < 1.0:
            return f"it scored {got}, the same as a correct one; {hints[name]}"

    hints = {
        "memorizer": "add valid cases the spec examples do not show",
        "drops_seconds": "add a case that uses all three units",
        "lenient": 'add inputs that must raise ValueError, such as "abc"',
        "any_order": 'add a case like "1m1h"',
    }
    # Only the hint needs to survive a timeout. Keep learner-defined values in the worker.
    failures = {}
    order = list(candidates)
    random.shuffle(order)
    for name in order:
        failures[name] = common.test_hint(
            name, lambda name=name: evaluate(name), common.TEST_SECONDS,
            f"crashed with TimeoutError: score() was still running after {common.TEST_SECONDS} seconds",
        )

    def stable():
        fn = wrap(drops_seconds)
        if mod.score(fn) != mod.score(fn):
            return "two runs gave different scores; an evaluator must be repeatable"

    def report(message, hint):
        results.append(common.result(message, hint))

    report("two different correct functions score 1.0", failures["correct"] or failures["correct_by_hand"])
    report("a crashing function scores 0.0 and the evaluator keeps going", failures["crasher"])
    report("catches a function that memorized the examples", failures["memorizer"])
    report("catches the bug with hours, minutes and seconds together", failures["drops_seconds"])
    report("catches a function that accepts bad input", failures["lenient"])
    report("catches units in the wrong order", failures["any_order"])
    attempt(results, "gives the same score twice", stable)
    return results
