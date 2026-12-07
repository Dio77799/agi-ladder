"""Reference solution for 4-innovators/build-the-evaluator."""

CASES = [
    # the four examples from the spec
    ("1h30m", 5400),
    ("45s", 45),
    ("2h", 7200),
    ("10m5s", 605),
    # valid inputs the examples do not show
    ("1h2m3s", 3723),
    ("3h15s", 10815),
    ("0s", 0),
    ("  20m  ", 1200),
    ("100m", 6000),
    # inputs that must be refused
    ("", ValueError),
    ("abc", ValueError),
    ("90", ValueError),
    ("1m1h", ValueError),
    ("1h1h", ValueError),
    ("1.5h", ValueError),
    ("-5s", ValueError),
]


def passes(parse_duration, text, expected):
    try:
        got = parse_duration(text)
    except ValueError:
        return expected is ValueError
    except Exception:   # any other crash is a wrong answer, not a crash of the evaluator
        return False
    return expected is not ValueError and type(got) is int and got == expected


def score(parse_duration):
    return sum(passes(parse_duration, text, expected) for text, expected in CASES) / len(CASES)
