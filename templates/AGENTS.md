<!-- What: the agent's "cheat sheet" — read at the start of every session | Where taught: hands-on/02-folder-structure.md | Use: copy it to ./AGENTS.md at your own project root -->

# <project name>

<One or two lines on what the project is — e.g.: a tiny to-do web app. Frontend <React>, backend <Node>.>

## How to run it

```
<install command>   # install dependencies — e.g. pnpm install
<dev command>       # start the local server — e.g. pnpm dev
```

## How to test it

```
<test command>      # the full test suite — e.g. pnpm test
```

> Changing code? Making this pass is mandatory.

## Conventions

- Indentation: <2 spaces / 4 spaces / tab>
- Package manager: <pnpm only — not npm/yarn>
- <Any other project-specific rules go here>
- The big style guide doesn't live here — it's in `.claude/skills/`

## Don'ts

- <Things not allowed — e.g.: don't push directly to the main branch>
- <e.g.: don't commit secrets / `.env` files>

<!--
Tip: keep this file small — just the things you need every day.
It's read every session, so the bigger it gets, the more of the attention budget it burns.
Put the heavy stuff (long style guides, rules for special tasks) in .claude/skills/.
-->
