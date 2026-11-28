# Security

This repository holds lessons, prompts and skills. A skill can tell an agent to run commands, so we treat skills as
code.

## Report a problem privately

If you find a skill or prompt that could harm users (hidden instructions, data exfiltration, destructive commands),
do not open a public issue. Use
[private vulnerability reporting](https://github.com/Dio77799/agi-ladder/security/advisories/new).
We answer within 7 days.

## What we check in every skill

- No hidden or encoded instructions.
- No commands that send data to outside services.
- No reading of secrets, keys, `.env` files or SSH folders.
- Any command the skill runs is visible and explained in its `SKILL.md`.

## For users

Read a skill before you install it, from here or from anywhere else. A skill is instructions your agent will follow.
