---
title: Answer only from sources
level: 2
tags: [accuracy, research, hallucinations]
summary: Grounds every claim in the documents you give, with quotes, and allows "not in the sources".
---

## Prompt

```text
Answer the question using only the documents below.

Rules:
1. First, copy the exact quotes that are relevant inside <quotes> tags, each with its document number.
2. Then answer inside <answer> tags. Every claim ends with the quote number it comes from, like [2].
3. If the documents do not contain the answer, say "The sources do not say." Do not use outside knowledge.

<documents>
<document id="1">PASTE</document>
<document id="2">PASTE</document>
</documents>

<question>YOUR QUESTION</question>
```

## Example

Input: two policy documents and the question "how many vacation days do new employees get?".
You get: the exact sentences that mention vacation days, an answer with a citation for each claim, or a clear
"The sources do not say" when neither document covers it.
