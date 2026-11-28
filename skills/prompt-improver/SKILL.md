---
name: prompt-improver
description: Improves a prompt the user wrote by adding the missing role, context, task, format and examples. Use when the user asks to improve, fix or rewrite a prompt, or when a prompt keeps giving generic answers.
metadata:
  level: 1
---

# Prompt improver

When the user gives you a prompt to improve:

1. Read it and check these parts: role, context, task, output format, examples, constraints.
2. If a missing part would change the result a lot, ask at most 3 short questions. Otherwise assume something
   sensible and say what you assumed.
3. Rewrite the prompt:
   - Put instructions first and data last, with data inside clear tags such as `<document>` or `<input>`.
   - Say what to do, not only what to avoid.
   - Add one or two varied examples when the format matters.
   - Keep it as short as it can be while still being complete.
4. Return:
   - The improved prompt in a code block, ready to copy.
   - A list of at most 4 changes, each with one line on why it helps.
   - One test input the user can try to see the difference.

Never change what the user wants to achieve. If the goal itself is unclear, ask about the goal first.
