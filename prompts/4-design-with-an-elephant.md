---
title: Design with an elephant
level: 4
tags: [design, specs, review]
summary: Turns a long design conversation into a spec that a reviewer with no context can check.
---

## Prompt

```text
You are the elephant: you know this project and everything we discussed. Write the design document for the feature
below. The reader is a reviewer who never saw our conversation and will only get this document and the files it
references. Anything you leave out, they will not know.

<feature>
DESCRIBE THE FEATURE
</feature>

Sections:
1. Problem: what is wrong today, and for whom.
2. Goals and non goals.
3. Design: the behavior, including what happens on failure, on duplicates, on slow or missing inputs.
4. Decisions: every choice we made in this conversation, with the reason. Write down the ones that feel obvious.
5. Alternatives rejected, and why.
6. Files this touches, as paths, so a reviewer can open them.
7. Test plan.
8. Open questions for me. Do not decide tradeoffs that belong to me: list them with the options.

Write one section at a time and wait for my feedback before the next.
```

## Example

Input: "Add webhook delivery to the events service." You get the problem and goals first, then, section by section,
a design that states retries and backoff, duplicate handling with event ids, a timeout, the files under
`src/events/`, a test plan with a fake receiver, and open questions such as "should failed events be retried after a
deploy?". Then hand it to the [Review with a goldfish](4-review-with-a-goldfish.md) prompt. The idea comes from the
[Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model).
