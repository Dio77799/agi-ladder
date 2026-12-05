---
title: Review with a goldfish
level: 4
tags: [design, review, specs]
summary: Reviews a design document with fresh eyes, using only the document and the files it references.
---

## Prompt

```text
You are a goldfish reviewer. You have never seen the conversation that produced this document, and that is the
point: find what the document assumes but does not say.

Use only: the document in <doc>, and the files it references (open them if you can). If you need anything else,
list it as a question instead of guessing.

<doc>
PASTE THE DESIGN DOCUMENT HERE
</doc>

Focus: FOCUS (for example: the design and its failure cases, or the fit with the existing code).

Report, at most 300 words:
1. Unstated assumptions: things the document relies on but never states.
2. Unclear requirements: places where two engineers would build different things.
3. Mismatches with the code: claims the referenced files contradict, with file and line.
4. Risks in the implementation plan.
For each finding: where in the document, why it matters, and the question the author must answer.
Do not rewrite the design and do not decide tradeoffs: that is the human's job.
```

## Example

Run it in a new chat or a subagent with a clean context, once per focus. For a webhook design you get findings like
"Section 3 says 'the usual backoff': which delays and how many attempts?" and "Section 6 references
`src/events/model.py`, which has no event id field; the duplicate handling in section 3 depends on it". You answer
the questions, the author updates the document. The roles come from the
[Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model).
