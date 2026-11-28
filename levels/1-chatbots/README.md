# Level 1 · Chatbots

> The AI can hold a conversation. **Your job: ask so well that the first answer is the one you wanted.**

[Next: Level 2 Reasoners →](../2-reasoners/)

## Concepts

- **The model only knows what you tell it.** It has general knowledge, but nothing about your project, your
  audience or your taste. Most bad answers come from missing context, not from a weak model.
- **Tokens and the context window.** Text is split into tokens. Everything in the conversation (your instructions,
  files, previous answers) shares one limited window. Long and messy context makes answers worse.
- **System prompt.** Instructions that frame the whole conversation: who the model is, the rules, the format.
- **It is a draft machine.** Treat each answer as a draft you can steer, not as a final truth.

## Lessons

### 1.1 The anatomy of a good prompt

A strong prompt answers five questions. Use them as a checklist, not a rigid template.

| Part | Question | Example |
|---|---|---|
| Role | Who should the model act as? | "You are a senior technical editor." |
| Context | What does it need to know? | "The readers are students in their first programming course." |
| Task | What exactly should it do? | "Rewrite this paragraph so a beginner understands it." |
| Format | What should the output look like? | "Three short paragraphs, no jargon, one code example." |
| Examples | What does good look like? | A before and after pair. |

### 1.2 Be specific and say what to do

"Write about dogs" leaves every decision to the model. "Write a 150 word intro for a blog post about adopting
senior dogs, for first time owners, warm tone" leaves none. Tell the model what to do instead of only what not to do:
"write in plain prose paragraphs" works better than "do not use bullet points".
Source: [Anthropic prompt engineering guide](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview).

### 1.3 Show examples (few shot prompting)

One to three examples teach format and tone faster than any description. This is the idea the
[GPT-3 paper](https://arxiv.org/abs/2005.14165) made famous: models learn the pattern from examples in the prompt.
Make examples varied, so the model copies the pattern and not the details.

### 1.4 Give structure with tags

Separate instructions from data. Wrap documents, examples and inputs in clear tags such as `<document>`,
`<example>` and `<input>`. The model stops confusing your instructions with the text you pasted, and you can refer
to parts by name ("summarize the text in `<document>`").

### 1.5 Iterate like an engineer

1. Write the prompt.
2. Run it on 5 different inputs, including a hard one.
3. Note what failed.
4. Change **one** thing and run again.

A prompt is code. Keep the versions that work.

## Exercises

1. **Before and after.** Take a prompt you used this week. Rewrite it with the five parts of lesson 1.1. Run both.
   *Check:* the new answer needs no follow up message.
2. **Teach by example.** Ask for product descriptions with zero examples, then with two. *Check:* with examples,
   length and tone match in every output.
3. **Tags.** Paste a long article inside `<article>` tags and ask three questions about it. *Check:* the model
   quotes the article instead of inventing.

## Grab and go

- Prompt: [Rewrite my prompt](../../prompts/1-rewrite-my-prompt.md)
- Prompt: [Explain it at my level](../../prompts/1-explain-at-my-level.md)
- Prompt: [Interview me first](../../prompts/1-interview-me-first.md)
- Skill: [prompt-improver](../../skills/prompt-improver/)

## Official reading

- [Anthropic: prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Google: prompt design strategies for Gemini](https://ai.google.dev/gemini-api/docs/prompting-strategies)
- [Prompt Engineering Guide by DAIR.AI](https://www.promptingguide.ai/) (community, free)

## Ready for Level 2?

- [ ] I write prompts with role, context, task and format without thinking about it.
- [ ] I use examples when format matters.
- [ ] I separate instructions from data with tags.
- [ ] I test a prompt on several inputs before I trust it.
