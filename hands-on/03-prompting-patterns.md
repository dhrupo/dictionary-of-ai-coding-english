# Hands-On 3 — Prompting Patterns ✍️

> The agent is working, but it keeps getting things wrong — and you're thinking, "This thing is dumb!" 🤔
> A lot of the time the fault isn't the agent's; it's the prompt's. *What* you ask for and *how* you ask for it — change just a few small habits and the agent suddenly gets a whole lot smarter. This section is the hands-on guide to those prompt-writing patterns.

[⬅️ Main page](../README.md) · [⬅️ Previous section](02-folder-structure.md)

---

### Give the file path

The gist: tell the agent, right in the prompt, exactly which file and which spot the problem is in. Don't make it go hunting — send it straight to the address.

```markdown
❌ **Bad:** fix the login bug

✅ **Good:** in `src/auth/login.js`, `validateUser()` returns true even for an empty password — fix it
```

It's like a letter with no address ✉️ — say "just give it to someone in Dhaka" and the letter will never arrive. Give the file path and the agent actually reads that file, which builds [contextual knowledge](../dictionary/04-failure-modes.md#contextual-knowledge) — facts it has seen with its own eyes, not guesses. Leave the address out and the agent ends up guessing at the project's structure, which lands it in [hallucination](../dictionary/04-failure-modes.md#hallucination) — inventing names for files or functions that don't exist.

<details>
<summary>💬 In conversation</summary>

🙋 "I asked the agent to fix login, and it's looking for a file called `auth.py` — we don't even have that!"

🧑‍🏫 "It's guessing because you didn't give it the address. Put the real path in the prompt — `validateUser()` in `src/auth/login.js`. Then it'll read the file first and start from there, not from thin air."

</details>

**🎬 See it in the terminal:** with no address in the prompt, the agent rummages through 214 files and touches the wrong one; give it the file path and it's one correct fix in one file —
<p align="center">
  <img src="../assets/gifs/bad-good-prompt.gif" alt="With an addressless prompt the agent flails; with the file path it lands the right fix in one line" width="560">
</p>

---

### Paste the whole error

The gist: when something breaks, don't describe it in your own words — paste the actual error or stack trace verbatim. Machine-written text is best read by machines.

```markdown
❌ **Bad:** there's an error, something's not working

✅ **Good:** I'm getting this error, fix it:

    TypeError: Cannot read properties of undefined (reading 'name')
        at renderUser (src/components/UserCard.jsx:14:21)
        at renderList (src/components/UserList.jsx:30:9)
```

It's like taking your lab report to the doctor 🩺 — say "I'm feeling kind of off" and the doctor prescribes on a hunch; hand over the blood report and they pinpoint exactly what's wrong. A stack trace is that kind of report — file names, line numbers, which function called which, it's all in there. Your summary loses all those details.

<details>
<summary>💬 In conversation</summary>

🙋 "I said 'the page won't load, there's an error' — and the agent still can't figure it out."

🧑‍🏫 "Paste the whole real error in, stack trace and all. Which file, which line number it breaks on — that's exactly what it needs. A spoken description doesn't carry that information."

</details>

---

### One job per turn

The gist: don't pile a heap of tasks on at once. Break the work up and do one thing per [turn](../dictionary/02-sessions-context-turns.md#turn).

```markdown
❌ **Bad:** fix the bug, refactor it, write tests, and update the README too

✅ **Good:** first just fix the bug — the empty-password problem in `src/auth/login.js`.
        (Once that's done, next turn I'll have you write tests, then refactor.)
```

It's like trying to carry four grocery bags in one hand 🛍️ — grabbing for all of them, you end up not holding any of them properly, and something always drops. An agent's [attention budget](../dictionary/04-failure-modes.md#attention-budget) is limited too — give it four jobs at once and each one gets less focus, so none of them comes out well. Do them one at a time; as each finishes you can verify it, and the agent can give the next one its full attention.

<details>
<summary>💬 In conversation</summary>

🙋 "I gave four jobs in one prompt — bug fix, refactor, tests, docs. They all came back half-baked!"

🧑‍🏫 "Of course they did — grab four bags at once and that's what happens. Break it up: this turn, just the bug. Once it's green, tests next turn. Then the refactor. One job per turn."

</details>

---

### State success criteria

The gist: "make it good" means nothing to an agent. What you actually mean by "done" — say it up front, in terms that can be measured.

```markdown
❌ **Bad:** make the redirect good

✅ **Good:** when `npm test` is green and the old URL redirects to the new page — it's done
```

It's like giving a tailor your measurements 📏 — just say "make me a nice shirt" and they'll make whatever they like; give them your chest, waist, and sleeve measurements and the shirt will actually fit. Give the success criteria and the agent figures out on its own when to stop — and if that criterion happens to be an [automated check](../dictionary/07-patterns-of-work.md#automated-check) (like `npm test`), the agent can run it and verify itself — before you even ask.

<details>
<summary>💬 In conversation</summary>

🙋 "I said 'make the form work properly' — it said 'done', but validation isn't happening at all."

🧑‍🏫 "'Good' means one thing to it and another to you. Give it criteria: 'a submit with an empty email should be blocked, and `npm test` should be green — only then is it done.' Now it'll know for itself when the job is really finished."

</details>

---

### Get grilled first

The gist: on a big or fuzzy task, don't jump straight to having it write code. Tell the agent to question you first — "ask me questions first, then give me a plan."

```markdown
❌ **Bad:** build a whole notification system

✅ **Good:** I want to build a notification system. Before you write any code,
        ask me questions one at a time — email or push, who gets it, when — then give me a plan.
```

It's like an architect's thousand questions before building a house 🏗️ — "how many rooms? which way does the kitchen face? what's the budget?" — these questions feel tedious, but they're exactly what saves you from laying a faulty foundation. This technique is called [grilling](../dictionary/07-patterns-of-work.md#grilling) — the goal is to get the same [design concept](../dictionary/07-patterns-of-work.md#design-concept) into both your heads before any code is written. Catching a mistake in conversation is far cheaper than catching it in code.

🐠 Goldi whispers — "Me, I leap before I ask, which is why I keep bumping into walls! You're better off letting the agent grill you first." In the next section we'll look at ready-made skills (brainstorming / grill-me) that make this easy — [Hands-On 4](04-popular-skills.md).

<details>
<summary>💬 In conversation</summary>

🙋 "The moment I said 'build a subscription billing system', it just wrote code — didn't think about refunds, partial cancels, anything."

🧑‍🏫 "Don't let it leap into code. Say — 'ask me questions first, then give me a plan.' Make it ask about refunds, partial cancels, timing, all of it. Code only once you two are on the same page."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: Why does giving a file path in the prompt reduce hallucination?</summary>

Give the path and the agent actually reads that file — building seen-with-its-own-eyes **contextual knowledge**. Leave the path out and it *guesses* at the project's structure, and from that guess it invents files and functions that don't exist (hallucination).

</details>

<details>
<summary>Question 2: What happens if you pile five jobs into one turn?</summary>

The agent's **attention budget** gets split — each job gets less focus, and they all come out half-baked. (Like carrying four bags in one hand 🛍️.) Break it up and do one thing per turn.

</details>

<details>
<summary>Question 3: "Make it good" — what's the problem?</summary>

"Good" can't be measured — it means something different to you than to the agent. So give measurable **success criteria** (like `npm test` green + the old URL redirects). Better yet, make the criterion an automated check — the agent will verify itself.

</details>

<details>
<summary>Question 4: When an error shows up, what should you give the agent?</summary>

Not a description in your own words — paste the actual **stack trace** verbatim. The file names and line numbers are right there in it; it's like taking your lab report to the doctor 🩺.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ Rewrite this bad prompt following all five patterns: "the site's slow, fix it, and make the design nice too"</summary>

The prompt has all five faults: no address, no measure (how slow? what does "nice" mean?), no error/data, two separate jobs at once (speed + design), and even though it's a big task there's no grilling. Here's a sample rewrite —

**Step 1 (one job per turn + get grilled first):**

> The homepage feels slow to load. Before you write any code, ask me a few questions — which page, where it's slow (network or render), what you're measuring it against — then give me a plan. The design work isn't for now; that's a separate turn.

**Step 2 (file path + error/data + success criteria):**

> `src/pages/Home.jsx` is showing an LCP of 4.8 seconds in Lighthouse — here's the trace.
> Criteria: LCP drops below 2.5 seconds and `npm test` stays green — only then is it done.

The key lesson: the real skill is breaking one fuzzy prompt into a few clear, measurable, one-job turns.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and check the boxes!*

- [ ] Give the file path — a path gives contextual knowledge; no path gives hallucination
- [ ] Paste the whole error — the stack trace verbatim, not a spoken description
- [ ] One job per turn — break up the pile (attention budget)
- [ ] State success criteria first — not "good", but a measurable condition
- [ ] Get grilled first, code after — grilling on big tasks, then a plan

---

👉 **Next section:** [Hands-On 4 — Popular Skills & Workflows](04-popular-skills.md)

[⬅️ Back to the main page](../README.md)
