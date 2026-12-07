---
title: Rebuild a vague prompt
order: 1
lesson: "1.1"
summary: Turn "Write something about our new app" into a prompt with role, context, task, format and an example.
---

# Exercise 1 · Rebuild a vague prompt

Lessons: [1.1 The anatomy of a good prompt](../../../levels/1-chatbots/README.md#11-the-anatomy-of-a-good-prompt),
[1.2 Be specific](../../../levels/1-chatbots/README.md#12-be-specific-and-say-what-to-do) and
[1.3 Show examples](../../../levels/1-chatbots/README.md#13-show-examples-few-shot-prompting).

## The situation

Your team built a habit tracker app for university students. Someone asked a model:

```text
Write something about our new app.
```

and got a generic essay. Rebuild the prompt so the first answer is the one the team wanted.

## Your task

Fill every section of [`prompt.md`](prompt.md) and delete the `TODO` lines. You can invent the details of the app.

## Check it

```bash
python scripts/check_exercise.py 1-chatbots/prompt-anatomy
```

The checker reads your prompt, not a model's answer, so it works offline. It looks for:

1. All five parts: `## Role`, `## Context`, `## Task`, `## Format`, `## Example`, with no `TODO` left.
2. A role that starts with "You are" and names the expert.
3. Context of at least 20 words, 12 of them different: who reads it and what they already know.
4. A task in a full sentence, and a task and format without vague words such as "something", "good", "nice" or
   "better". "Short" is fine inside a measure, as in "three short paragraphs".
5. A format with a number and its unit, such as "120 words" or "three bullets".
6. At least one real example, five words or more, wrapped in `<example>` tags.
7. More instructions that say what to do than "do not" instructions.

These are checks of form: they catch an empty, vague or padded prompt. Whether the prompt works is for you to test
with a model, as lesson 1.5 shows.

Stuck? Compare with the [reference solution](../../solutions/1-chatbots/prompt-anatomy/prompt.md) after you try.
