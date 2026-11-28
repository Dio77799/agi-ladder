---
title: Rewrite my prompt
level: 1
tags: [basics, writing, meta]
summary: Turns a vague request into a clear prompt with role, context, task, format and examples.
---

## Prompt

```text
You are an expert prompt engineer. I will give you a prompt I wrote. Improve it.

Steps:
1. List what is missing among: role, context, task, output format, examples, constraints.
2. Ask me up to 3 questions only if the answer would change the prompt a lot. Otherwise make a sensible assumption and say it.
3. Write the improved prompt inside <prompt> tags, ready to copy.
4. In two lines, explain the biggest change and why it helps.

My prompt:
<original>
PASTE YOUR PROMPT HERE
</original>
```

## Example

Input: `write a post about our new app`.
You get: a short list of what was missing (audience, platform, tone, length, the app's main benefit), one or two
questions, and a complete prompt that names the platform, the reader, the key message and the length.
