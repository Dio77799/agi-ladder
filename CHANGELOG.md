# Changelog

All notable changes to AGI Ladder.

## Unreleased

### Added
- Exercises that check themselves, at least one per level, in [`exercises/`](exercises/). Complete a file and run
  `python scripts/check_exercise.py <exercise>`. They run offline, need no API key and use only the Python standard
  library.
  - Level 1: rebuild a vague prompt with role, context, task, format and an example.
  - Level 2: count claims per confidence label and decide whether the labels are calibrated.
  - Level 3: describe a `list_files` tool in JSON, and write the agent loop against a scripted model.
  - Level 4: build an evaluator that catches a function that memorized the examples, three bugs and a crash.
  - Level 5: write who approves what and replay a day of agent requests against it.
- Reference solutions in `exercises/solutions/` and `scripts/test_exercises.py`, which proves each solution passes
  and each empty starter fails. CI runs both.
- The visual guide lists the exercises inside each level and in the command palette.
- New lessons in Level 3: the harness (everything around the model) and classic RAG or agentic RAG, each with an
  exercise.
- Lesson 3.7 explains the kinds of memory and when to write them. Lesson 5.6 shows how to read a trace.

## v0.2.0 · Deeper and agentic (4 Dec 2026)

### Added
- New visual guide: a live agent run in the header (plan, tool, observe, review with fresh eyes), the ladder as a lesson map that lights up as you check lessons off, progress you can export and import, and a command palette (Ctrl K or /) to search lessons, prompts, skills and resources.
- Deeper lessons: every lesson now says why it matters, how to do it, a worked example, the usual mistake and how to spot it, and an official source.
- New lessons. Level 2: verify before you trust, calibrated uncertainty, break the problem down. Level 3: context engineering, memory for agents (retrieval versus a code knowledge graph), evals for agents. Level 4: write the spec before the code, design with an elephant and review with a goldfish, keep the spec and the code in sync. Level 5: fresh eyes as a gate, budgets (one session, one job), who approves what.
- New exercises for the new lessons, including a hands on elephant and goldfish review with fresh subagents and a drift hunt.
- Prompts: Verify before you answer, Pack the context, Design with an elephant, Review with a goldfish.
- Skill: `fresh-eyes-reviewer`.
- Awesome: new sections "Memory and context" and "Design and review", with the Elephant Goldfish Model, `codebase-memory-mcp` and GitHub Spec Kit.

## v0.1.0 · Foundation (30 Nov 2026)

First release. Everything in the v0.1 part of the [roadmap](ROADMAP.md) is in.

### Added
- Five levels (Chatbots, Reasoners, Agents, Innovators, Organizations) with lessons, exercises and links to official sources.
- 12 prompts and 5 skills, at least one for each level.
- Awesome list of official skills, MCP servers, frameworks and courses.
- [Visual guide](https://dio77799.github.io/agi-ladder/) with a level quiz, progress tracking and one click copy.
- Light theme that follows your system preference ([#6](https://github.com/Dio77799/agi-ladder/pull/6), thanks @KripakaraMN15, our first outside contributor).
- Governance, an approval gate for PRs, automated review and link checks.

### Fixed
- Review findings on the first version: full prompt sections, stricter skill checks, a safer agent loop that only reads the path argument.
