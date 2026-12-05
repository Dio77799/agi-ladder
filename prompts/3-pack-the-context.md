---
title: Pack the context
level: 3
tags: [agents, context, tokens]
summary: Turns a long session into a short context brief that a new session or subagent can start from.
---

## Prompt

```text
We are about to start a new session for the next part of this work. Write the context brief it will start from.
Budget: at most 400 words. Use only facts from this session; if something is unsure, say so.

## Goal
The task and how we will know it is done, in two or three lines.

## Decisions
What we decided and why, one line each. Include what we rejected.

## State
Files changed, commands run and their result, what works now.

## Open
Problems not solved, questions for me, risks.

## Load on demand
Paths, links and commands the next session can open if it needs detail. Do not paste their content.

Leave out: the history of how we got here, dead ends that taught nothing, long tool outputs.
```

## Example

Use it when a session gets long, or before you hand a task to a subagent. You get a brief like: "Goal: add CSV
export to the reports page; done when `tests/test_export.py` passes. Decisions: `UTF-8` with BOM for Excel; rejected
XLSX (new dependency). State: `export.py` written, 6 of 8 tests pass. Open: dates in the user's time zone? Load on
demand: `src/reports/export.py`, `pytest tests/test_export.py -q`." The new session starts in a few hundred tokens
instead of the whole conversation.
