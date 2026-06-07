# Section 7 — Patterns of Work 🛠️

> How do you actually work *with* an agent? Sit beside it and keep watch, or set it loose and go to sleep? 😴
> When should you read the code, and when is "if it runs, it runs"? This final section is about the real patterns of work.

[⬅️ Main page](../README.md) · [⬅️ Previous section](06-memory-and-steering.md)

---

### Human-in-the-loop

A way of working where one or more humans pair up with the agent during a [session](02-sessions-context-turns.md#session) — watching in real time, steering, lending a hand. 👥 The human is present, and active.

Picture a driving instructor sitting beside a learner 🚗 — ready to grab the wheel the moment it's needed. For risky work, like a database migration, watching every step happen right in front of you is just the smart move.

<details>
<summary>💬 In conversation</summary>

🙋 "Should I just run this [AFK](#afk) overnight?"

🧑‍🏫 "No, no — schema migration; keep it human-in-the-loop. I want eyes on every step, so if it backfills from the wrong column I can stop it right away."

</details>

---

### AFK

**Away From Keyboard.** 😴 A way of working where you kick off a [session](02-sessions-context-turns.md#session), leave the agent on its own, and walk away. This is the real speed multiplier of AI coding — you sleep, eat, focus on something else, while a bunch of AFK sessions run side by side.

```mermaid
flowchart LR
    U["😴 You're asleep"] -.while.-> A1["🤖 Agent 1"]
    U -.-> A2["🤖 Agent 2"]
    U -.-> A3["🤖 Agent 3"]
```

Like starting the washing machine at night and going to bed 🧺 — you wake up and the laundry's done. But to do this safely you need a loose [permission mode](03-tools-and-environment.md#permission-mode) and a [sandbox](03-tools-and-environment.md#sandbox). One more thing — it's better not to call this a "background agent"; that name draws attention to the machine, not to the point, which is that the *user* has stepped away.

<details>
<summary>💬 In conversation</summary>

🙋 "I'm running this AFK — three sandboxed agents on the refactor, I'll review the PRs in the morning."

🧑‍🏫 "[Bypass permissions](03-tools-and-environment.md#agent-mode)?"

🙋 "Yep, read-only [filesystem](03-tools-and-environment.md#filesystem), network off."

</details>

---

### Automated check

A deterministic check that runs in the [environment](03-tools-and-environment.md#environment) — tests, type checks, lint, build. ✅/❌ Pass or fail, no opinions. The agent can read the result itself and self-correct.

Like double-checking your sums on a calculator 🧮 — it either matches or it doesn't; there's no "roughly matches." And remember: a flaky (random) test means a *broken* check, not a *missing* one — a check is supposed to be deterministic by design. Every test is an automated check, sure, but not every check is a test.

<details>
<summary>💬 In conversation</summary>

🙋 "On AFK runs the agent keeps producing broken code."

🧑‍🏫 "What automated checks are wired into the sandbox?"

🙋 "Just unit tests."

🧑‍🏫 "Add typecheck and lint — it'll self-correct off those before the PR ever lands."

</details>

---

### Automated review

One agent reviewing another agent's work, often with a different [model](01-the-model.md#model) or [system prompt](02-sessions-context-turns.md#system-prompt). 🤖🔍 It's non-deterministic — it produces an *opinion*, not a verdict of right or wrong.

Like one friend reading another friend's essay and giving feedback ✍️ — "this part's weak, that part's good." Keep the distinction in mind: an [automated check](#automated-check) says right or wrong, while a review gives an opinion.

<details>
<summary>💬 In conversation</summary>

🙋 "The AFK runs are producing more bad PRs."

🧑‍🏫 "Add an automated review step before merge — a different model, a different system prompt, scoped to security and contract changes."

</details>

---

### Human review

The user themselves reading the agent's code and forming an opinion. 👀 Reading the diff or the changed files = review; but reading the agent's *description of what it did* is not review — a description isn't the real thing.

Like tasting the food yourself before you eat it 🥄 — it's not enough for the cook to say "it turned out great," taste it yourself. And when someone says "code review," there's no telling whether a human did it or it was [automated](#automated-review) — so it's best to say clearly which one you mean.

<details>
<summary>💬 In conversation</summary>

🙋 "I did a human review of the AFK output."

🧑‍🏫 "Did you read the diff, or just the summary?"

🙋 "The diff. The summary said it deleted dead code — turned out the function was being called from a generated file."

</details>

---

### Vibe coding

A way of working where the user accepts the agent's code without [human review](#human-review). 😎 The diff is treated as a black box — no need to look inside, as long as the program runs.

Like cooking without looking at the recipe — "if it tastes good, it's good!" 🍲 Sometimes it works out, but in critical places (like login or security) vibe coding blind is dangerous. And drop one misconception — "vibe coding" doesn't mean "bad AI code"; it describes a *style* of reviewing, not the quality of the code.

<details>
<summary>💬 In conversation</summary>

🙋 "Did you read what changed in the auth flow?"

🧑‍🏫 "I vibe coded it — login still works, that's all I checked."

🙋 "Read the diff before you push — vibing on auth is exactly how secrets leak into the logs."

</details>

---

### Design concept

A shared understanding of what's being built — a picture held together in the user's and the agent's heads, which is not the same as any one file or doc. 💡 The conversation, the [handoff artifact](05-handoffs.md#handoff-artifact), the code — they're all just attempts to capture that understanding, none of them *is* it.

Like two people having the same picture of a story in their heads before they write it together 📖 — if the pictures don't match, then however beautifully you write, the story's bound to come out a mess.

<details>
<summary>💬 In conversation</summary>

🙋 "It's writing exactly what I said, and it's still coming out wrong."

🧑‍🏫 "Your design concept hasn't lined up yet — it's filling the gaps with its own guesses. Talk through cancellation, refund, partial fulfilment — all of it — until you two are in sync, then let it write the [spec](05-handoffs.md#spec)."

</details>

---

### Grilling

A technique for building up a [design concept](#design-concept): the agent "interrogates" the user Socratic-style, one question at a time, offering a recommendation with each. 🔥 No [handoff artifact](05-handoffs.md#handoff-artifact) gets written until the understanding is solid.

A good doctor asks a barrage of questions before prescribing anything 🩺 — "since when? what kind of pain? what else happens?" Grilling is just like that — putting the brakes on the rush to write code so you can surface every detail first. (Fun fact: this very dictionary started with exactly this kind of grilling. 😉)

<details>
<summary>💬 In conversation</summary>

🙋 "It just wrote the spec straight off and got the cancellation logic wrong."

🧑‍🏫 "Have it grill you first — make it ask about partial cancel, refund, timing, then let it write anything. Fixing it in conversation is far cheaper than fixing it in code."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: Human-in-the-loop vs. AFK — when do you use which?</summary>

For risky work (schema migration, auth), **human-in-the-loop**. For safe, repetitive work, **AFK** (with a sandbox + loose permissions).

</details>

<details>
<summary>Question 2: Automated check vs. Automated review?</summary>

Check = deterministic, pass/fail (tests, lint). Review = a non-deterministic opinion (one agent reviewing another).

</details>

<details>
<summary>Question 3: What does vibe coding actually mean?</summary>

Accepting code **without human review** — it describes a *style* of reviewing, not the quality of the code.

</details>

<details>
<summary>Question 4: Why grill before writing code?</summary>

Because the design concept needs to line up first — fixing a mistake in conversation is far cheaper than fixing it in code.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ You're going to run an AFK job overnight and check it in the morning. Which terms keep the quality up?</summary>

- **Automated check** (test + typecheck + lint) — the agent self-corrects.
- **Automated review** — a separate agent's opinion before merge.
- In the morning, **human review** — read the actual diff, not just the summary!
- Avoid **vibe coding** on the risky parts.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick the boxes!*

- [ ] Human-in-the-loop = human present, steering in real time
- [ ] AFK = left to run alone (sandbox + permissions are essential)
- [ ] Automated check = deterministic pass/fail
- [ ] Automated review = an agent's opinion
- [ ] Human review = reading the diff yourself (not the summary)
- [ ] Vibe coding = accepting without review
- [ ] Design concept + Grilling = lining up the understanding before the code

---

🎉 **Congratulations!** You've finished the whole dictionary. The words of AI coding are no longer a mystery. 🚀

👉 **Now what?** You've learned the words — time to put them to work: [🎓 What next?](08-what-next.md)

[⬅️ Back to the main page](../README.md)
