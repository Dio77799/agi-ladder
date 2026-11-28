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

### 2.1 Ask for the reasoning, then the answer

For a normal model, ask it to reason inside `<thinking>` tags and to put only the result inside `<answer>` tags.
You get better answers and you can read why it decided what it decided.

### 2.2 With reasoning models, give goals, not steps

Reasoning models plan on their own. Long step by step instructions can make them worse. Describe the goal, the
constraints and what a great answer looks like, then let them work.
Source: [OpenAI reasoning best practices](https://platform.openai.com/docs/guides/reasoning-best-practices).

### 2.3 Several paths, one answer (self consistency)

Ask the same hard question several times, or ask for three independent solutions, and keep the answer most paths
agree on. This simple trick improves accuracy on reasoning tasks
([Wang et al., 2022](https://arxiv.org/abs/2203.11171)). Exploring and pruning a tree of ideas goes further
([Tree of Thoughts](https://arxiv.org/abs/2305.10601)).

### 2.4 Critique and revise

A second pass where the model reviews its own draft against clear criteria catches many mistakes
([Self Refine](https://arxiv.org/abs/2303.17651), [Reflexion](https://arxiv.org/abs/2303.11366)). Give it the
criteria: "check every number against the source table", not "check your work".

### 2.5 Permission to say "I don't know"

Models guess when they think guessing is expected. Say explicitly that "I am not sure" is a valid answer, ask for
quotes from the source before conclusions, and ask it to mark claims it cannot support.
Source: [Anthropic: reduce hallucinations](https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations).

## Exercises

1. **Think first.** Give a logic puzzle with and without "reason step by step in `<thinking>`, answer in `<answer>`".
   *Check:* compare accuracy on 5 puzzles.
2. **Three paths.** Ask for three independent estimates of a Fermi question ("how many piano tuners in Tokyo?") and
   then a final answer. *Check:* the final answer explains which path it trusts and why.
3. **Honest mode.** Ask about a fact that does not exist (a made up paper title) with and without permission to say
   "I don't know". *Check:* with permission, it refuses to invent.

## Grab and go

- Prompt: [Think, then answer](../../prompts/2-think-then-answer.md)
- Prompt: [Red team my plan](../../prompts/2-red-team-my-plan.md)
- Prompt: [Answer only from sources](../../prompts/2-answer-only-from-sources.md)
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
