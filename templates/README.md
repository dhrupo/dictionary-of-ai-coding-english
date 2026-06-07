<!-- What: an index of the starter files in this folder | Where taught: hands-on/02-folder-structure.md, hands-on/04-popular-skills.md | Use: read this, then pick the template you need -->

# 📦 Templates — Copy-Paste Starter Kit

Copy the files in this folder straight into your own project and use them.
Wherever a hands-on section showed a *snippet* of a starter file, here is the full, copy-ready version.
Fill in the blanks (`<...>`) with your own project's details.

| File | What | Where to copy it |
| --- | --- | --- |
| [AGENTS.md](AGENTS.md) | The agent's "cheat sheet" — read every session | At your project root (`./AGENTS.md`) |
| [handoff-artifact.md](handoff-artifact.md) | End-of-session handoff artifact template | `docs/specs/handoff-YYYY-MM-DD.md` |
| [.claude/commands/handoff.md](.claude/commands/handoff.md) | The `/handoff` slash command | `.claude/commands/handoff.md` |
| [.claude/skills/friendly-commit/SKILL.md](.claude/skills/friendly-commit/SKILL.md) | Friendly commit-message skill | `.claude/skills/friendly-commit/SKILL.md` |
| [.claude/skills/friendly-commit/references/examples.md](.claude/skills/friendly-commit/references/examples.md) | The skill's example file — opens only when needed | `.claude/skills/friendly-commit/references/examples.md` |
| [.claude/agents/review-buddy.md](.claude/agents/review-buddy.md) | Example subagent — a fresh pair of eyes for code review | `.claude/agents/review-buddy.md` |
| [.claude/rules/code-style.md](.claude/rules/code-style.md) | A topic-specific rules file — the trick to keeping AGENTS.md light | `.claude/rules/code-style.md` |
| [.claude/hooks/stop-danger.sh](.claude/hooks/stop-danger.sh) | Example hook — blocks dangerous commands before they run | `.claude/hooks/stop-danger.sh` (+ `chmod +x`) |
| [.claude/settings.json](.claude/settings.json) | The mould for wiring up permissions + a hook | `.claude/settings.json` |

## 🗂️ The whole structure at a glance

```text
my-project/
├── AGENTS.md                       # 🧠 cheat sheet — read every session
├── docs/specs/handoff-*.md         # 🤝 handoff artifact
└── .claude/
    ├── commands/handoff.md         # ⚡ your own slash command
    ├── skills/friendly-commit/     # 🎒 skill — opens when needed
    │   └── references/             #    └─ skill's examples — open when needed still more
    ├── agents/review-buddy.md      # 🤖 subagent — a fresh pair of eyes
    ├── rules/code-style.md         # 📏 small topic-specific rules files
    ├── hooks/stop-danger.sh        # 🚨 a guard that runs itself before things happen
    └── settings.json               # ⚙️ permissions + the hook wiring
```

> 🧩 This way of splitting things up is widely used in the community — for example the
> [poshan0126/dotclaude](https://github.com/poshan0126/dotclaude) template, where agents/skills/rules/hooks
> are laid out in exactly this way. We've included one annotated example of each — what it does, and which
> section of the book teaches it, is written right in the comment at the top of the file.

## 📚 Once your skills pile up: your own skill library

As you keep building skills and you hit 8–10 of them, stop copying them into every project and instead build a **separate library repo** — so the whole team (or future you) gets all of them from one place. The popular pattern looks like this:

- **At the repo root** = the active skills (symlink it into `~/.claude/skills` and they show up in every project)
- **`_inactive/`** = shelved for now — don't delete them, bring them back when you need them
- **`_archived/`** = old versions (rename `SKILL.md` to `SKILL.md.bak` and it stops registering)
- **A `references/` inside each skill** = heavy examples/checklists — like you saw in `friendly-commit` above

This pattern is borrowed from the [nkb-bd/ff-team-skills](https://github.com/nkb-bd/ff-team-skills) library — which has one more level on top: *orchestrator* skills that call other skills step by step to run a whole workflow (that's an advanced game — get your first five skills working first 😉).

---

> ⚠️ **A small heads-up:** because there's a `.claude/` inside this folder, if you open *this* repo in an AI coding tool,
> the examples like the `friendly-commit` skill or the `review-buddy` agent may activate *for this repo too* —
> but they're only examples. Copy them into your own project to use them; don't treat them as "live" here.

**Read more:**

- [Hands-on 2](../hands-on/02-folder-structure.md) — AI-friendly folder structure (where AGENTS.md goes, and what)
- [Hands-on 4](../hands-on/04-popular-skills.md) — popular skills and workflows (`/handoff`, SKILL.md, artifacts)
- [See it in the story: Chapter 2](../story/02-the-plan.md)
