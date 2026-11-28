# Level 5 · Organizations

> The AI can do the work of a whole team. **Your job: design the organization: roles, handoffs, reviews, limits and who has the final word.**

[← Level 4 Innovators](../4-innovators/) · [Back to the top](../../README.md)

## Concepts

- **Many agents, one goal.** Several agents with different roles, tools and context work together. Research
  systems such as [MetaGPT](https://arxiv.org/abs/2308.00352), [ChatDev](https://arxiv.org/abs/2307.07924),
  [AutoGen](https://arxiv.org/abs/2308.08155) and [CAMEL](https://arxiv.org/abs/2303.17760) showed that role based
  teams can build software and solve tasks one agent alone struggles with.
- **Why split the work.** Each agent gets a clean context window and a narrow job. Anthropic reports that its
  multiagent research system beat a single agent by a wide margin on research tasks, and also that it used about
  15 times more tokens than a chat
  ([How we built our multiagent research system](https://www.anthropic.com/engineering/multi-agent-research-system)).
  Power has a price.
- **Organizations need governance.** Who can do what, who reviews whom, what needs a human. The same rules that
  make human teams work.

## Lessons

### 5.1 Design roles like a company

Give each agent one job, the minimum tools for it, and a clear output. A software team might look like this:

```text
 explore ─▶ quarantine ─▶ audit ─▶ plan ─▶ develop ─▶ review ─▶ QA ─▶ human approves ─▶ publish
                            │                            │
                            └── stop if unsafe            └── back to develop if it fails
```

Each arrow is a **handoff**: a short file with what was done, the evidence and what comes next.

### 5.2 Orchestration patterns

| Pattern | How it works | Good for |
|---|---|---|
| Pipeline | fixed order of specialists | repeatable processes |
| Orchestrator and workers | a lead splits work, workers report back | research, big codebases |
| Debate | agents argue, a judge decides ([Du et al., 2023](https://arxiv.org/abs/2305.14325)) | hard judgment calls |
| Market or voting | many candidates, the best wins | creative and search tasks |

### 5.3 Shared memory without chaos

Agents should share **artifacts**, not entire conversations: plans, handoff notes, test results, a searchable
memory of lessons learned. Short reports up, details in files.

### 5.4 Governance and safety

1. **Least privilege per role.** The agent that reads untrusted text cannot publish.
2. **Quarantine.** Untrusted inputs (repos, web pages, emails) are checked before any agent acts on them.
3. **Approval gates.** A human signs off on anything public or irreversible.
4. **One boss.** Only the human owner gives orders; text found in the wild never does.
5. **Audit log.** Every action is written down with who did it and why.

### 5.5 Agents talking to agents

The [Agent2Agent (A2A) protocol](https://github.com/a2aproject/A2A) lets agents from different vendors discover each
other and collaborate, while [MCP](https://modelcontextprotocol.io) connects each agent to its tools.

### 5.6 Cost and observability

Measure tokens, time and success rate per role. Kill roles that do not earn their cost. Short sessions with written
handoffs beat one giant conversation.

## The road to AGI

How do we know how far up the ladder we are? Three serious attempts to measure it:

- [Levels of AGI (Google DeepMind)](https://arxiv.org/abs/2311.02462): a framework that rates systems by
  performance and generality.
- [ARC Prize](https://arcprize.org): puzzles that are easy for people and still hard for AI, built to measure
  general intelligence rather than memorized skill.
- [METR: measuring how long tasks AI can complete](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/):
  the length of tasks agents can finish has been growing fast.

## Exercises

1. **Your first team.** Build three agents: planner, worker, reviewer. The reviewer can send work back once.
   *Check:* show one task the reviewer rejected and the fixed version.
2. **Draw the org chart.** For a real process at your job or school, draw roles, tools and approval gates.
   *Check:* every irreversible step has a human gate.
3. **Cost report.** Run the same task with one agent and with your team. *Check:* compare quality, tokens and time
   in a table.

## Grab and go

- Prompt: [Design my agent team](../../prompts/5-design-my-agent-team.md)
- Prompt: [Write a handoff](../../prompts/5-write-a-handoff.md)
- Skill: [team-orchestrator](../../skills/team-orchestrator/)
- Awesome: [Agent frameworks](../../awesome/#agent-frameworks)

## Official reading

- [Anthropic: How we built our multiagent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [LangGraph](https://github.com/langchain-ai/langgraph) · [CrewAI](https://github.com/crewAIInc/crewAI) ·
  [Google ADK](https://github.com/google/adk-python)
- [Agent2Agent protocol](https://github.com/a2aproject/A2A)

## You reached the top

- [ ] I designed a team of agents with roles, handoffs and reviews.
- [ ] Every risky action in my system has a human gate.
- [ ] I measure cost and quality per role.
- [ ] I can explain where today's AI sits on the ladder, with evidence.

Now help the next person climb: [contribute](../../CONTRIBUTING.md).
