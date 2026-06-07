# Hands-On 2 — AI-Friendly Folder Structure 📁

> You open the agent on a new project, but it keeps stumbling — it doesn't know which command runs the tests, it forgets the coding style, you have to repeat yourself again and again. 😮‍💨
> The problem isn't the agent — it's your folder. Put a few files in the right places and the agent finds its way around like it grew up there. This section is a hands-on tour of that AI-friendly structure.

[⬅️ Main page](../README.md) · [⬅️ Previous section](01-cli-commands.md)

> ⏰ **Last verified: June 2026.** CLI tools change fast — when in doubt, check the official docs:
> [Claude Code docs](https://code.claude.com/docs) · [Codex docs](https://developers.openai.com/codex)

---

A tidy project looks roughly like this — let's first take in the whole map at a glance, then step into each room one by one:

```text
my-project/
├── AGENTS.md / CLAUDE.md      # 🧠 the agent's "note" — read at the start of every session
├── .claude/
│   ├── commands/              # ⚡ your own slash commands (one file = one command)
│   ├── skills/                # 🎒 skills — opened only when needed
│   ├── agents/                # 🤖 your own subagents
│   └── settings.json          # ⚙️ permissions, hooks, and so on
├── .mcp.json                  # 🔌 list of MCP servers
└── docs/specs/                # 📝 a place for specs and handoff artifacts
```

**🎬 See it in the terminal:** which files are read every session and which only when needed — the whole structure at a glance —
<p align="center">
  <img src="../assets/gifs/folder-tree.gif" alt="Annotated tree of an AI-friendly project structure" width="560">
</p>

Don't worry — you don't have to build it all at once. Add them one by one as you need them. Let's step into each room.

---

### AGENTS.md / CLAUDE.md

The agent's "note," kept at the root of the project — the very first thing read at the start of every session. For what this file is, see [AGENTS.md](../dictionary/06-memory-and-steering.md#agentsmd) in detail; functionally, it's a lot like the project's own [system prompt](../dictionary/02-sessions-context-turns.md#system-prompt).

It's like a notice pinned to the front door of a house 🚪 — "leave your shoes outside, ring the bell once." Anyone new learns the rules the moment they walk in, without being told out loud. The agent works the same way — it learns on entry what the project is, how it runs, which style to follow. Rather than writing it by hand, you can also build it with `/init` — see [Hands-On 1](01-cli-commands.md).

<details>
<summary>💬 In conversation</summary>

🙋 "Every new session I have to tell the agent we use pnpm, not npm."

🧑‍🏫 "Write it once in AGENTS.md — `package manager: pnpm`. The agent reads it on its own at the start of every session, and you never say it out loud again."

</details>

---

### `.claude/commands/`

Where your own [slash commands](01-cli-commands.md) live — in this folder, one markdown file means exactly one custom command. The file's name is the command's name.

It's like a box of handwritten recipe cards in the kitchen 🍱 — "the tea card," "the dal card." Pull out the one you need and the fixed steps are right there in front of you. Drop in a file named `review.md` and the `/review` command is ready. (In Hands-On 4 we'll build a `/handoff` command by hand — see [Hands-On 4](04-popular-skills.md).)

<details>
<summary>💬 In conversation</summary>

🙋 "I'm tired of copy-pasting the same PR-checklist prompt every single time."

🧑‍🏫 "Write it once in `.claude/commands/pr-check.md`. After that, just type `/pr-check` and the whole prompt fires off."

</details>

---

### `.claude/skills/`

