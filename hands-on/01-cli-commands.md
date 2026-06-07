# Hands-On 1 — CLI Command Guide 🖥️

> You're chatting with the agent in the terminal when it suddenly hits you — "How do I start over? How do I stop it? How do I switch the model?" 🤔
> All these little instructions are CLI commands. This section is a hands-on tour of the everyday commands in Claude Code and Codex.

[⬅️ Main page](../README.md) · [⬅️ Last section of Part 1](../dictionary/08-what-next.md)

> ⏰ **Last verified: June 2026.** CLI tools change fast — when in doubt, check the official docs:
> [Claude Code docs](https://code.claude.com/docs) · [Codex docs](https://developers.openai.com/codex)

---

### Slash command

An instruction that starts with `/` and is caught and run by the [Harness](../dictionary/01-the-model.md#harness) itself — not the [Model](../dictionary/01-the-model.md#model).

Think of the buttons on a TV remote 📺 — when you press the channel button, you're not talking to the show, you're talking to *the device*. A slash command works the same way: the words never reach the agent's ears, they go to the harness, and the harness is the one that tidies up the session, stops it, or starts it fresh.

<details>
<summary>💬 In conversation</summary>

🙋 "I typed `/clear`, but the model didn't even understand it meant 'clear'!"

🧑‍🏫 "Of course it didn't — that's a slash command, it never reaches the model at all. The harness catches it and wipes the context. If you want to tell the model something, just write it in a plain sentence."

</details>

---

### `/init`

The agent scans your whole project and builds a memory file (CLAUDE.md or [AGENTS.md](../dictionary/06-memory-and-steering.md#agentsmd)) — noting down what lives where and how everything runs.

It's like walking into a new home, looking around, and jotting a quick note 🏠 — "kitchen's over here, fuse box's over there." Once it's made, you don't have to explain everything from scratch at the start of every session.

<details>
<summary>💬 In conversation</summary>

🙋 "In a new repo the agent knows nothing — I have to explain everything every single time."

🧑‍🏫 "Just run `/init` once — it scans the whole project and builds you an AGENTS.md. After that it knows the layout on its own."

</details>

---

### `/clear`

The [Clearing](../dictionary/05-handoffs.md#clearing) button — one press and the entire ongoing conversation is wiped, so you start completely fresh.

It's like wiping a whiteboard clean 🧽 — everything that was written vanishes, and a blank board is in front of you. When the old work and the new work have nothing to do with each other, this is the cleanest possible start.

<details>
<summary>💬 In conversation</summary>

🙋 "The previous feature is done, now I'm hunting a completely separate bug."

🧑‍🏫 "Then go ahead and hit `/clear` — dragging the old context along will just burn tokens and leave the agent confused."

</details>

---

### `/compact`

The [Compaction](../dictionary/05-handoffs.md#compaction) button — instead of wiping everything, it neatly summarizes the conversation so far and frees up room. Codex uses the same name for it: `/compact`.

It's like writing only the decisions on a single page at the end of a long meeting 📝 — the fine details drop away, the gist stays. When a session has grown long but you don't want to lose the thread, this is the one you want.

<details>
<summary>💬 In conversation</summary>

🙋 "The session has gotten really long and the agent is slowing down — but I don't want to explain everything from the start again."

🧑‍🏫 "Not `/clear` — use `/compact`. It won't wipe everything, it keeps the summary — the thread stays, and you free up room too."

</details>

**🎬 See it in the terminal:** `/compact` never reaches the model — the harness catches it, compresses the context, and the thread survives —
<p align="center">
  <img src="../assets/gifs/slash-commands.gif" alt="The harness catching /compact and compressing the context, thread intact" width="560">
</p>

---

### `/resume`

Bringing back an old [Session](../dictionary/02-sessions-context-turns.md#session) you'd closed and picking up exactly where you left off.

It's like restarting a movie you'd paused halfway through 🎬 — you don't have to watch from the beginning. The work you left unfinished yesterday, today you drop right back into that conversation with a single command.

🐠 Goldi says — "I've only got a three-second memory, but if I had `/resume`, even I could find where I stopped yesterday!" Just pick the right one from the list of sessions.

<details>
<summary>💬 In conversation</summary>

🙋 "I want to finish the refactor I half-did last night, but I already closed that conversation and left."

🧑‍🏫 "Run `/resume` — it'll show a list of old sessions, and when you pick yesterday's, it comes back with the whole previous context."

</details>

---

### `/rewind`

Going back to a checkpoint — like a time machine that takes the conversation or the code back to some earlier, safe moment. ⏪

It's like restarting a game from an earlier save point 🎮 — if something goes wrong, you return to the last good state. As a command, knowing just this much is enough; to understand the full idea, see [Checkpoint / Rewind](05-new-terms.md#checkpoint--rewind).

<details>
<summary>💬 In conversation</summary>

🙋 "The agent has messed everything up over the last three steps!"

🧑‍🏫 "Use `/rewind` — go back to the checkpoint from before the trouble started, then give fresh instructions."

</details>

---

### `/model`

Switching the [Model](../dictionary/01-the-model.md#model) for the current session — swapping between a small-fast model and a big-smart one.

It's like changing gears in a car ⚙️ — a small model on the easy stretches (fast and cheap), a big model on the hard climbs (slow but powerful). More on this cost-versus-capability trade-off is coming in `06-cost.md`.

<details>
<summary>💬 In conversation</summary>

🙋 "I feel like I'm wasting money burning a big model on a simple rename."

🧑‍🏫 "Drop down to the small one with `/model` — it's plenty for this job. When a tricky design comes up, you can climb back to the big one."

</details>

---

### `/agents`

Viewing your [Subagents](../dictionary/06-memory-and-steering.md#subagent), creating new ones, or editing the old ones.

It's like keeping separate people for separate jobs in an office 👥 — one only does reviews, one only writes tests. With this command you organize that "team."

<details>
<summary>💬 In conversation</summary>

🙋 "I have to write the same long instruction for every review."

🧑‍🏫 "Build a reviewer subagent with `/agents` — its own system prompt, its own scope. After that you just call it."

</details>

---

### `#` (memory shortcut)

If you put `#` right at the start of a line, whatever follows goes straight into the [Memory system](../dictionary/06-memory-and-steering.md#memory-system) — meaning it gets added to the file that remembers things permanently.

It's like sticking a sticky note on the fridge 📌 — "out of milk, need to buy." Instead of keeping it in a fleeting conversation, you write it down for good, so it sticks around for the next session too.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent keeps forgetting that we indent with spaces, not tabs."

🧑‍🏫 "Write `# always indent with spaces` — that way it gets etched into the memory system, and you won't have to remind it every session."

</details>

---

### ESC (stopping)

Stopping the agent partway through a running [Turn](../dictionary/02-sessions-context-turns.md#turn). And if you press **ESC twice** in a row, you can go back to the previous turn and give fresh instructions.

It's like slamming the brakes in a car 🛑 — the moment you see it heading the wrong way, stop it right then, don't wait until it's driven the whole road. When the agent misunderstands and runs off in the wrong direction, this is your most important button.

<details>
<summary>💬 In conversation</summary>

🙋 "It's started editing the wrong file — how do I stop it?"

🧑‍🏫 "Press ESC, it'll stop instantly. And if you also want to change the wrong instruction, press ESC twice to go back to the previous turn and rewrite it."

</details>

**🎬 See it in the terminal:** spot it editing the wrong file, press ESC and the turn stops midway, then point it at the right file and it's back on track —
<p align="center">
  <img src="../assets/gifs/esc-interrupt.gif" alt="The agent heading into the wrong module, stopping on ESC, then back on track after a correction" width="560">
</p>

---

### Plan mode (shift+tab)

A mode turned on with `shift+tab`, where the agent first lays out a plan and touches no files — coding starts only once you approve the plan. Its close relative is [Grilling](../dictionary/07-patterns-of-work.md#grilling) — both nail down the understanding before any code.

It's like a mason showing you the blueprint before laying a single brick 📐 — "here's the plan, all good?" Only once you agree does the work begin. See the full idea at [Plan mode](05-new-terms.md#plan-mode).

<details>
<summary>💬 In conversation</summary>

🙋 "It's a big feature, and I'm afraid the agent will write a lot of code in the wrong direction."

🧑‍🏫 "Go into plan mode with `shift+tab` — it'll show only the plan first, touch no files. Let it write code only once you like the plan."

</details>

**🎬 See it in the terminal:** plan mode lays out the steps first and won't touch a single file until you approve —
<p align="center">
  <img src="../assets/gifs/plan-mode.gif" alt="Plan mode showing a step-by-step plan, files untouched" width="560">
</p>

---

### `!` (shell prefix)

If you put `!` at the start of a line, what follows runs directly as a terminal command — you run it yourself, without telling the agent. It's really the human-driven version of a [Tool call](../dictionary/03-tools-and-environment.md#tool-call).

It's like grabbing the remote control with your own hand instead of getting the agent to do it 🖐️ — you type `!git status`, and the result is right there in front of you. To check something quickly, this beats waiting on the agent.

<details>
<summary>💬 In conversation</summary>

🙋 "I just want to see which files changed — no need to make the agent do it."

🧑‍🏫 "Type `!git status` — it runs straight in the shell, no agent turn spent. You could call it a tool call you run by hand."

</details>

---

### Codex commands

Codex has plenty of commands too, a few just named a little differently: `/new` (= Claude's `/clear`, start fresh), `/review` (code review), `/approvals` (= changing the [Permission mode](../dictionary/03-tools-and-environment.md#permission-mode)). And `/init`, `/compact`, `/model` — these do the same thing in both places.

It's like remote controls from two different brands 🎛️ — the labels on the buttons differ a little, but the jobs are mostly the same. Learn one and the other is easy to find your way around.

<details>
<summary>💬 In conversation</summary>

🙋 "I came over to Codex and there's no `/clear` — so how do I start fresh?"

🧑‍🏫 "In Codex it's called `/new`. And to change how strict the permissions are, use `/approvals` — that's the permission mode. But `/compact` and `/model` are there under the very same names."

</details>

---

## 🔁 At a glance: Claude Code ↔ Codex

| Task | Claude Code | Codex | Part 1 term |
|---|---|---|---|
| Start fresh | `/clear` | `/new` | [Clearing](../dictionary/05-handoffs.md#clearing) |
| Summarize the conversation | `/compact` | `/compact` | [Compaction](../dictionary/05-handoffs.md#compaction) |
| Build a memory file | `/init` | `/init` | [AGENTS.md](../dictionary/06-memory-and-steering.md#agentsmd) |
| Switch the model | `/model` | `/model` | [Model](../dictionary/01-the-model.md#model) |
| How strict the permissions are | permission mode | `/approvals` | [Permission mode](../dictionary/03-tools-and-environment.md#permission-mode) |

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: Who actually catches a slash command — the model or the harness?</summary>

The **harness** catches it, not the model. An instruction starting with `/` never even reaches the model — the harness runs it itself (wiping the session, stopping it, and so on).

</details>

<details>
<summary>Question 2: `/clear` vs `/compact` — what's the difference?</summary>

`/clear` = wipe everything and start completely fresh (nothing remains). `/compact` = don't wipe the conversation, keep the summary and free up room (the thread survives).

</details>

<details>
<summary>Question 3: When is plan mode useful?</summary>

On big or risky work — the agent shows only a plan first and touches no files. Coding starts only once you like the plan, so the risk of a lot of code being written in the wrong direction goes down.

</details>

<details>
<summary>Question 4: In Codex, what's the equivalent of Claude's `/clear`?</summary>

`/new` — the job is the same (start fresh), just the name is different.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ The chat has gotten messy, but you don't want to lose the decisions made so far — what command sequence do you run?</summary>

1. First, etch the important decisions into the memory system with `#` (e.g., `# the payment flow will use Stripe`).

2. **Then** run `/compact` (keep the summary, free up room) — or `/clear` if you want a completely fresh start.

The key: put whatever you don't want to lose into a permanent place first, and only then give the wipe/summarize command.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick the boxes!*

- [ ] Slash command = caught by the harness, not the model
- [ ] `/init` = scans the project and builds a memory file
- [ ] `/clear` = wipe everything, start fresh
- [ ] `/compact` = keep the summary, free up room
- [ ] `/resume` = bring back an old session
- [ ] `/rewind` = return to a checkpoint (time machine ⏪)
- [ ] `/model` = switch the model (cost vs capability)
- [ ] `/agents` = view/build subagents
- [ ] `#` = jot into the memory system
- [ ] ESC = stop a running turn (twice = go back to the previous turn)
- [ ] Plan mode (shift+tab) = plan first, code later
- [ ] `!` = run a shell command directly (a human-driven tool call)
- [ ] Codex: `/new` = `/clear`, `/approvals` = permission mode

---

👉 **Next section:** [Hands-On 2 — AI-Friendly Folder Structure](02-folder-structure.md)

[⬅️ Back to the main page](../README.md)
