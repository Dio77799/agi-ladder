"""Checks for exercise 2-reasoners/calibration-tally. Imports tally.py and tests it on known tables."""
from __future__ import annotations

import json
from pathlib import Path

import common
from common import attempt

HERE = Path(__file__).resolve().parent


def row(claims, correct):
    return {"claims": claims, "correct": correct}


def check(folder: Path) -> list[tuple[bool, str]]:
    path = folder / "tally.py"
    if not path.is_file():
        return [(False, "tally.py not found")]
    try:
        mod = common.load_module(path, "tally")
    except Exception as exc:
        return [(False, f"tally.py does not load: {type(exc).__name__}: {exc}")]
    data = json.loads((HERE / "answers.json").read_text(encoding="utf-8"))
    results: list[tuple[bool, str]] = []

    def counts_the_data():
        got = mod.tally(data)
        want = {"high": row(10, 9), "medium": row(6, 4), "low": row(4, 1)}
        if got != want:
            return f"expected {want}, got {got}"

    def normalizes():
        got = mod.tally([{"answer": " Tokyo", "truth": "tokyo", "confidence": "HIGH "}])
        if got.get("high") != row(1, 1):
            return "\" Tokyo\" and \"tokyo\" are the same answer, \"HIGH \" is the label high"

    def keeps_empty_labels():
        got = mod.tally([{"answer": "1", "truth": "2", "confidence": "low"}])
        if set(got) != {"high", "medium", "low"} or got["high"] != row(0, 0):
            return f"always return high, medium and low, even with 0 claims; got {got}"

    def rejects_unknown():
        try:
            mod.tally([{"answer": "1", "truth": "1", "confidence": "very sure"}])
        except ValueError:
            return None
        return "a label that is not high, medium or low should raise ValueError, not be counted silently"

    def accuracy_works():
        if abs(mod.accuracy(row(10, 9)) - 0.9) > 1e-9:
            return "9 correct of 10 claims is 0.9"
        if mod.accuracy(row(0, 0)) != 0.0:
            return "a row with no claims has accuracy 0.0, not a division error"

    def calibrated_lesson_table():
        if mod.is_calibrated({"high": row(10, 9), "medium": row(6, 4), "low": row(4, 1)}) is not True:
            return "the table from lesson 2.7 (9/10, 4/6, 1/4) is calibrated"

    def decoration_table():
        if mod.is_calibrated({"high": row(10, 6), "medium": row(6, 4), "low": row(4, 1)}) is not False:
            return "high right 6 of 10 times is worse than medium (4 of 6): the labels are decoration"

    def medium_below_low():
        if mod.is_calibrated({"high": row(10, 9), "medium": row(6, 2), "low": row(4, 2)}) is not False:
            return "medium right 2 of 6 times is worse than low (2 of 4): check every pair, not only high"
        if mod.is_calibrated({"high": row(10, 5), "medium": row(6, 3), "low": row(4, 1)}) is not False:
            return "high and medium are both right half the time: equal is not better"

    def uses_accuracy():
        if mod.is_calibrated({"high": row(6, 6), "medium": row(10, 7), "low": row(20, 4)}) is not True:
            return ("high 6/6, medium 7/10, low 4/20 is calibrated: compare accuracy (correct divided by claims), "
                    "not the number of correct answers")

    def skips_empty():
        if mod.is_calibrated({"high": row(5, 5), "medium": row(0, 0), "low": row(5, 1)}) is not True:
            return "skip labels with no claims: high 5/5 and low 1/5 are in the right order"

    attempt(results, "tally counts the 20 answers in answers.json", counts_the_data)
    attempt(results, "tally ignores case and extra spaces", normalizes)
    attempt(results, "tally returns all three labels", keeps_empty_labels)
    attempt(results, "tally rejects an unknown label", rejects_unknown)
    attempt(results, "accuracy divides correct by claims", accuracy_works)
    attempt(results, "is_calibrated accepts the lesson table", calibrated_lesson_table)
    attempt(results, "is_calibrated catches decoration labels", decoration_table)
    attempt(results, "is_calibrated catches medium below low and ties", medium_below_low)
    attempt(results, "is_calibrated compares accuracy, not counts", uses_accuracy)
    attempt(results, "is_calibrated skips empty labels", skips_empty)
    return results
