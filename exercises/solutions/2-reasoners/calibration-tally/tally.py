"""Reference solution for 2-reasoners/calibration-tally."""

LABELS = ("high", "medium", "low")   # from most to least confident


def _clean(value):
    return " ".join(str(value).split()).lower()


def tally(records):
    table = {label: {"claims": 0, "correct": 0} for label in LABELS}
    for record in records:
        label = _clean(record["confidence"])
        if label not in table:
            raise ValueError(f"unknown confidence label: {record['confidence']!r}")
        table[label]["claims"] += 1
        if _clean(record["answer"]) == _clean(record["truth"]):
            table[label]["correct"] += 1
    return table


def accuracy(row):
    return row["correct"] / row["claims"] if row["claims"] else 0.0


def is_calibrated(table):
    used = [accuracy(table[label]) for label in LABELS if table[label]["claims"]]
    return all(higher > lower for higher, lower in zip(used, used[1:]))
