# Awesome: skills, tools and guides

The most useful resources for every level, always linked to the **official source**. No affiliate links.
Want to add one? [Propose it](../CONTRIBUTING.md) with one line on why it belongs.

Format used by the visual guide: `- [Name](link): why it belongs`.

## Official skill collections

- [Anthropic skills](https://github.com/anthropics/skills): the official examples, from document skills (docx, pdf, pptx, xlsx) to creative and developer skills.
- [Agent Skills standard](https://agentskills.io): the open format behind `SKILL.md`, supported by several agent tools.
- [Agent Skills docs (Anthropic)](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview): how skills load, best practices and limits.
- [OpenAI skills](https://github.com/openai/skills): the skills catalog for Codex.

## Famous skills to start with

- [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator): writes and tests new skills for you. Start here.
- [mcp-builder](https://github.com/anthropics/skills/tree/main/skills/mcp-builder): guides you through building a good MCP server.
- [frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design): makes generated interfaces look designed, not generic.
- [webapp-testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing): tests web apps in a real browser with Playwright.
- [pdf](https://github.com/anthropics/skills/tree/main/skills/pdf): read, fill, merge and create PDF files.
- [xlsx](https://github.com/anthropics/skills/tree/main/skills/xlsx): spreadsheets with formulas and formatting.

## Community skill collections

- [Superpowers](https://github.com/obra/superpowers): a full development workflow as skills (brainstorm, plan, test driven development, review).
- [awesome-claude-skills (ComposioHQ)](https://github.com/ComposioHQ/awesome-claude-skills): a large curated list of community skills.
- [awesome-claude-skills (travisvn)](https://github.com/travisvn/awesome-claude-skills): another curated list, with guides.

Read any third party skill before you install it: a skill is instructions your agent will follow.

## MCP

- [Model Context Protocol](https://modelcontextprotocol.io): the specification, guides and SDKs.
- [Reference servers](https://github.com/modelcontextprotocol/servers): official examples and a list of community servers.
- [MCP Registry](https://github.com/modelcontextprotocol/registry): the official registry of public MCP servers.
- [GitHub MCP server](https://github.com/github/github-mcp-server): issues, pull requests and code from GitHub, by GitHub.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): browser automation for agents, by Microsoft.

## Memory and context

- [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp): an MCP server that indexes a repository into a local knowledge graph, so an agent can ask who calls a function instead of reading file after file. Read what its installer adds to your agents before you run it.
- [Memory tool (Anthropic)](https://docs.claude.com/en/docs/agents-and-tools/tool-use/memory-tool): lets Claude keep notes in files across conversations.
- [Effective context engineering (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents): what to keep, summarize or load on demand in an agent's context.

## Design and review

- [Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model): a plugin from Google (not an officially supported product) where an agent with full context drafts the spec and reviewers with fresh contexts check it.
- [GitHub Spec Kit](https://github.com/github/spec-kit): a toolkit for spec driven development with coding agents.

## Agent frameworks

- [Claude Agent SDK](https://docs.claude.com/en/api/agent-sdk/overview): the harness behind Claude Code, as a library.
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python): lightweight agents with handoffs and guardrails.
- [LangGraph](https://github.com/langchain-ai/langgraph): agents as graphs with state, for long running workflows.
- [CrewAI](https://github.com/crewAIInc/crewAI): role based teams of agents.
- [Google ADK](https://github.com/google/adk-python): Google's Agent Development Kit.
- [smolagents](https://github.com/huggingface/smolagents): minimal agents that think in code, by Hugging Face.
- [Pydantic AI](https://github.com/pydantic/pydantic-ai): type safe agents in Python.
- [Agent2Agent (A2A)](https://github.com/a2aproject/A2A): open protocol for agents to talk to each other.

## Coding agents

- [Claude Code](https://github.com/anthropics/claude-code): agentic coding in the terminal and IDE.
- [OpenAI Codex](https://github.com/openai/codex): OpenAI's coding agent for the terminal.
- [Gemini CLI](https://github.com/google-gemini/gemini-cli): Google's open source agent for the terminal.
- [Aider](https://github.com/Aider-AI/aider): pair programming in the terminal with many models.
- [OpenHands](https://github.com/OpenHands/OpenHands): open platform for software development agents.

## Prompt engineering guides

- [Anthropic prompt engineering](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview): official techniques, from clarity to chaining.
- [Anthropic interactive tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial): nine chapters with exercises.
- [OpenAI prompt engineering](https://platform.openai.com/docs/guides/prompt-engineering): official strategies and examples.
- [Google prompting strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies): official guide for Gemini.
- [Prompt Engineering Guide](https://www.promptingguide.ai/): free community guide with papers and techniques.

## Free courses

- [Hugging Face Agents Course](https://huggingface.co/learn/agents-course): free course from basics to multiagent systems.
- [DeepLearning.AI short courses](https://www.deeplearning.ai/short-courses/): free short courses made with the labs.
- [Anthropic Academy](https://www.anthropic.com/learn): official courses on Claude, the API and Claude Code.
