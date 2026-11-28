---
title: Think, then answer
level: 2
tags: [reasoning, accuracy]
summary: Separates reasoning from the final answer so you can check the logic and use the result directly.
---

## Prompt

```text
Solve the problem below.

First reason inside <thinking> tags: restate the problem, list what is given and what is asked, work step by step
and check each step. If something is ambiguous, state the assumption you make.

Then give only the final result inside <answer> tags, followed by a confidence level (high, medium, low) and one
line on what would change your answer.

<problem>
PASTE THE PROBLEM HERE
</problem>
```

## Example

Input: a pricing question with discounts and taxes.
You get: the reasoning with every intermediate number inside `<thinking>`, then a clean `<answer>` you can paste
into a report, with a confidence level. For reasoning models, you can drop the `<thinking>` part: they already
think before they answer.
