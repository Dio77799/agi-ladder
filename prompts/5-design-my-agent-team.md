---
title: Design my agent team
level: 5
tags: [multiagent, orchestration, governance]
summary: Turns a process into a team of agents with roles, tools, handoffs and human gates.
---

## Prompt

```text
Design a team of AI agents for this process: DESCRIBE THE PROCESS FROM START TO END.

Give me:
1. Roles: for each agent, its one job, the tools it needs (and nothing more), its input and its output.
2. The flow as a simple text diagram, with where work can be sent back.
3. Handoffs: what file or message passes between roles, with the fields it must contain.
4. Human gates: every step that is public, irreversible or expensive, and who approves it.
5. Risks: where untrusted input enters, and which role must never have which permission.
6. The smallest version to build first (2 or 3 agents), and what to add later.
```

## Example

Input: "review pull requests in our open source project".
You get: a triage agent, a reviewer agent and a test runner with read only access, a diagram where failed tests
go back to the author, a handoff with summary, risks and evidence, and a human maintainer as the only one who can
merge.
