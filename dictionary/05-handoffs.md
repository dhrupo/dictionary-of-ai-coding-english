# Section 5 — Handoffs 🤝

> What do you do when a session slips into the [dumb zone](04-failure-modes.md#smart-zone)? You start a new session —
> but without letting the previous work go down the drain! This section is about exactly that craft: passing work from one session to the next.

[⬅️ Main page](../README.md) · [⬅️ Previous section](04-failure-modes.md)

---

### Clearing

Ending the current [Session](02-sessions-context-turns.md#session) and starting a brand-new one. Your next message begins with an empty session and an empty [Context window](02-sessions-context-turns.md#context-window). 🧹

It's like wiping a whiteboard completely clean 🧼 — blank board, fresh start, nothing from before left behind.

<details>
<summary>💬 In conversation</summary>

🙋 "It's looping on a failing test."

🧑‍🏫 "Just clear it — open a new session with the plan doc and the test file. No point wrestling with the old, tangled [context](02-sessions-context-turns.md#context)."

</details>

---

### Handoff

Passing [Context](02-sessions-context-turns.md#context) from one [Session](02-sessions-context-turns.md#session) to another — with no way back. 🤝 That's exactly where it differs from [Clearing](#clearing), because clearing passes nothing along at all.

Think of passing the baton in a relay race 🏃‍♂️➡️🏃 — one runner runs their leg, presses the baton into the next runner's hand, and stops. Planner to implementer, or kicking off an [AFK](07-patterns-of-work.md#afk) run — this is how work changes hands.

<details>
<summary>💬 In conversation</summary>

🙋 "The planning session is getting heavy — should I keep going?"

🧑‍🏫 "No, do a handoff. Jot the decisions into a doc, clear, then in a new session read that doc and start implementing."

</details>

---

### Handoff artifact

A document that's the vehicle for a [Handoff](#handoff) — one session writes it, another reads it. 📄

Think of the handover note you write for a coworker before going on leave 📝 — "these tasks are left, these are in that file, these decisions were made." The next person can read it and get straight to work, without ever having to call you.

<details>
<summary>💬 In conversation</summary>

🙋 "How do I split work between a planning agent and an implementing one?"

🧑‍🏫 "Let the planner write a handoff artifact — file paths, decisions, constraints. The implementer's session starts with a pointer to that artifact and treats it as the brief."

</details>

---

### Spec

A [Handoff artifact](#handoff-artifact) that paints the picture of a big job spanning many sessions — *what* is being built, not *how* each session will do it. It evolves as the work moves along. It's built from many [Tickets](#ticket) inside. 📐

Like the blueprint for building a house 🏗️ — it shows what the whole house will eventually look like, but not exactly what a given worker does today. Break the big job into small tickets and run each in its own session.

<details>
<summary>💬 In conversation</summary>

🙋 "Is this all one session?"

🧑‍🏫 "No no, write it as a spec — break it into tickets, run each in its own session. Try to do it all in one [context](02-sessions-context-turns.md#context) and you'll hit the dumb zone halfway through."

</details>

---

### Ticket

A [Handoff artifact](#handoff-artifact) that scopes one session's worth of work. It can stand on its own, or hang under a [Spec](#spec). 🎫 Tickets can block one another, so the order of work falls naturally out of a dependency graph.

Like the individual tasks on a to-do list ✅ — some tasks can't be started until others are done (knead the dough first, then you can roll the bread 🫓).

<details>
<summary>💬 In conversation</summary>

🙋 "Where do I start in the migration spec?"

🧑‍🏫 "Look at the ticket graph — the schema change blocks the backfill, and the backfill in turn blocks the API switch. Pick a leaf and run a session on it."

</details>

---

### Compaction

A [Handoff](#handoff) done in memory: summarizing the previous [Session's](02-sessions-context-turns.md#session) history and starting a new session from that. 🗜️ But it's lossy — some detail gets lost making room.

Like recapping a whole movie to a friend in two lines 🎬 — the main story stays, the little details drop out. So before you compact, write down whatever truly matters in the summary.

<details>
<summary>💬 In conversation</summary>

🙋 "Context is getting heavy, but I still need to get the tests passing."

🧑‍🏫 "Compact before you start — keep what's load-bearing (like the schema decisions) in the summary, drop the exploration."

</details>

---

### Autocompact

[Compaction](#compaction) that the [Harness](01-the-model.md#harness) triggers on its own — when the [Context window](02-sessions-context-turns.md#context-window) is nearly full. 🤖🗜️

Like your phone clearing out old cache by itself when storage fills up 📱 — it doesn't even ask you. Handy, but every now and then something important goes with it.

<details>
<summary>💬 In conversation</summary>

🙋 "It's not remembering what we settled on for the schema earlier."

🧑‍🏫 "An autocompact happened mid-turn — something got lost when that early decision went into the summary. Reload the plan doc, or next time compact by hand so you decide what to keep."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: The difference between clearing and handoff?</summary>

Clearing = wipe everything and start fresh, nothing passes across. Handoff = pass work/decisions to the next session (no way back).

</details>

<details>
<summary>Question 2: The relationship between a spec and a ticket?</summary>

Spec = the blueprint for the whole big job; Ticket = one small piece of it (one session's work). A spec is built from many tickets.

</details>

<details>
<summary>Question 3: What does it mean that compaction is lossy?</summary>

Some detail is lost in the summarizing — so you have to write down the important stuff in the summary first.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ A big migration won't finish in one session. Which terms do you use to plan it?</summary>

- Write the whole thing up as a **spec**.
- Break it into small **tickets**, build a dependency graph.
- Each ticket in its own session; if a session gets heavy, **handoff** or **compaction**; if you get stuck, **clear**.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick the boxes!*

- [ ] Clearing = wipe everything and start fresh
- [ ] Handoff = pass work to the next session (no way back)
- [ ] Handoff artifact = the document that does the passing
- [ ] Spec = the blueprint for a big job
- [ ] Ticket = one session's work; dependency graph
- [ ] Compaction = lossy summary-handoff
- [ ] Autocompact = the harness compacts on its own

---

[⬅️ Main page](../README.md) · [Next section: Memory & Steering ➡️](06-memory-and-steering.md)
