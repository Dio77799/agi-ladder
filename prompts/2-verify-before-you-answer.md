---
title: Verify before you answer
level: 2
tags: [reasoning, verification, hallucinations]
summary: Checks every claim in a draft with independent questions, then keeps only what passed.
---

## Prompt

```text
Step 1. Answer the question below as a draft.

<question>
PASTE YOUR QUESTION HERE
</question>

Step 2. Under "Checks", write one short verification question for every factual claim in the draft
(a name, a date, a number, a place). Each question must make sense on its own, without the draft.

Stop there. I will ask each check in a separate chat and paste the answers back.

When I paste the answers:
- Keep claims whose check agrees.
- Remove or fix claims whose check disagrees, and say which ones changed.
- Mark claims you could not verify as "unverified".
Final answer: the revised draft, then a list of what changed and why.
```

## Example

Input: "Name five novels that won the Pulitzer Prize for Fiction in the 1990s."
You get: a draft with five titles and five checks such as "Which novel won the Pulitzer Prize for Fiction in
1993?". You ask each check in a new chat and paste the answers. The final list keeps the titles whose year matched,
replaces or removes the rest, and says which line changed. Asking the checks apart from the draft is the point:
in the same chat, the model tends to confirm what it already wrote
([Chain of Verification](https://arxiv.org/abs/2309.11495)).
