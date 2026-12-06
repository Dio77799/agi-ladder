---
title: Write who approves what
order: 1
lesson: "5.9"
summary: Fill an approval table for an agent team and replay a day of requests to see which ones it blocks.
---

# Exercise 6 · Write who approves what

Lessons: [5.9 Who approves what](../../../levels/5-organizations/README.md#59-who-approves-what) and
[5.7 Fresh eyes as a gate](../../../levels/5-organizations/README.md#57-fresh-eyes-as-a-gate).

## The situation

Your agent team reads code, runs tests, commits, merges, installs packages, publishes, sends email, deletes data
and pays invoices. "A human approves risky things" is too vague to enforce. Write it down so a program can check it.

## Your task

In [`policy.json`](policy.json), give every action one gate, the lightest one that is still safe:

| Gate | Meaning |
|---|---|
| `agent` | the agent does it alone |
| `reviewer` | a reviewer with fresh context must approve |
| `human` | a human approves, every time |
| `owner` | only the owner of the project |

Then decide whether the agent that did the work may approve it (`author_can_approve_own_work`). Keep the ten
actions as they are: an extra action with a free pass is exactly the hole a table should close.

## Check it

```bash
python scripts/check_exercise.py 5-organizations/approval-table
```

The checker flags gates that are too loose (an agent that publishes alone) and gates that are too strict (a human
approving every test run, the mistake that makes people approve without reading). Then it replays a day of eight
requests against your table and shows how many it blocks.

Next: set your real tool permissions to match the table, as lesson 5.9 says.
Stuck? Compare with the [reference solution](../../solutions/5-organizations/approval-table/policy.json) after you
try.
