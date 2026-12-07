# Contributing

Thanks for helping people climb the ladder. Please read this once; it is short.

## The one rule

**Link your pull request to an issue that is open for work.** Any issue labeled `good first issue` or
`help wanted` is ready: comment that you are taking it and start, no need to wait. For a new idea, open an
issue first and a maintainer labels it `approved`. Add `Closes #<number>` to the pull request so the
approval check can find it. Typos and broken links are the exception: send those directly.

First time contributing to open source? That is welcome here. Ask anything in the issue, no question is too
small, and a maintainer will help you get the pull request over the line.

## What we want

- **A lesson** in a level: practical, with an exercise and official sources.
- **A prompt** for `prompts/`: tested, with an example output.
- **A skill** for `skills/`: in the [Agent Skills](https://agentskills.io) format, tested in at least one tool.
- **An exercise** for `exercises/`: a small file to complete and a script that checks it, offline.
- **A link** for `awesome/`: official, maintained, useful. One line saying why it belongs.

## File formats

A prompt is one Markdown file in `prompts/` named `<level>-<short-name>.md`:

```markdown
---
title: Rewrite my prompt
level: 1
tags: [writing, basics]
summary: Turns a vague request into a clear prompt with role, context, task and format.
---

## Prompt

    (the prompt, indented or in a fenced block)

## Example

What you get when you run it.
```

A skill is a folder in `skills/` with a `SKILL.md`:

```markdown
---
name: my-skill
description: What it does and when to use it, in one or two sentences.
metadata:
  level: 3
---

Instructions for the model.
```

### Exercises

An exercise is a folder in `exercises/<level folder>/<short-name>/` with three things:

1. `README.md` with front matter (`title`, `order` inside the level, `lesson`, `summary`), the situation, the task
   and the command to check it.
2. The starter files the reader completes (a prompt, JSON or a Python file with `TODO`).
3. `check.py` with `check(folder)` that returns a list of `(passed, message)`. Write each message as the next step
   to take, not as an error code. Standard library only, no network, no API key. Run each test of Python code
   through `common.attempt`, which gives it a time limit and turns crashes into messages. Before you send it, try
   to cheat your own checker: padded text, hard coded answers, a constant that changes the limit.

The reference solution goes in `exercises/solutions/<level folder>/<short-name>/`, and the level lesson links the
exercise. `python scripts/test_exercises.py` proves the solution passes and the empty starter fails.

## Before you open the pull request

```bash
python scripts/validate.py
python scripts/build.py
python scripts/test_exercises.py
python scripts/check_links.py
```

All four must pass. CodeRabbit will review your pull request automatically; reply to its comments or explain why
you disagree. A maintainer does the final review.

## Writing style

- Plain English, short sentences, active voice.
- Show, do not tell: an example beats a paragraph.
- Every fact about a model, paper or company links to its official source.

## Using AI tools

You can use AI tools to help you write. You are responsible for every line: check facts, run the prompts and test
the skills yourself before you send them. The pull request template asks you to confirm this.

Pull requests made with AI help get the same review as any other, and it is strict: a maintainer runs every check,
reads the whole diff and tries the exercise or prompt. What happens next:

1. **It works and fits the issue:** we merge it, with you credited.
2. **A small gap after merge:** we fix it ourselves or open a follow up issue, so you or the next person can take it.
3. **It does not run, invents a source or ignores the issue:** we close it with a short note on what to change.

## Code of conduct

Be kind. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
