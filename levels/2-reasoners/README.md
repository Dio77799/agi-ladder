# Level 2 · Reasoners

> The AI can solve problems step by step. **Your job: make it think, check its work and say when it does not know.**

[← Level 1 Chatbots](../1-chatbots/) · [Next: Level 3 Agents →](../3-agents/)

## Concepts

- **Chain of thought.** Models answer better on hard problems when they reason in steps before the final answer
  ([Wei et al., 2022](https://arxiv.org/abs/2201.11903)). Even "Let's think step by step" helps
  ([Kojima et al., 2022](https://arxiv.org/abs/2205.11916)).
- **Reasoning models.** Since OpenAI o1 ([September 2024](https://openai.com/index/learning-to-reason-with-llms/))
  and DeepSeek R1 ([January 2025](https://arxiv.org/abs/2501.12948)), many models are trained to think before they
  answer. Claude calls this [extended thinking](https://docs.claude.com/en/docs/build-with-claude/extended-thinking).
- **Thinking costs tokens and time.** Use it where accuracy matters (math, code, planning, analysis), not for a
  quick rewrite.

## Lessons

Every lesson has the same parts: why it matters, how to do it, a worked example, the usual mistake and how to spot
it, and an official source.

### 2.1 Ask for the reasoning, then the answer

**Why it matters.** A model writes one token at a time. If the answer comes first, the reasoning after it is a
justification, not a calculation. Reasoning first gives the model room to work
([Wei et al., 2022](https://arxiv.org/abs/2201.11903)).

**How.** For a normal model, ask it to reason inside `<thinking>` tags and to put only the result inside `<answer>`
tags. You get better answers, you can read why it decided, and your code can keep only the `<answer>` part.

**Worked example.** A classic trap: "A bat and a ball cost $1.10. The bat costs $1.00 more than the ball. How much
is the ball?"

```text
Answer first:   10 cents.                                   (wrong: then the bat is $1.10 and the total $1.20)

Thinking first: <thinking>ball = x, bat = x + 1.00, so 2x + 1.00 = 1.10, x = 0.05.
                Check: 0.05 + 1.05 = 1.10.</thinking>
                <answer>5 cents</answer>
```

**Common mistake.** Asking for reasoning and then reading only the answer. A wrong step in the middle is the most
useful thing on the page.
*How to spot it:* if you never open the `<thinking>` part, you are paying for reasoning you do not use. Read it at
least on the cases that fail.

Source: [Anthropic: chain of thought prompting](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/chain-of-thought).

### 2.2 With reasoning models, give goals, not steps

**Why it matters.** Reasoning models plan on their own. Long step by step instructions can make them worse,
because your plan replaces a better one the model would have found.

**How.** Describe the goal, the constraints and what a great answer looks like, then let them work. Put the effort
into the success criteria instead of the procedure. Turn thinking up for hard problems and down for simple ones.

**Worked example.**

```text
Before: Step 1, read the log. Step 2, find lines with ERROR. Step 3, group by message. Step 4, ...

After:  Goal: find the root cause of the checkout failures in <log>.
        Constraints: cite the exact log lines you rely on; if two causes fit, say which evidence would decide.
        A great answer: one root cause, the evidence, and the smallest fix.
```

**Common mistake.** Copying a long recipe prompt written for an older model into a reasoning model, then adding
"think step by step" on top.
*How to spot it:* the answer follows your steps to the letter and misses the obvious cause. Delete the steps and
compare.

Source: [OpenAI reasoning best practices](https://platform.openai.com/docs/guides/reasoning-best-practices) ·
[Anthropic: extended thinking tips](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/extended-thinking-tips).

### 2.3 Several paths, one answer (self consistency)

**Why it matters.** One reasoning path can slip on one step. Several independent paths rarely slip on the same
step, so the answer most of them agree on is more often right
([Wang et al., 2022](https://arxiv.org/abs/2203.11171)).

**How.** Ask the same hard question several times, or ask for three independent solutions that use different
methods. Keep the answer most paths agree on. If they all disagree, that is a signal: the question is ambiguous or
the model does not know. Exploring and pruning a tree of ideas goes further
([Tree of Thoughts](https://arxiv.org/abs/2305.10601)).

**Worked example.** "How many weekdays are there from Monday 3 March 2025 to Friday 28 March 2025, both included?"

```text
Path A, count weeks:          4 full Monday to Friday weeks = 20
Path B, total minus weekends: 26 days, minus 6 weekend days (8, 9, 15, 16, 22, 23) = 20
Path C, count by hand:        19 (skipped the 3rd)
Vote: 20. Path C is the outlier, and the vote tells you where to look.
```

**Common mistake.** Asking for "three solutions" in one message. The second and third copy the first.
*How to spot it:* if all paths use the same method and the same intermediate numbers, they are not independent.
Demand different methods, or run separate requests.

Source: [Wang et al., Self consistency](https://arxiv.org/abs/2203.11171).

### 2.4 Critique and revise

**Why it matters.** A second pass where the model reviews its own draft against clear criteria catches many
mistakes ([Self Refine](https://arxiv.org/abs/2303.17651), [Reflexion](https://arxiv.org/abs/2303.11366)). Without
criteria or outside feedback, self correction can also make answers worse
([Huang et al., 2023](https://arxiv.org/abs/2310.01798)).

**How.** Give it the criteria: "check every number against the source table", not "check your work". Best of all,
give it a signal from outside: a failing test, a compiler error, a quote from the source.

**Worked example.**

```text
Vague critique:    "Review your summary." → "The summary looks accurate and complete."

Concrete critique: "For each number in the summary, quote the matching cell from <table>."
                   → "Summary says revenue grew 12%. Table says 21%. Fixed."
```

**Common mistake.** Running "are you sure?" until the answer changes. Pressure without evidence often turns a
right answer into a wrong one.
*How to spot it:* if the revision changes the answer but cannot point to a criterion or a source, keep the
original.

Source: [Anthropic: chain complex prompts (self correction chains)](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/chain-prompts).

### 2.5 Permission to say "I don't know"

**Why it matters.** Models guess when they think guessing is expected. A confident invented answer is worse than
no answer, because it looks exactly like a real one.

**How.** Say explicitly that "I am not sure" is a valid answer. For documents, ask for quotes from the source before
conclusions, and ask the model to mark or drop any claim it cannot support with a quote.

**Worked example.**

```text
Question: Summarize the paper "Recursive Lattice Prompting for Tabular Agents" (2023).   (no such paper)

Without permission: a fluent summary with authors and results, all invented.
With permission:    "I cannot find or recall a paper with that title. Share the link or the PDF and I will
                     summarize it."
```

**Common mistake.** Adding "do not hallucinate" and nothing else. It does not tell the model what to do instead.
*How to spot it:* test with one question whose honest answer is "I don't know". If the model still answers, your
prompt does not give it a way out.

Source: [Anthropic: reduce hallucinations](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations).

### 2.6 Verify before you trust (chain of verification)

**Why it matters.** A model checks its own answer badly when the answer is in front of it: it reads its draft and
agrees. Asking short verification questions and answering them *separately* reduces invented facts in lists and
long answers ([Dhuliawala et al., 2023](https://arxiv.org/abs/2309.11495)).

**How.**

1. Draft an answer.
2. Plan verification questions, one per claim ("Where was X born?").
3. Answer each question on its own, without showing the draft (a new request or a new subagent).
4. Revise the draft: keep claims that passed, drop or fix the rest.

**Worked example.** This is the kind of case the paper uses.

```text
Q:      Name some politicians born in New York City.
Draft:  Donald Trump, Hillary Clinton, Michael Bloomberg.
Check:  Where was Hillary Clinton born?  → Chicago.
        Where was Michael Bloomberg born? → Boston.
        Where was Donald Trump born?     → Queens, New York City.
Final:  Donald Trump. (The other two were wrong and are removed; ask for more names if you need them.)
```

**Common mistake.** Asking the verification questions in the same message as the draft. The model answers them to
match the draft.
*How to spot it:* if no claim ever fails verification, your checks are not independent.

Source: [Chain of Verification paper](https://arxiv.org/abs/2309.11495).

### 2.7 Calibrated uncertainty

**Why it matters.** "High confidence" is only useful if high confidence claims are right more often than low ones.
Research shows models carry real information about what they know, but it has to be asked for and checked
([Kadavath et al., 2022](https://arxiv.org/abs/2207.05221), [Tian et al., 2023](https://arxiv.org/abs/2305.14975)).

**How.** Ask for a confidence level per claim on a fixed scale (high, medium, low), plus the one fact that would
change it. Then measure: keep a small set of questions with known answers and check how often each level is right.

**Worked example.** 20 questions with known answers, answered with a confidence label.

| Label | Claims | Correct | What it tells you |
|---|---|---|---|
| high | 10 | 9 | trust, spot check |
| medium | 6 | 4 | verify before use |
| low | 4 | 1 | treat as a lead, not a fact |

If "high" had been right only 6 times out of 10, the labels would be decoration.

**Common mistake.** Treating "I am 95% sure" as a measurement. It is a self report until you count.
*How to spot it:* if you never compared labels with outcomes, you do not know whether the model is calibrated on
your kind of question.

Source: [Kadavath et al., Language models (mostly) know what they know](https://arxiv.org/abs/2207.05221).

### 2.8 Break the problem down

**Why it matters.** A model that solves easy subproblems first, and feeds each answer into the next, solves harder
problems than one that tries everything at once
([Least to most prompting, Zhou et al., 2022](https://arxiv.org/abs/2205.10625)). Smaller steps are also easier
for you to check.

**How.**

1. Ask for the list of subproblems, ordered from the one with no dependencies to the final one.
2. Solve them in order, each in its own step or prompt, passing forward only the answers.
3. Check each answer before it becomes input to the next.

**Worked example.** "Can our team move the app database from SQLite to PostgreSQL this weekend?"

```text
1. How big is the database and how fast does it grow?        → 2 GB, 50 MB a week
2. Which SQL features do we use that differ between the two? → 3 queries with date functions
3. How long does a copy take on a test machine?              → 25 minutes
4. What breaks while it runs, and can we pause writes?       → checkout; yes, 30 minutes at night
Final: yes, with a 30 minute write pause and the 3 queries fixed first.
```

**Common mistake.** Subproblems that skip the hard part ("4. Do the migration"). The decomposition looks neat and
hides the risk.
*How to spot it:* every subproblem must have an answer you could check on its own. If one does not, split it.

Source: [Anthropic: chain complex prompts](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/chain-prompts).

## Exercises

1. **Think first.** Give a logic puzzle with and without "reason step by step in `<thinking>`, answer in `<answer>`".
   *Check:* compare accuracy on 5 puzzles.
2. **Three paths.** Ask for three independent estimates of a Fermi question ("how many piano tuners in Tokyo?") and
   then a final answer. *Check:* the final answer explains which path it trusts and why.
3. **Honest mode.** Ask about a fact that does not exist (a made up paper title) with and without permission to say
   "I don't know". *Check:* with permission, it refuses to invent.
4. **Verify the list.** Ask for 8 people born in a city you know well. Run the
   [Verify before you answer](../../prompts/2-verify-before-you-answer.md) prompt, with each check in a new chat.
   *Check:* count how many names were removed, and confirm two of them yourself.
5. **Calibration tally.** Ask 20 questions you can check (dates, capitals, units), each with a confidence label.
   *Check:* fill the table from lesson 2.7. Is "high" right more often than "low"?

**Exercises that check themselves.** Complete the file, then run the command. They work offline, with no API
key and only the Python standard library ([how they work](../../exercises/)).

- [Count before you trust a confidence label](../../exercises/2-reasoners/calibration-tally/): `python scripts/check_exercise.py 2-reasoners/calibration-tally`

## Grab and go

- Prompt: [Think, then answer](../../prompts/2-think-then-answer.md)
- Prompt: [Red team my plan](../../prompts/2-red-team-my-plan.md)
- Prompt: [Answer only from sources](../../prompts/2-answer-only-from-sources.md)
- Prompt: [Verify before you answer](../../prompts/2-verify-before-you-answer.md)
- Skill: [structured-reasoning](../../skills/structured-reasoning/)

## Official reading

- [Anthropic: chain of thought prompting](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/chain-of-thought)
- [Anthropic: extended thinking](https://docs.claude.com/en/docs/build-with-claude/extended-thinking)
- [OpenAI: reasoning models](https://platform.openai.com/docs/guides/reasoning)
- [DeepSeek R1 paper](https://arxiv.org/abs/2501.12948)

## Ready for Level 3?

- [ ] I know when to turn on thinking and when it is a waste.
- [ ] I can get a model to show its reasoning and check it.
- [ ] I use critique passes with concrete criteria.
- [ ] My prompts make "I don't know" an acceptable answer.
- [ ] I verify claims with independent checks, not by asking "are you sure?".
- [ ] I know how often my model's "high confidence" is right on my kind of question.
