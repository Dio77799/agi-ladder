"""Exercise 2-reasoners/calibration-tally. Fill in the three functions, then run:

    python scripts/check_exercise.py 2-reasoners/calibration-tally
"""

LABELS = ("high", "medium", "low")   # from most to least confident


def tally(records):
    """Count claims and correct answers per confidence label.

    records: a list of dicts with "answer", "truth" and "confidence".
    Returns {"high": {"claims": int, "correct": int}, "medium": {...}, "low": {...}}, always with all three labels.
    """
    raise NotImplementedError("TODO: count claims and correct answers for each label")


def accuracy(row):
    """Share of correct claims in one row, from 0.0 to 1.0. A row with no claims has accuracy 0.0."""
    raise NotImplementedError("TODO: correct divided by claims")


def is_calibrated(table):
    """True when each label is right more often than the label below it. Skip labels with no claims."""
    raise NotImplementedError("TODO: compare the accuracy of high, medium and low")
