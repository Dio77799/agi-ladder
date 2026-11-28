---
title: Write a handoff
level: 5
tags: [multiagent, memory, handoff]
summary: Ends any agent's work with a short report the next agent or person can act on.
---

## Prompt

```text
You are finishing your part of the work. Write a handoff for whoever continues. At most 200 words.

## Done
What you did, in bullet points.

## Evidence
Commands you ran and their result, file paths, links. Only things that can be checked.

## Open
What is not done, what failed, and what you are unsure about.

## Next
The single next step, and who should do it.

Do not include your reasoning process or anything that cannot be verified.
```

## Example

Use it as the last instruction for every agent in a pipeline. You get handoffs like: "Done: fixed the date
parser. Evidence: 42 tests pass, `tests/test_dates.py`. Open: time zones not covered. Next: reviewer checks the
edge case in line 88."
