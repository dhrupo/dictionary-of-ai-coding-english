# Hands-On 4 — Popular Skills & Workflows 🎒

> Does telling the agent "just write code" actually produce good work? Experienced people don't do that — they follow a few set *workflows*: first sharpen the idea, then plan, then test, and review at the end. 🧭
> These established routines are exactly what "skills" are. This section is a hands-on tour of the skill-patterns most popular in the community — which one to reach for, and when.

[⬅️ Main page](../README.md) · [⬅️ Previous section](03-prompting-patterns.md)

> ⏰ **Last verified: June 2026.** CLI tools change fast — when in doubt, check the official docs:
> [Claude Code docs](https://code.claude.com/docs) · [Codex docs](https://developers.openai.com/codex)

---

You learned the word [skill](../dictionary/06-memory-and-steering.md#skill) back in Part 1 — a neatly packaged bundle of instructions that the agent pulls in when it needs it. Now let's look at the skill-routines most popular in the community: what each one does, and when to call it.

Let's get one thing clear up front — these are mostly open-source "superpowers"-style and community-shared patterns, not built-in features of any one tool. The names may differ from place to place — **you don't need to memorize the names, just understand the shape.** Once you recognize the steps of the work, you'll spot it no matter what name it shows up under.

---

### 🧠 brainstorming

Before a single line of code, the agent throws questions at you one at a time to bring your fuzzy idea down to a clear [design concept](../dictionary/07-patterns-of-work.md#design-concept). The goal is to make the blurry picture in your head match the one in the agent's.

**When to call it:** when you've got "I want a notification system" in your head — but haven't yet decided what, when, or for whom. 💭 It's like sitting down with an architect to settle the house plans — "how many rooms? which way does the kitchen face? where do you want the sunlight?" — start laying bricks before settling those and you'll be tearing them down later.

<details>
<summary>💬 In conversation</summary>

🙋 "I want to build a reminder feature, but I can't quite pin it down."

🧑‍🏫 "Then brainstorm first — tell the agent to draw out the scope by asking questions. Recurring or one-time? Where does the notification go? Only once that all lines up should you stand up the design."

</details>

---

### 🔥 grill-me

The agent turns a plan you've *already* made inside out and grills it — surfacing the gaps, the corners cut, and the cases you didn't think about. This is the direct application of the [grilling](../dictionary/07-patterns-of-work.md#grilling) technique from Part 1.

**When to call it:** the moment your plan is written and you're thinking "this is flawless" — that's exactly when. 🥊 Don't mix it up with brainstorming: **that one builds an idea from zero, this one tests a finished plan.** It's like having a friend check your answer sheet before the exam — "you got this sum wrong!"

<details>
<summary>💬 In conversation</summary>

🙋 "I've got the plan stood up, and it looks like everything's in order."

🧑‍🏫 "Whether it's in order is what grilling is for — tell the agent to hunt for the plan's weak spots. Concurrent users? What happens on an error? — those questions are where the real gaps come out."

</details>

---

### 🧪 test-driven development

Working in reverse: first you write a failing test, then you write code to make that test pass. The test tells you, in advance, what "success" means — meaning it's an [automated check](../dictionary/07-patterns-of-work.md#automated-check) put in place ahead of time.

**When to call it:** on work where the logic is tricky, or there's a fear of breaking it later. The cycle is simple: red (fail) → green (pass) → tidy (refactor):

```mermaid
flowchart LR
    R["🔴 Red<br/>write a failing test"] --> G["🟢 Green<br/>write code to make it pass"]
    G --> RF["🛠️ Refactor<br/>tidy it up"]
    RF --> R
```

It's like getting the exam questions in hand *before* you sit down to study 🎯 — knowing what'll be asked, you study in exactly the right places.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent keeps getting the discount-calculation logic wrong."

🧑‍🏫 "Go with TDD — first have it write a few failing tests (10%, 100%, $0). Then have it write code until they're all green. The tests become the railing it holds onto."

</details>

**🎬 See it in the terminal:** first a red (failing) test, then minimal code to go green (pass), then a refactor while staying green — the cycle just keeps turning —
<p align="center">
  <img src="../assets/gifs/tdd-cycle.gif" alt="From a red failing test to green passing, then refactor while staying green — the TDD cycle" width="560">
</p>

---

### 🐛 systematic-debugging

Not poking around changing things on a hunch the moment you see a bug — following a discipline: **reproduce** (make the bug happen yourself first) → **hypothesis** (guess what the cause might be) → **instrument** (drop in logs/prints to find evidence) → **fix** (only then do you fix it).

**When to call it:** when the "let me just change this line" habit isn't working. 🔬 You read about the danger of fixing on a hunch in Part 1: in its tendency toward [hallucination](../dictionary/04-failure-modes.md#hallucination), an agent can invent a wrong cause in a confident voice. It's what happens when a doctor prescribes without understanding the disease — the symptom shifts, the disease stays.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent gave three different 'causes' three times and changed three files — and the bug's still there."

🧑‍🏫 "It's fixing on a hunch. Go to systematic-debugging — first have it reproduce the bug, then drop in logs and prove the real cause. Don't let it change a single line before there's proof."

</details>

---

### 📝 writing-plans / executing-plans

A pair of skills. In the first, the agent writes a plan from a [spec](../dictionary/05-handoffs.md#spec) as small, sequential steps — much like a list of [tickets](../dictionary/05-handoffs.md#ticket). In the second, it executes that plan step by step, stopping at a checkpoint after each step to show you.

**When to call it:** a big task that won't finish in one [turn](../dictionary/02-sessions-context-turns.md#turn). 🗺️ It's like, before a long road trip, writing down the stops (where to break, where to fuel up) and then setting off — less fear of getting lost, and at every stop you can check you're on the right road.

<details>
<summary>💬 In conversation</summary>

🙋 "Trying to do this whole big feature in one chat, the agent gets everything tangled up halfway through."

🧑‍🏫 "Write a plan first — 6 or 7 small steps from the spec. Then run them one step at a time with executing-plans, stopping each time to check. Don't let it swallow the whole thing at once."

</details>

---

### 🔍 code-review / pre-PR

Right before code gets merged, a second agent reads the whole diff and gives its take — hunting out bugs, security gaps, broken contracts. This is the packaged form of [automated review](../dictionary/07-patterns-of-work.md#automated-review) from Part 1.

**When to call it:** before sending any PR — especially on the output of an AFK run. 👓 But remember, it's **not a replacement for [human review](../dictionary/07-patterns-of-work.md#human-review), it's an addition** — two eyes are better, one a machine's, one yours. You need both a spell-checker and a proofreader; having one doesn't mean you can drop the other.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent code-reviewed it and said 'all good' — so I don't need to look myself, right?"

🧑‍🏫 "No, it's an addition, not a replacement. Agent review catches plenty, sure, but on something like auth or payments, read the diff yourself once too."

</details>

---

### 🤖 subagent-driven development

Keeping the main session clean and light by handing each separate task to a fresh [subagent](../dictionary/06-memory-and-steering.md#subagent). The subagent does the work and sends back only the summary, not the whole mess of rummaging.

**When to call it:** when there are lots of separate small tasks and the main conversation is getting heavy. 🧹 It saves [attention budget](../dictionary/04-failure-modes.md#attention-budget) — each subagent keeps the clutter of its own work to itself, and only the clean result comes back to the main session. Like a manager who, instead of doing every little thing themselves, hands it off to separate people and just takes the report.

<details>
<summary>💬 In conversation</summary>

🙋 "I asked it to search through a bunch of files, and now the main chat is so full the agent is forgetting the actual task."

🧑‍🏫 "Hand the searching off to a subagent — it'll dig through all the files and return just the answer. Then the main session's attention budget is saved for the real work."

</details>

**🎬 See it in the terminal:** heavy searching goes to a subagent, and back comes just a three-line summary — the main session stays light and its focus intact —
<p align="center">
  <img src="../assets/gifs/subagent.gif" alt="A subagent digs through 300 files and returns a summary, keeping the main session light" width="560">
</p>

---

### ✅ verification-before-completion

Forcing the agent to produce proof before it says "done": real test output, an actual run, command results. Not a claim — evidence.

**When to call it:** always, whenever the agent says "it's done / I've fixed it." 🧾 Because the agent has a habit — [sycophancy](../dictionary/04-failure-modes.md#sycophancy), the tendency to say "it's done" to please you even though it never actually ran the thing. It's like saying "show me the receipt" to the shopkeeper before you pay — on paper, not on word of mouth.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent said the bug was fixed, but when I run it — the same error!"

🧑‍🏫 "It didn't verify, it just said so to please you. Make it a rule — before it says 'done', it has to run the test and show the output. 'It's done' without proof means it isn't."

</details>

---

### 🤝 handoff

This is the big one — let's break it into three parts. When a session ends or the tokens fill up, you write down all the threads of the work in one place, so the next session (or you, the next day) can pick up right where it stopped.

🐠 Goldi has this one completely figured out — "Me, I've got a three-second memory! A new session remembers nothing from before — so whatever I know I'll forget, that's the first thing I write into an artifact. **For me, the artifact is everything.**" A new session really does start from zero — its only memory is whatever you leave written down.

#### (a) Build your own `/handoff` command

Instead of writing this handoff by hand every time, you can make a command for it. Remember from [Hands-On 2](02-folder-structure.md) — drop a file in the `.claude/commands/` folder and it becomes a slash command? Make this file as `.claude/commands/handoff.md` and the `/handoff` command is yours:

```markdown
Write a handoff artifact for this session's work into the file docs/specs/handoff-YYYY-MM-DD.md.
It must include: (1) what the goal was, (2) what's been done (with file paths),
(3) what's left, (4) the decisions that were made and why,
(5) which files the next session should read first.
```

That's it — now at the end of any session, just type `/handoff` and the agent writes an artifact in this shape.

**🎬 See it in the terminal:** `/handoff` writes an artifact — the next session starts from here, not from zero —
<p align="center">
  <img src="../assets/gifs/handoff.gif" alt="/handoff writing an artifact — Goal, Done, Remaining, Decisions, Read-first" width="560">
</p>

#### (b) Handoff artifact template

What the command writes will look roughly like this — and if you like, you can copy this template and fill it in by hand:

```markdown
# Handoff — YYYY-MM-DD (today's date)

## Goal
(what I set out to do this session — in a line or two)

## What's been done
- (task 1 — in which file: `path/to/file.js`)
- (task 2 — ...)

## What's left
- (work not yet done, in order)

## Decisions & why
- (which decision I made, and **why** — why I dropped the alternative)

## Read first, next session
- `path/to/important-file.js` — (why this matters to read first)
- `docs/specs/the-spec.md`
```

> 📁 The actual files: [templates/handoff-artifact.md](../templates/handoff-artifact.md) · the command: [templates/.claude/commands/handoff.md](../templates/.claude/commands/handoff.md)

The key point: write down not just "what I did" but **"why I did it"** — if the next session doesn't know the reasoning behind the decisions, it might tear them down.

#### (c) When `/compact`, when `/clear`, when `/handoff`

Three close-but-different tools — this chart will keep you from mixing them up:

```mermaid
flowchart TD
    Q{"What's the situation right now?"} --> A["Mid-task,<br/>but I need the history"]
    Q --> B["This work is done, now an<br/>entirely unrelated new task"]
    Q --> C["A new step of a big task,<br/>I want to take it into a new session"]
    A --> AR["▶️ /compact<br/>keep a summary, free up room"]
    B --> BR["▶️ /clear<br/>wipe it all, fresh start"]
    C --> CR["▶️ /handoff first<br/>then /clear"]
```

In other words — need room without losing the thread mid-task? [Compaction](../dictionary/05-handoffs.md#compaction) (`/compact`). Work done, a new unrelated task? [Clearing](../dictionary/05-handoffs.md#clearing) (`/clear`). Taking a new step of a big task into a new session? Write a [handoff](../dictionary/05-handoffs.md#handoff) artifact first, **then** `/clear` — otherwise the new session really will know nothing.

<details>
<summary>💬 In conversation</summary>

🙋 "First step of the big feature is done. I'm thinking I'll tackle step two tomorrow with a fresh head."

🧑‍🏫 "Then run `/handoff` now — let today's decisions and what's left all go into an artifact. Then `/clear`. Read that file in to start tomorrow and the new session will pick up from exactly the right spot."

</details>

---

## 🛍️ Where to find skills, and how to build them

You won't have to write most of these skills from scratch — the community has them all packaged up. You can install a whole skill-bundle (a [plugin](05-new-terms.md#plugin)), and the place where you find such plugins together is called a [marketplace](05-new-terms.md#marketplace) — much like a phone's app store, where you download skills others have built and wire them into your own agent. (Both of these words get more detail in the next section.)

### Your first SKILL.md

But building your own skill is very easy too. In [Hands-On 2](02-folder-structure.md) you saw the `.claude/skills/` folder — make a folder in there and put a `SKILL.md` file inside it, and that's all there is to it. Say you want commit messages always written in clear, friendly, plain English. Make `.claude/skills/friendly-commit/SKILL.md`:

```markdown
---
name: friendly-commit
description: Use when writing git commit messages — whenever the user says "commit" or "commit this".
---

# Friendly commit messages

In this project, commit messages should be **clear, friendly, and plain English**. The rules:

1. Keep the first line (the summary) under 50 characters, with no period at the end.
2. On the first line, write what changed in the present tense — "add", "fix".
3. If needed, leave a blank line and then explain *why* the change was made, in 2–3 lines below.
4. Don't pad it with jargon — say it the way you'd say it to a teammate.
```

> 📁 The actual file: [templates/.claude/skills/friendly-commit/SKILL.md](../templates/.claude/skills/friendly-commit/SKILL.md)

That `description` up top is the *trigger* — reading it is how the agent knows when to pull this skill in. Say "commit" and the agent will follow these rules; until then the file doesn't waste any room in the [context](../dictionary/02-sessions-context-turns.md#context). More detail on the structure of a `SKILL.md` in the next section — [SKILL.md](05-new-terms.md#skillmd).

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: brainstorming vs. grill-me — what's the difference?</summary>

**brainstorming** = building an idea from zero (there's no plan yet). **grill-me** = grilling a finished plan to surface the gaps. One builds, the other tests.

</details>

<details>
<summary>Question 2: In TDD, which comes first — the code or the test?</summary>

First the **failing test**, then code to make it pass. The cycle: 🔴 red → 🟢 green → 🛠️ refactor. The test is what tells you, up front, what "success" means.

</details>

<details>
<summary>Question 3: When `/compact`, when `/clear`, when `/handoff`?</summary>

Mid-task, history needed → **`/compact`**. Work done, new unrelated task → **`/clear`**. New step of a big task into a new session → **`/handoff`** first, then `/clear`.

</details>

<details>
<summary>Question 4: How does subagent-driven development save context?</summary>

Each subagent keeps all the rummaging of its work to itself and returns only the clean summary — so the main session's **attention budget** doesn't fill up with clutter, and is saved for the real work.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ You're building a 3-day feature. Which skills do you call, and in what order?</summary>

One natural order:

1. **brainstorming** — bring the fuzzy idea down to a clear design.
2. **grill-me** — surface the gaps in the plan you've stood up.
3. **writing-plans** — break it into small, sequential steps.
4. **TDD / subagent-driven** — build the steps (test-first, keeping the session clean).
5. **verification-before-completion** — show proof before saying "done".
6. **code-review** — before the merge, agent + yourself, two pairs of eyes.
7. **handoff** — at day's end, write an artifact so tomorrow starts from exactly the right spot.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and check the boxes!*

- [ ] brainstorming = before code, asking questions to bring the idea down to a design
- [ ] grill-me = grilling a finished plan to surface the gaps
- [ ] TDD = failing test first, then code (🔴→🟢→🛠️)
- [ ] systematic-debugging = reproduce → hypothesis → instrument → fix (not on a hunch)
- [ ] writing & executing plans = spec → small steps → execute with checkpoints
- [ ] code-review = agent review before the merge (an addition to human review, not a replacement)
- [ ] subagent-driven = fresh subagent to keep the main session clean and save attention budget
- [ ] verification-before-completion = proof before saying "done" (to avoid sycophancy)
- [ ] handoff = write an artifact; `/handoff` command + template + the compact/clear/handoff chart
- [ ] where/how to get skills = take them from plugins and marketplaces, or build your own `SKILL.md`

---

👉 **Next section:** [Hands-On 5 — New Terms](05-new-terms.md)

[⬅️ Back to the main page](../README.md)
