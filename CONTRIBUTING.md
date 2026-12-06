# Contributing

Thanks for helping people climb the ladder. Please read this once; it is short.

## The one rule

**Open an issue first and wait for the `approved` label.** Pull requests without an approved issue fail the
approval check and a maintainer closes them. Typos and broken links are the exception: send those directly.

## What we want

- **A lesson** in a level: practical, with an exercise and official sources.
- **A prompt** for `prompts/`: tested, with an example output.
- **A skill** for `skills/`: in the [Agent Skills](https://agentskills.io) format, tested in at least one tool.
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

## Before you open the pull request

```bash
python scripts/validate.py
python scripts/build.py
python scripts/check_links.py
```

All three must pass. CodeRabbit will review your pull request automatically; reply to its comments or explain why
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