Your [Skills](../dictionary/06-memory-and-steering.md#skill) live here — and the key point is, they're *not* read all the time; they **open only when needed**. This is [Progressive disclosure](../dictionary/06-memory-and-steering.md#progressive-disclosure) in hands-on form.

It's like reference books on a library shelf 📚 — you don't sit down with every book on the table at once, you pull the one you need off the shelf. Keep the heavy stuff (long style guides, rules for special tasks) in skills instead of piling it into AGENTS.md — the agent will pull it in itself at the right moment.

<details>
<summary>💬 In conversation</summary>

🙋 "I'd kept my whole 300-line design-system guide in AGENTS.md, and now the agent is slow."

🧑‍🏫 "Turn it into a skill in `.claude/skills/`. The agent will open the guide only when UI work comes up — the rest of the time the context stays light."

</details>

---

### `.claude/agents/`

The definitions of your own [Subagents](../dictionary/06-memory-and-steering.md#subagent) are kept here — each with its own job, its own scope.

It's like seating different specialists at different desks in an office 👥 — one is only a reviewer, one is only a test-writer. This folder holds the ID card of everyone on that "team," ready to be called in as needed.

<details>
<summary>💬 In conversation</summary>

🙋 "I want a dedicated security reviewer that only looks at auth code."

🧑‍🏫 "Build a subagent in `.claude/agents/` — scoped to security with its own system prompt. After that you just call it."

</details>

---

### `.claude/settings.json`

The project's technical settings — how much permission the agent has for which actions ([Permission mode](../dictionary/03-tools-and-environment.md#permission-mode)), which hook runs at which moment, all written here.

It's like the main fuse box of a house ⚙️ — which room's light comes on, which stays off, all set in one place. It's read every session, so changing a rule here changes the agent's behavior right away.

<details>
<summary>💬 In conversation</summary>

🙋 "I want the agent to ask me every time before it runs `git push`."

🧑‍🏫 "In `.claude/settings.json`, set the permission rule for `git push` to confirm. The agent will then pause before pushing and ask permission."

</details>

---

### `.mcp.json`

The list of which [MCP](../dictionary/03-tools-and-environment.md#mcp) servers your project will talk to lives in this file — like a database, documentation, or browser server.

It's like saving a contact list on your phone 📇 — who to call where when you need them, with the number noted down in advance. The agent consults this list as needed and "calls" the right server.

<details>
<summary>💬 In conversation</summary>

🙋 "I want the agent to run queries directly against our staging database."

🧑‍🏫 "Add the database's MCP server to `.mcp.json`. Once it's on the list, the agent can use it just like a tool."

</details>

---

### `docs/specs/`

The home for the project's [Specs](../dictionary/05-handoffs.md#spec) and [Handoff artifacts](../dictionary/05-handoffs.md#handoff-artifact) — that is, the documents that lay out "what we'll build and how."

It's like keeping a building's blueprints neatly in one specific drawer 📐 — whoever takes up the work later moves forward from the same blueprint. The spec you write today, a new session tomorrow (or some other agent) can just open and get straight to work.

<details>
<summary>💬 In conversation</summary>

🙋 "I want to finish yesterday's half-done feature in a fresh session today."

🧑‍🏫 "Yesterday's spec was in `docs/specs/`, right? If so, in the new session just tell it to read that file — the whole understanding lands in your hands in a single file."

</details>

---

## ⏳ "Read at session start" vs "read when needed"

The most important split among these seven or eight files is this — **which is read every time, and which only when needed**. Grasp this and you've cracked the real game of folder structure.

```mermaid
flowchart TD
    S(["🚀 Session start"]) --> Always["Always enters the context"]
    Always --> A["🧠 AGENTS.md / CLAUDE.md"]
    Always --> B["⚙️ .claude/settings.json"]
    S -.only when needed.-> OnDemand["Pulled in on demand"]
    OnDemand --> C["🎒 .claude/skills/"]
    OnDemand --> D["⚡ .claude/commands/"]
    OnDemand --> E["🤖 .claude/agents/"]
```

It's like packing a school bag 🎒 — you check the **timetable** once every day (the always-read files), but you don't carry **every book** in your bag daily; each day's class gets that day's book (the read-when-needed files). AGENTS.md and settings.json are like the timetable — you glance at them every day. Skills, commands, and subagents are the books — they come down off the shelf only when needed.

And this is exactly where the most important rule comes from: **keep the always-read files small.** The more you pile into AGENTS.md, the more [Attention budget](../dictionary/04-failure-modes.md#attention-budget) gets spent every session — leaving less attention for the actual work. Move the heavy stuff into skills.

🐠 Goldi is nodding along here — "I've got a pinch of room in my head, just enough for the timetable. So I only keep today's book in my bag too — lug around the whole library and I'll forget today's math!"

---

## 🧰 Copy-Paste Starter

Diving into a new project? Copy the little AGENTS.md skeleton below and fill the blanks with your own project. Keep it small — just the everyday essentials:

```markdown
# my-project

A tiny to-do web app. Frontend React, backend Node.

## How to run
pnpm install   # install dependencies
pnpm dev       # start the local server

## How to test
pnpm test      # the full test suite — passing this is mandatory whenever code changes

## Conventions
- Indent: 2 spaces (not tabs)
- Package manager: pnpm only, not npm/yarn
- The big style guide isn't here — it's in .claude/skills/
```

> 📁 The actual copy-it file is here: [templates/AGENTS.md](../templates/AGENTS.md) — and the *full* starter kit for this section's structure (commands, skills, agents, rules, hooks, settings.json), each with an example: [templates/](../templates/README.md)

Notice the last line points to the skills on purpose. Keeping the always-read file trim and the heavy stuff in the read-when-needed place — that habit is the real key to an AI-friendly project.

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: Which files are read at the start of every session?</summary>

**AGENTS.md / CLAUDE.md** and **.claude/settings.json** — these two always enter the context. Skills, commands, and subagents, though, are pulled in only when needed.

</details>

<details>
<summary>Question 2: Why a separate folder for skills — couldn't you just keep it all in AGENTS.md?</summary>

Because a skill **opens only when needed** — that's progressive disclosure. Pile it all into AGENTS.md and the whole thing would be read every session, needlessly spending tokens and attention. Keeping it separate means the right thing opens at the right time.

</details>

<details>
<summary>Question 3: What's the problem if AGENTS.md gets too big?</summary>

It's read in full every session, so a big one spends more **attention budget** each time — leaving less of the agent's attention for the actual work, and errors go up. So move the heavy stuff into skills and keep AGENTS.md small.

</details>

<details>
<summary>Question 4: If you want to build your own slash command, where do you put the file?</summary>

Put a markdown file in `.claude/commands/` — one file = one command, and the file's name is the command's name (e.g., `review.md` → `/review`).

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ In a new project the agent keeps running the wrong test command (it uses `npm test`, but yours is `pnpm test`). What do you write, and where?</summary>

Write the correct test command in **AGENTS.md** — say, `pnpm test` under a "## How to test" section. It's read every session, so the agent won't get it mixed up again.

If you want the same fix on the fly, use the `#` memory shortcut right in the session — `# run tests with pnpm test, not npm` — that etches the line straight into the memory file (remember the `#` from [Hands-On 1](01-cli-commands.md)?).

The key: whatever you "need remembered every time," put it in an always-read file — not in saying it out loud over and over.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick the boxes!*

- [ ] AGENTS.md / CLAUDE.md = the agent's note (read every session)
- [ ] `.claude/commands/` = your own slash commands (one file = one command)
- [ ] `.claude/skills/` = skills, open only when needed (progressive disclosure)
- [ ] `.claude/agents/` = your own subagent definitions
- [ ] `.claude/settings.json` = permissions and hooks (read every session)
- [ ] `.mcp.json` = list of MCP servers (called when needed)
- [ ] `docs/specs/` = a place for specs and handoff artifacts
- [ ] Keep the always-read files (AGENTS.md, settings) small; put the heavy stuff in the read-when-needed place (skills)
- [ ] A big AGENTS.md = more attention budget spent = more errors

---

👉 **Next section:** [Hands-On 3 — Prompting Patterns](03-prompting-patterns.md)

[⬅️ Back to the main page](../README.md)
