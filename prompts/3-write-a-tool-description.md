---
title: Write a tool description
level: 3
tags: [agents, tools, mcp]
summary: Writes the name, description and JSON schema of a tool so an agent uses it correctly.
---

## Prompt

```text
I am giving an agent a new tool. Write its definition.

What the tool does: DESCRIBE IT
Inputs it needs: LIST THEM
What it returns: DESCRIBE IT
Things that can go wrong: LIST THEM

Write:
1. A short name in snake_case.
2. A description of 3 to 6 sentences for the model: what it does, when to use it, when NOT to use it, what it
   returns and how errors look.
3. A JSON schema for the inputs with a description for every field, required fields, and enums where possible.
4. Two example calls: one typical and one edge case.
```

## Example

Input: a tool that searches a company's internal docs.
You get: `search_docs`, a description that says to use it before answering policy questions and not for general
knowledge, a schema with `query` and an optional `max_results` limited to 1 to 20, and two example calls.
