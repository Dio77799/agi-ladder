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

### 4.1 The innovation loop

```text
   ┌────────────┐     ┌────────────┐     ┌────────────┐
   │  Generate  │ ──▶ │  Evaluate  │ ──▶ │   Select   │
   │ candidates │     │ (real test)│     │  the best  │
   └────────────┘     └────────────┘     └─────┬──────┘
         ▲                                      │
         └──────────── mutate and combine ◀─────┘
```

### 4.2 Build the evaluator first

Before you generate anything, decide how you will know a result is better: a test suite, a benchmark, a simulator,
a scoring rubric with examples. Make it automatic and hard to game.
Source: [Anthropic: define success criteria and build evals](https://docs.claude.com/en/docs/test-and-evaluate/define-success).

### 4.3 Divergent ideas, then convergence

Ask for many different ideas, forbid the obvious ones, and force variety ("each idea uses a different principle").
Then switch modes: rank them against your criteria and pick a few to test. Never mix both modes in one step.

### 4.4 Let agents run the experiments

Give the agent a sandbox (a container, a branch, a notebook) and the evaluator. It changes code, runs the test,
reads the score and tries again. Log every attempt: the history is your lab notebook.

### 4.5 Stay honest

- Check novelty: search before you claim something is new.
- Reproduce: a result that appears once is a rumor.
- Watch for reward hacking: the model may "pass" by breaking the test. Read the winning candidates.

## Exercises

1. **Evolve a prompt.** Write 10 test inputs with expected outputs and a scoring script. Ask a model for 5 prompt
   variants, score them, mutate the best two, repeat three rounds. *Check:* the final score beats your hand written
   prompt.
2. **Optimize code.** Take a slow function with tests. Let an agent propose faster versions; accept only those that
   pass every test and run faster. *Check:* show the timing table.
3. **Hypothesis ranker.** Ask for 20 hypotheses about a dataset you have, then rank them by how cheaply each can be
   tested. *Check:* test the top one.

## Grab and go

- Prompt: [Idea storm with constraints](../../prompts/4-idea-storm-with-constraints.md)
- Prompt: [Build my evaluator](../../prompts/4-build-my-evaluator.md)
- Skill: [experiment-loop](../../skills/experiment-loop/)

## Official reading

- [AlphaEvolve (Google DeepMind)](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)
- [FunSearch (Google DeepMind)](https://deepmind.google/discover/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)
- [The AI Scientist (Sakana AI)](https://arxiv.org/abs/2408.06292)
- [Anthropic: create strong empirical evaluations](https://docs.claude.com/en/docs/test-and-evaluate/develop-tests)

## Ready for Level 5?

- [ ] I always build the evaluator before the generator.
- [ ] I ran a loop that improved a result without me in every step.
- [ ] I log experiments and can reproduce the best one.
- [ ] I check that a "win" is real and not a hacked test.
