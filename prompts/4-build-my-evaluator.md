---
title: Build my evaluator
level: 4
tags: [evals, innovation, testing]
summary: Designs the test that decides if a result is better, before you generate anything.
---

## Prompt

```text
I want to improve: WHAT (a prompt, a function, a design, a text).
Today it is good or bad because: DESCRIBE.

Design the evaluator:
1. Three to five criteria, each measurable. Prefer automatic checks (tests, counts, exact matches) over opinions.
2. For any criterion that needs judgment, a rubric with a score from 1 to 5 and a short example of a 1 and a 5.
3. A test set: 10 inputs that cover normal cases, edge cases and one adversarial case.
4. How someone could cheat this evaluator, and how to make it harder to cheat.
5. If useful, a short Python script that runs the automatic checks and prints a score.
```

## Example

Input: "improve the prompt that classifies support tickets".
You get: accuracy on a labeled set as the main metric, a rubric for the explanation quality, 10 tickets including
an ambiguous one and one written to confuse the model, cheating risks like always answering the most common
class, and a scoring script.
