---
title: Red team my plan
level: 2
tags: [reasoning, critique, decisions]
summary: Finds the weakest points of a plan before reality does.
---

## Prompt

```text
Act as a tough but fair reviewer. Your goal is to find why this plan could fail.

<plan>
PASTE YOUR PLAN HERE
</plan>

1. List the 5 most likely ways it fails, ordered by probability times impact.
2. For each one: the early warning sign, and the cheapest way to reduce the risk.
3. Name the single assumption that, if wrong, breaks the whole plan.
4. Say what you would do differently, in at most 5 lines.
Do not soften the feedback. Do not invent facts about my situation: if you need one, ask.
```

## Example

Input: a plan to launch an online course in 4 weeks.
You get: ranked risks such as "no audience before launch", "too much content for 4 weeks", the warning sign for
each, cheap fixes like a waitlist page, and the key assumption ("people will pay before seeing a free sample").
