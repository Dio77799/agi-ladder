---
title: Build an evaluator that cannot be cheated
order: 1
lesson: "4.2"
summary: Make a scoring script strong enough to catch a function that memorized the examples, three bugs and a crash.
---

# Exercise 5 · Build an evaluator that cannot be cheated

Lessons: [4.2 Build the evaluator first](../../../levels/4-innovators/README.md#42-build-the-evaluator-first) and
[4.5 Stay honest](../../../levels/4-innovators/README.md#45-stay-honest).

## The situation

An agent will write many versions of `parse_duration` and keep the one with the best score. If your evaluator is
weak, the loop finds the weakness, not a good function. This is the spec the agent gets:

```text
parse_duration(text) returns a whole number of seconds.
  text is one or more of <number>h, <number>m, <number>s, in that order, each at most once.
  Spaces around the text are ignored. Anything else raises ValueError.
Examples: "1h30m" is 5400, "45s" is 45, "2h" is 7200, "10m5s" is 605.
```

## Your task

[`evaluator.py`](evaluator.py) has a first version that only tests the four examples. Improve `CASES` and `score`
until the checker is happy. `score(fn)` returns the share of cases `fn` gets right, from 0.0 to 1.0. A case can
expect a number or `ValueError`.

## Check it

```bash
python scripts/check_exercise.py 4-innovators/build-the-evaluator
```

The checker scores seven candidates with your evaluator: two correct ones written in different ways (both must
get 1.0), one that always crashes (must get 0.0 without stopping your evaluator), and four that must score below
1.0: one that memorized the four examples, one that forgets the seconds when all three units appear, one that
returns 0 for bad input and one that accepts units in any order. They all arrive with the same name, in a new
order on every run, so the only way to judge them is to call them. This is lesson 4.2 in practice: try to cheat
your own evaluator before the loop does.

Stuck? Compare with the [reference solution](../../solutions/4-innovators/build-the-evaluator/evaluator.py) after
you try.
