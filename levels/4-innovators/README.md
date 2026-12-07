# Level 4 · Innovators

> The AI can help invent. **Your job: build the loop that generates ideas, tests them for real and keeps only what works.**

[← Level 3 Agents](../3-agents/) · [Next: Level 5 Organizations →](../5-organizations/)

## Concepts

- **From answers to discoveries.** At this level the AI adds something new: a faster algorithm, a protein
  structure, a research hypothesis. Real examples:
  - [AlphaFold](https://www.nobelprize.org/prizes/chemistry/2024/summary/) helped win the 2024 Nobel Prize in Chemistry.
  - [FunSearch](https://deepmind.google/discover/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)
    found new constructions in mathematics by pairing a language model with an evaluator.
  - [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)
    evolves code to discover better algorithms.
  - [AI co-scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)
    proposes and ranks research hypotheses.
  - [The AI Scientist](https://arxiv.org/abs/2408.06292) runs the research loop from idea to paper draft.
- **The secret is the evaluator.** Every one of these systems has the same core: generate many candidates, score
  them with something objective, keep the best, improve them. Without a real test, a model only produces
  confident guesses.

## Lessons

Every lesson has the same parts: why it matters, how to do it, a worked example, the usual mistake and how to spot
it, and an official source.

### 4.1 The innovation loop

**Why it matters.** A model alone gives you one plausible idea. A loop that generates, tests and keeps the best can
climb past what any single answer reaches. This is the shape of FunSearch and AlphaEvolve.

**How.**

```text
   ┌────────────┐     ┌────────────┐     ┌────────────┐
   │  Generate  │ ──▶ │  Evaluate  │ ──▶ │   Select   │
   │ candidates │     │ (real test)│     │  the best  │
   └────────────┘     └────────────┘     └─────┬──────┘
         ▲                                      │
         └──────────── mutate and combine ◀─────┘
```

**Worked example.** FunSearch pairs a language model that writes small programs with an evaluator that runs them
and scores the result. The best programs go back into the prompt as examples for the next round, and over many
rounds the population improves
([DeepMind](https://deepmind.google/discover/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)).

**Common mistake.** Feeding back only the single best candidate. Every new candidate becomes a small edit of it
and the search gets stuck.
*How to spot it:* compare the candidates of round 1 and round 3. If round 3 all look the same, keep more winners or
ask for different approaches.

Source: [AlphaEvolve (Google DeepMind)](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/).

### 4.2 Build the evaluator first

**Why it matters.** The evaluator defines "better". If it is weak, the loop optimizes the wrong thing very
efficiently.

**How.** Before you generate anything, decide how you will know a result is better: a test suite, a benchmark, a
simulator, a scoring rubric with examples. Make it automatic and hard to game. Score the current version first, so
you have a baseline.

**Worked example.** Goal: a faster `parse_dates` function.

```text
Evaluator:
  1. all 48 existing tests pass, otherwise score = 0
  2. time 10,000 real dates, 5 runs, take the median
  3. score = baseline time / candidate time   (baseline = 1.0)
```

**Common mistake.** An evaluator the candidate can satisfy without doing the work: timing a function that caches
the test input, or a rubric a model grades by length.
*How to spot it:* try to cheat your own evaluator for five minutes. If you can, so can the loop.

Source: [Anthropic: define success criteria and build evals](https://docs.claude.com/en/docs/test-and-evaluate/define-success).

### 4.3 Divergent ideas, then convergence

**Why it matters.** Judging while you generate kills unusual ideas before they are written. Generating without
judging never ends.

**How.** Ask for many different ideas, forbid the obvious ones, and force variety ("each idea uses a different
principle"). Then switch modes: rank them against your criteria and pick a few to test. Never mix both modes in one
step.

**Worked example.**

```text
Diverge:  "Give 12 ways to cut our support email volume. Each uses a different principle (design, pricing,
           automation, docs, community...). No chatbot ideas."
Converge: "Score each from 1 to 5 on cost, time to test and expected impact. Show the top 3 and the cheapest
           test for each."
```

**Common mistake.** "Give me your best idea." You get the most common idea, which is rarely the best.
*How to spot it:* if a search engine would give you the same list, you did not diverge.

Source: [AI co-scientist (Google Research)](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/).

### 4.4 Let agents run the experiments

**Why it matters.** Running each experiment by hand is the slow part. An agent with a sandbox and an evaluator can
run dozens while you think about the next question.

**How.** Give the agent a sandbox (a container, a branch, a notebook) and the evaluator. It changes code, runs the
test, reads the score and tries again. Log every attempt: the history is your lab notebook.

**Worked example.** The log the agent keeps in `experiments.md`:

| Round | Candidate | Idea | Tests | Score |
|---|---|---|---|---|
| 0 | baseline | current code | 48/48 | 1.00 |
| 1 | a | regex compiled once | 48/48 | 1.40 |
| 1 | b | split instead of regex | 46/48 | 0 |
| 2 | a2 | a + fast path for ISO dates | 48/48 | 2.10 |

**Common mistake.** No sandbox and no log. The agent edits the real code, the best version is lost, and nobody can
say what was tried.
*How to spot it:* ask "how do I reproduce round 2?" If the answer is not in a file, the experiment did not happen.

Source: [The AI Scientist (Sakana AI)](https://arxiv.org/abs/2408.06292).

### 4.5 Stay honest

**Why it matters.** Optimizers find shortcuts. A system rewarded for passing a test may pass it without solving the
problem. DeepMind calls this **specification gaming**.

**How.**

- Check novelty: search before you claim something is new.
- Reproduce: a result that appears once is a rumor.
- Watch for reward hacking: read the winning candidates, and keep some tests the loop never sees.

**Worked example.**

```text
Winning candidate, score 3.5:
    def parse_dates(xs):
        if xs == TEST_INPUT: return EXPECTED      # special case for the benchmark
        ...
Held out tests: 12 of 30 fail. Real score: 0.
```

**Common mistake.** Reporting the best score without opening the code that produced it.
*How to spot it:* a jump much larger than the previous rounds, or a score that drops on held out data.

Source: [DeepMind: specification gaming](https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/).

### 4.6 Write the spec before the code

**Why it matters.** When an agent can write a thousand lines in minutes, writing code stops being the bottleneck.
Deciding *what* to build is. A written specification is the contract: the agent implements it, reviewers check it,
and you can compare the result against it.

**How.** A short design document with:

1. **Problem**: what is wrong today, for whom.
2. **Goals and non goals**: what this change does, and what it explicitly does not do.
3. **Design**: the behavior, including failures and edge cases.
4. **Alternatives**: what you rejected and why.
5. **Test plan**: how you will know it works.

Then turn the spec into a plan and tasks, and implement one task at a time against it.

**Worked example.** "Add webhook delivery" (the same example the EGM README uses). The first draft says "send the event to the customer URL". A good spec
answers the questions that draft hides:

```text
Delivery fails?           retry 5 times with exponential backoff, then mark as failed and show it in the dashboard
Same event twice?         every event has an id; receivers can ignore duplicates
Slow receiver?            10 second timeout; delivery never blocks the request that created the event
Non goal:                 ordering across events is not guaranteed
Test plan:                a fake receiver that fails twice, then succeeds; a duplicate event test
```

**Common mistake.** A spec that only describes the solution you already wanted, with no non goals and no failure
cases.
*How to spot it:* ask someone (or a fresh model) "what happens when it fails?" If the spec has no answer, it is not
finished.

Source: [GitHub Spec Kit](https://github.com/github/spec-kit) ·
[Anthropic: Claude Code best practices](https://www.anthropic.com/engineering/claude-code-best-practices).

### 4.7 Design with an elephant, review with a goldfish

**Why it matters.** The agent that helped you design knows everything you said, so it shares your blind spots:
an assumption you said aloud but never wrote down feels obvious to it. A reviewer that never heard the
conversation sees only the document, so missing assumptions show up as questions.

**How.** The [Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model) (an open source plugin
from Google, described in its README as not an officially supported Google product) names three roles:

| Role | Context | Job |
|---|---|---|
| **Elephant** | your project, requirements and earlier decisions | explore the problem and draft the specification |
| **Goldfish** | the document and its referenced source, without the earlier conversation | find missing assumptions, unclear requirements, implementation risks |
| **You** | the goals and constraints that matter | resolve tradeoffs, approve the design, decide what to build |

The plugin has skills to brainstorm, draft, review and report drift, for Claude Code, Codex, Antigravity and
others. Goldfish reviews need fresh subagent contexts; if the agent cannot create them, the review stops. Its
README also says a review does not replace tests or human judgment. The ideas come from
[Dave Rensin's essay](https://medium.com/@drensin/elephants-goldfish-and-the-new-golden-age-of-software-engineering-c33641a48874).

You can apply the idea without the plugin: any tool that starts a subagent with a clean context, or simply a new
chat, can be a goldfish.

**Worked example.** The elephant drafted the webhook spec from lesson 4.6 after a long chat. Two goldfish got only
the document and `src/events/`:

```text
Goldfish 1 (design):    "Retries use 'the usual backoff'. Which one? What is the maximum delay?"
Goldfish 2 (code fit):  "The spec says events have an id, but src/events/model.py has no id field.
                         Is adding it part of this change?"
You decide:              backoff 1, 2, 4, 8, 16 minutes; the id field is in scope. The elephant updates the doc.
```

Both answers were in the chat. Neither was in the document, so the code would not have had them.

**Common mistake.** A "fresh" review that is not fresh: asking the same session "now review your design". It
reviews its memory of the conversation, not the document.
*How to spot it:* if the reviewer mentions anything that is not in the document or the files you gave it, it has
context it should not have.

Source: [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) ·
[Claude Code: subagents](https://docs.claude.com/en/docs/claude-code/sub-agents).

### 4.8 Keep the spec and the code in sync (drift)

**Why it matters.** The day after a design is approved, code starts to change and the document does not. Six
months later the document describes a system that does not exist, and the next agent that reads it builds on wrong
facts.

**How.** Check drift on a schedule or before a big change: compare each design document with the current code, list
every place they disagree, and decide for each one whether the document or the code is wrong. The Elephant Goldfish
Model has a drift report skill for this; a fresh subagent with a clear prompt does the same job by hand.

**Worked example.**

```text
Doc:   "Failed deliveries are retried 5 times."
Code:  MAX_RETRIES = 3 in src/webhooks/retry.py
Decision: the code is wrong (a customer asked for 5) → fix the code and add a test.

Doc:   "Events are signed with HMAC SHA1."
Code:  signs with SHA256 since last spring
Decision: the doc is wrong → update the doc.
```

**Common mistake.** Letting an agent "fix the drift" by rewriting the document to match the code every time. If
the code has a bug, the document now describes the bug as the design.
*How to spot it:* every drift finding needs a human decision, doc or code. If none of your fixes ever touched code,
look again.

Source: [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model).

## Exercises

1. **Evolve a prompt.** Write 10 test inputs with expected outputs and a scoring script. Ask a model for 5 prompt
   variants, score them, mutate the best two, repeat three rounds. *Check:* the final score beats your hand written
   prompt.
2. **Optimize code.** Take a slow function with tests. Let an agent propose faster versions; accept only those that
   pass every test and run faster. *Check:* show the timing table.
3. **Hypothesis ranker.** Ask for 20 hypotheses about a dataset you have, then rank them by how cheaply each can be
   tested. *Check:* test the top one.
4. **Elephant and goldfish by hand.** Pick a small feature in a project you know.
   1. In one long session (the elephant), discuss it and draft a one page spec with the
      [Design with an elephant](../../prompts/4-design-with-an-elephant.md) prompt.
   2. Start two reviewers with a clean context: subagents, or new chats. Give each only the spec and the files it
      references, and the [Review with a goldfish](../../prompts/4-review-with-a-goldfish.md) prompt, one focused on
      the design and one on the fit with the code.
   3. Resolve each finding yourself and update the spec.

   *Check:* count the findings whose answer was in your conversation but not in the spec. Each one is an
   assumption the code would have missed.
5. **Drift hunt.** Take a repo with a design document or a detailed README. Give a fresh subagent the document and
   the code and ask for every claim the code contradicts, with file and line. *Check:* verify three findings by
   hand and write, for each, "fix the doc" or "fix the code" with one line of reason.

**Exercises that check themselves.** Complete the file, then run the command. They work offline, with no API
key and only the Python standard library ([how they work](../../exercises/)).

- [Build an evaluator that cannot be cheated](../../exercises/4-innovators/build-the-evaluator/): `python scripts/check_exercise.py 4-innovators/build-the-evaluator`

## Grab and go

- Prompt: [Idea storm with constraints](../../prompts/4-idea-storm-with-constraints.md)
- Prompt: [Build my evaluator](../../prompts/4-build-my-evaluator.md)
- Prompt: [Design with an elephant](../../prompts/4-design-with-an-elephant.md)
- Prompt: [Review with a goldfish](../../prompts/4-review-with-a-goldfish.md)
- Skill: [experiment-loop](../../skills/experiment-loop/)
- Skill: [fresh-eyes-reviewer](../../skills/fresh-eyes-reviewer/)

## Official reading

- [AlphaEvolve (Google DeepMind)](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)
- [FunSearch (Google DeepMind)](https://deepmind.google/discover/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)
- [The AI Scientist (Sakana AI)](https://arxiv.org/abs/2408.06292)
- [Anthropic: create strong empirical evaluations](https://docs.claude.com/en/docs/test-and-evaluate/develop-tests)
- [Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model) and
  [Dave Rensin's essay](https://medium.com/@drensin/elephants-goldfish-and-the-new-golden-age-of-software-engineering-c33641a48874)
- [GitHub Spec Kit](https://github.com/github/spec-kit)

## Ready for Level 5?

- [ ] I always build the evaluator before the generator.
- [ ] I ran a loop that improved a result without me in every step.
- [ ] I log experiments and can reproduce the best one.
- [ ] I check that a "win" is real and not a hacked test.
- [ ] I write the spec, with failure cases and non goals, before an agent writes the code.
- [ ] I review designs with a reviewer that never saw the conversation, and I make the tradeoff calls.
