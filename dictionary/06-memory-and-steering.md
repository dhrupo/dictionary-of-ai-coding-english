# Section 6 — Memory & Steering 🧭

> How do you get a goldfish-memory 🐠 model to actually "remember" things? And how do you steer
> it down the right path without trashing its context? This section is all about those tricks. 🗺️

[⬅️ Main page](../README.md) · [⬅️ Previous section](05-handoffs.md)

---

### Memory system

A setup that tries to make an agent [stateful](02-sessions-context-turns.md#stateful) across sessions. 🧠💾 During a session it writes information out to the [environment](03-tools-and-environment.md#environment), and at the start of the next session it pulls that back into the [context window](02-sessions-context-turns.md#context-window).

```mermaid
flowchart LR
    S1["Session 1"] -- writes --> F["📁 memory file"]
    F -- reloads next session --> S2["Session 2"]
```

Think of your personal diary 📔 — you jot down what you learned today, and tomorrow morning you read it back and remember again. The model itself is pure Goldi 🐠 ([stateless](02-sessions-context-turns.md#stateless)); this memory layer plays the role of the diary, lending a hint of continuity.

<details>
<summary>💬 In conversation</summary>

🙋 "I keep having to remind it we're on Postgres, not MySQL."

🧑‍🏫 "Set up a memory system — let it write what it learns on the first [turn](02-sessions-context-turns.md#turn) to the [filesystem](03-tools-and-environment.md#filesystem), then reload it at the start of each session. The model itself is [stateless](02-sessions-context-turns.md#stateless); that memory layer is what fakes the continuity."

</details>

---

### AGENTS.md

A file in the [environment](03-tools-and-environment.md#environment) that the [harness](01-the-model.md#harness) pulls into the [context window](02-sessions-context-turns.md#context-window) at the start of every [session](02-sessions-context-turns.md#session) — a standing brief the project hands the agent. 📌

It's like the rules chart pinned to the classroom wall 📋 — always right there in front of everyone. But here's a warning: whatever you put in it costs [tokens](01-the-model.md#token) every single [turn](02-sessions-context-turns.md#turn). So don't pile in things that could just as easily be pulled in on demand via [progressive disclosure](#progressive-disclosure). 🚩

<details>
<summary>💬 In conversation</summary>

🙋 "Why does every session start by burning 4k tokens up front?"

🧑‍🏫 "Take a look at AGENTS.md — someone probably pasted the entire style guide in there, when it really should live behind a [skill](#skill)."

</details>

---

### Progressive disclosure

Loading only as much [context](02-sessions-context-turns.md#context) as the agent needs right now — and leaving a [context pointer](#context-pointer) for the rest. 🎯

Why cram the whole library 📚 into your bag? Just take today's textbook; you can fetch the others when you actually need them. It's a simple idea borrowed from UI design — surface a thing exactly when it's needed, not before.

<details>
<summary>💬 In conversation</summary>

🙋 "Should I just dump the whole style guide into AGENTS.md?"

🧑‍🏫 "No, no — practice progressive disclosure. Turn the style guide into a [skill](#skill), and the agent will pull it in when it's writing components. Remember, AGENTS.md eats tokens on every turn."

</details>

---

### Context pointer

A reference from one document to another, so the agent can pull it into the [context window](02-sessions-context-turns.md#context-window) when it needs to. 👉 This is the building block of [progressive disclosure](#progressive-disclosure).

Like a footnote in a book, or a "see page 50" 🔖 — the full text isn't right here, but you're told exactly where to find it when you need it.

<details>
<summary>💬 In conversation</summary>

🙋 "AGENTS.md is getting huge."

🧑‍🏫 "Most of it should be context pointers, not the full content. Keep the always-on rules inline; turn the deploy runbook and the style guide into skills and leave just a pointer behind."

</details>

---

### Skill

A teachable capability, packaged as a single unit — the instructions and resources for doing some task well, sitting quietly in the [environment](03-tools-and-environment.md#environment) until a [context pointer](#context-pointer) pulls it in on demand. 📦

Like a recipe card 🍳 — you grab the card when you're cooking that dish, you don't carry it around in your hand all day. And don't confuse it with a [tool](03-tools-and-environment.md#tool) — a tool is something the agent *calls*, a skill is something the agent *reads*.

<details>
<summary>💬 In conversation</summary>

🙋 "Where should I keep the deploy runbook?"

🧑‍🏫 "Keep it as a skill — the agent will only pull it in when there's a deploy to do. Put it in AGENTS.md and you'd be burning tokens every turn for something you do once a week."

</details>

---

### Subagent

An [agent](02-sessions-context-turns.md#agent) that another agent spawns with a [tool call](03-tools-and-environment.md#tool-call). It runs in its own session and [context window](02-sessions-context-turns.md#context-window), and when it's done it returns a single [tool result](03-tools-and-environment.md#tool-result). 👶

```mermaid
flowchart TB
    P["🤖 Main agent"] --> S1["👶 Subagent 1"]
    P --> S2["👶 Subagent 2"]
    S1 -. can't spawn more subagents .-x X["❌"]
```

Big brother sends little brother to the shop 🏪 — "go on, just find out the price." Little brother rummages through piles of stuff and comes back with only the one answer that mattered, so big brother never has to deal with the whole noisy crowd. One thing, though — a subagent can't spawn its own subagents; the tree only goes one level deep.

<details>
<summary>💬 In conversation</summary>

🙋 "Grep's results are flooding my context."

🧑‍🏫 "Have a subagent run the search — it'll burn the noise in its own context window and hand you back just the couple of file paths you actually need."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: How does a memory system make Goldi 🐠 "remember"?</summary>

It writes information out to a file during the session, then reloads it into the context window at the start of the next session. The model itself doesn't remember.

</details>

<details>
<summary>Question 2: Why is dumping everything into AGENTS.md a bad idea?</summary>

Because AGENTS.md loads into context every turn — you pay the token cost for whatever you write there, every single time. If it isn't always needed, move it into a skill.

</details>

<details>
<summary>Question 3: Tool vs. Skill, in one line?</summary>

A tool is something the agent **calls** (it does work); a skill is something the agent **reads** (it learns instructions).

</details>

<details>
<summary>Question 4: Why are subagents useful?</summary>

They run heavy/noisy work (like a big search) in a separate context and bring back only the answer that matters — keeping the main context clean.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ Your AGENTS.md has ballooned and every session starts by burning a ton of tokens. Name three terms that fix it.</summary>

- **Progressive disclosure** — keep only what's needed right now.
- **Skill** — move the runbook/style guide into a skill.
- **Context pointer** — keep just a reference in AGENTS.md, not the full content.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick the boxes!*

- [ ] Memory system = writes to a file and reloads it for artificial memory
- [ ] AGENTS.md = a standing brief at session start (costs tokens)
- [ ] Progressive disclosure = load on demand
- [ ] Context pointer = a reference to another doc
- [ ] Skill = something the agent reads to learn (tool ≠ skill)
- [ ] Subagent = heavy work in a separate context, returns one answer

---

[⬅️ Main page](../README.md) · [Next section: Patterns of Work ➡️](07-patterns-of-work.md)
