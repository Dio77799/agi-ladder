---
title: Count before you trust a confidence label
order: 1
lesson: "2.7"
summary: Write the tally from lesson 2.7 in Python and decide whether a model's confidence labels mean anything.
---

# Exercise 2 · Count before you trust a confidence label

Lesson: [2.7 Calibrated uncertainty](../../../levels/2-reasoners/README.md#27-calibrated-uncertainty).

## The situation

A model answered 20 questions with known answers and put a confidence label on each one: high, medium or low. The
answers are in [`answers.json`](answers.json). "High confidence" is only useful if high claims are right more
often than low ones, and you only know that after you count.

## Your task

Fill in the three functions in [`tally.py`](tally.py):

1. `tally(records)`: claims and correct answers per label. Compare answers without caring about case or extra
   spaces. Always return all three labels. Raise `ValueError` for any other label.
2. `accuracy(row)`: correct divided by claims, and 0.0 when there are no claims.
3. `is_calibrated(table)`: True when high is right more often than medium, and medium more often than low.
   Skip labels with no claims.

## Check it

```bash
python scripts/check_exercise.py 2-reasoners/calibration-tally
```

The checker runs your functions on the data file and on tables from the lesson, including one where the labels are
decoration, one where medium is worse than low, and one where counting correct answers instead of accuracy gives
the wrong verdict. Then try it on your own questions: ask a model 20 things you can check and feed the answers to `tally`.

Stuck? Compare with the [reference solution](../../solutions/2-reasoners/calibration-tally/tally.py) after you try.
