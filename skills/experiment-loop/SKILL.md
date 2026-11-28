---
name: experiment-loop
description: Runs a generate, evaluate, select and improve loop to optimize code, prompts or designs against an objective evaluator, logging every attempt. Use when the user wants to make something measurably better, faster or more accurate.
metadata:
  level: 4
---

# Experiment loop

## 1. Evaluator first

Before generating anything, agree with the user on how "better" is measured:
- An automatic check (tests, benchmark, accuracy on a labeled set, a timing script) whenever possible.
- A baseline score of the current version.
- A rule that a candidate must keep passing every existing test.
If there is no way to measure, help the user build one before continuing.

## 2. Loop

For each round (default 3 rounds, 4 candidates each):
1. **Generate** candidates that differ in approach, not only in details.
2. **Evaluate** each one with the evaluator. Never estimate a score: run it.
3. **Select** the best one or two.
4. **Improve**: combine or mutate the winners for the next round.

Work in an isolated place (a branch, a copy, a sandbox). Never overwrite the original until the user approves.

## 3. Log

Keep a table in `experiments.md`: round, candidate, idea in one line, score, notes.

## 4. Report

- The winner, its score versus the baseline, and how to reproduce it.
- Read the winning candidate and check it did not "win" by breaking or bypassing the test.
- Ideas for the next run.
