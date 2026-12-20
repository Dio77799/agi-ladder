<div align="center">

# AGI Ladder

**Climb from your first prompt to running an organization of agents.**

Five levels. Real lessons, copy and paste prompts, ready to use skills, and the best official resources in one place.
Free, open source, MIT.

[**Open the visual guide**](https://dio77799.github.io/agi-ladder/) · [Find your level](https://dio77799.github.io/agi-ladder/#quiz) · [Prompt library](prompts/) · [Exercises](exercises/) · [Skills](skills/) · [Awesome list](awesome/) · [Roadmap](ROADMAP.md)

</div>

---

## The ladder

The five levels follow the scale OpenAI described in 2024 to track progress toward AGI
([Bloomberg report](https://www.bloomberg.com/news/articles/2024-07-11/openai-sets-levels-to-track-progress-toward-superintelligent-ai)).
We turned each level into a skill you can learn and practice.

| Level | Name | The AI can... | You learn to... |
|:---:|---|---|---|
| 1 | [**Chatbots**](levels/1-chatbots/) | hold a conversation | write prompts that get the answer you want on the first try |
| 2 | [**Reasoners**](levels/2-reasoners/) | solve problems step by step | make models think, check their work and admit when they do not know |
| 3 | [**Agents**](levels/3-agents/) | take actions with tools | build agents with tools, memory and MCP that finish real tasks |
| 4 | [**Innovators**](levels/4-innovators/) | help invent new things | run loops that generate, test and improve ideas, code and research |
| 5 | [**Organizations**](levels/5-organizations/) | do the work of a whole team | orchestrate many agents with roles, reviews, safety and governance |

Each level has the same shape, so you always know where you are:

1. **Concepts**: what changes at this level and why it matters.
2. **Lessons**: short, practical, with official sources.
3. **Exercises**: do it yourself, with a way to check your result.
4. **Grab and go**: prompts and skills you can copy today.
5. **Ready for the next level?**: a checklist.

## Grab and go

Do not want to read? Take what you need.

- [`prompts/`](prompts/): tested prompts, one per file, tagged by level.
- [`exercises/`](exercises/): exercises that check themselves. Complete a prompt, a tool definition, an agent loop,
  an evaluator or an approval table, then run `python scripts/check_exercise.py <exercise>`. Offline, no API key.
- [`skills/`](skills/): skills in the open [Agent Skills](https://agentskills.io) format. Drop a folder into
  `~/.claude/skills/` (Claude Code) or the skills folder of any tool that supports the format.
- [`awesome/`](awesome/): the most famous skills, MCP servers, frameworks and guides, always linked to the official source.

## Repository map

```text
agi-ladder/
├── levels/            the five levels, one folder each
├── prompts/           prompt library (Markdown with front matter)
├── exercises/         exercises that check themselves, with reference solutions
├── skills/            ready to use skills (SKILL.md format)
├── awesome/           curated links to official skills, tools and guides
├── site/              the visual guide (GitHub Pages)
├── scripts/           build, validate, exercise and link checks (Python standard library only)
└── .github/           templates, CodeRabbit review and the approval gate
```

## Contributing

Everyone is welcome, first timers too. Pick an issue labeled
[`good first issue`](https://github.com/Dio77799/agi-ladder/labels/good%20first%20issue) or `help wanted`, say you
are taking it and start. The [open exercise issues](https://github.com/Dio77799/agi-ladder/issues/11) are a good
place to begin. For a new idea, open an issue first so nobody spends time on something that will not fit. Read
[CONTRIBUTING.md](CONTRIBUTING.md) and
[GOVERNANCE.md](GOVERNANCE.md).

Run the checks locally:

```bash
python scripts/validate.py      # front matter and structure
python scripts/build.py         # builds site/data.js for the visual guide
python scripts/test_exercises.py  # each solution passes, each empty starter fails
python scripts/check_links.py   # every link still works
```

## Maintainers

- [@Dio77799](https://github.com/Dio77799) (lead)
- [@JOSHUAKAISER04](https://github.com/JOSHUAKAISER04)

## Contributors

Thank you to everyone who has helped build AGI Ladder. When your pull request is merged, a maintainer adds you here.

- [@KripakaraMN15](https://github.com/KripakaraMN15): light theme with system preference detection (#6)
- [@dharamdan01](https://github.com/dharamdan01): checks on Python 3.10, 3.12 and 3.13 (#24)

## License

[MIT](LICENSE). Use it, fork it, teach with it.
