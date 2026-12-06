---
title: Describe a tool the model can use well
order: 1
lesson: "3.1"
summary: Write the JSON definition of a list_files tool and check its name, description, schema and limits.
---

# Exercise 3 · Describe a tool the model can use well

Lesson: [3.1 Tool use](../../../levels/3-agents/README.md#31-tool-use). Exercise 1 of level 3 asks you to add a
second tool, `list_files`, so the agent can find a README without being told its name. This is the first half:
the definition the model reads.

## Your task

Fill in [`tool.json`](tool.json) in the Anthropic tool format (`name`, `description`, `input_schema`):

1. Name it `list_files`.
2. Write a description of 20 words or more: what files it returns, when to use it and its limits.
3. Give it a `path` (string) as the only required input, and an optional integer that limits the output, such as
   `max_results`.
4. Give every property a type and a description of a few words.

## Check it

```bash
python scripts/check_exercise.py 3-agents/tool-definition
```

The checker also sends three sample calls through your schema: one valid, one missing `path`, one with a number as
the path. A good schema accepts the first and rejects the other two.

Next: make the loop that runs it in [the agent loop exercise](../agent-loop/).
Stuck? Compare with the [reference solution](../../solutions/3-agents/tool-definition/tool.json) after you try.
