"""Exercise 4-innovators/build-the-evaluator. Make this evaluator hard to cheat, then run:

    python scripts/check_exercise.py 4-innovators/build-the-evaluator

This first version is the usual mistake: it only tests the four examples from the spec, and one crash stops it.
"""

# (input, expected) pairs. expected is the number of seconds, or ValueError when the input must be refused.
CASES = [
    ("1h30m", 5400),
    ("45s", 45),
    ("2h", 7200),
    ("10m5s", 605),
]


def score(parse_duration):
    """Share of CASES that parse_duration gets right, from 0.0 to 1.0."""
    right = 0
    for text, expected in CASES:
        if parse_duration(text) == expected:
            right += 1
    return right / len(CASES)
