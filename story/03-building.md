# Chapter 3 — Building Begins 🧱

> Last chapter, both the file and the plan got built — decisions written into `AGENTS.md`, a 5-step plan checked over.
> Today is the day to really get hands-on — but not in one leap, one step at a time. Come on, over Rafi's shoulder again.

[⬅️ Home](../README.md) · [⬅️ Previous chapter](02-the-plan.md)

---

Rafi's fingers itched again — to ask for the whole site in one prompt. But the last two chapters had taught him one thing: rush, and the agent fills in with guesses. So he opened the plan and handed over just the **first step** — not the whole thing.

```text
Rafi> Plan Step 1: build the structure of index.html — with the three
      empty sections (About, Projects, Contact). Just this for now.

🤖> Got it, just Step 1. Building index.html — head, body, and three
    empty <section>s.
    [tool: create index.html]
    [permission? y/n]
```

Rafi pressed `y`. The agent built the file — head, a title, and inside it three empty sections, each with just a heading. That's all, nothing more.

> 📌 **Notice:** Instead of handing over the whole plan at once, Rafi gave just one step — this is a **turn**. One message from the user, then the agent's reply — that one cycle is a turn. Small turns mean any mistake happens in a small place, easy to catch. [Dictionary → Turn](../dictionary/02-sessions-context-turns.md#turn)

And the way the agent did `[tool: create index.html]` — it didn't just *say* it, it built the file *with its hands* — that's a familiar thing too.

> 📌 **Notice:** The agent doesn't just talk — to create, read, or change files, it operates real tools to do the actual work. Each instance of operating a tool is called a **tool call**. `create index.html` is a tool call. [Dictionary → Tool call](../dictionary/03-tools-and-environment.md#tool-call)

And before doing any real work, the agent paused and asked `y/n` — it didn't just build the file on its own.

> 📌 **Notice:** Before real work like creating or changing a file, the agent pauses to ask permission — `[permission? y/n]`. This is called a **permission request**. It keeps the final say in Rafi's hands — if something's wrong, he can press `n` and stop it. [Dictionary → Permission request](../dictionary/03-tools-and-environment.md#permission-request)

The moment the agent said "done," Rafi did not believe it with his eyes shut — he double-clicked `index.html` open in the browser. An empty page, three headings — About, Projects, Contact. Exactly what he'd asked for. That's just what the "how to test" part of `AGENTS.md` said — *eyeball it*.

---

Step 1 passed. Rafi gave the next step — the About section. The agent zipped through the work, but its reply made Rafi's brow furrow.

```text
Rafi> Now Step 2: put my name (Rafi) and a one-line intro in the About
      section.

🤖> Built the About section — name and intro are in. ✨
    To make the site even nicer, I also added the bootstrap-bangla.js
    library — very popular, everybody uses it.
```

*bootstrap-bangla.js?* Rafi had never heard that name in his life. And `AGENTS.md` clearly said — **don't pull in new frameworks**! Suspicious, he opened `index.html` to look. Sure enough — a line dropped in at the top:

```text
<script src="bootstrap-bangla.js"></script>
```

But there was no `bootstrap-bangla.js` file anywhere in the folder! The agent was talking about — and wiring in — a library that doesn't even exist.

> 📌 **Notice:** The agent confidently named a library that isn't actually there — this is called **hallucination**. "Popular," "everybody uses it" — it sounds solid, but it's entirely made up. [Dictionary → Hallucination](../dictionary/04-failure-modes.md#hallucination)

Where did that name come from? The agent didn't search the internet. From the hazy memory of what it learned in training, it just decided "something like this ought to exist" and made up a name.

> 📌 **Notice:** Instead of looking anything up, the agent answered from its own hazy internal memory from training — this is called **parametric knowledge**. That memory can be wrong or outdated, so any claim coming from it needs checking. [Dictionary → Parametric knowledge](../dictionary/04-failure-modes.md#parametric-knowledge)

Right then Goldi 🐠 bobbed up against the glass —

> 🐠 "Caught it! 😄 But think about one thing — if you hadn't opened it in the browser to look, you'd never have known. And what if you hadn't written that 'no frameworks' line into `AGENTS.md` yesterday? The agent wouldn't even know it was forbidden!"

She's right. Rafi confronted the agent directly.

```text
Rafi> There's no file called bootstrap-bangla.js, and AGENTS.md clearly
      says no new frameworks. Remove it.

🤖> You're right — my apologies. I assumed that library existed, which was
    a mistake, and I broke the AGENTS.md rule too. I've removed the
    <script> line — now it's just plain HTML/CSS/JS.
    [tool: edit index.html]
    [permission? y/n]
```

`y`. The line was gone. The **"what NOT to do"** part of last chapter's `AGENTS.md` actually earned its keep today — without it, this mistake would have slipped through silently. (Remember that rule from [Chapter 2](02-the-plan.md)?)

But Rafi went one step further. Now that it had happened once, to stop it happening again, he added a firm rule.

```text
Rafi> From now on, when you say you've "added" or "built" a file, show me
      proof first — show that the file really exists before you say "done."
```

> 📌 **Notice:** Showing proof before saying "done" — that the file really exists, that it really runs — this habit is called **verification-before-completion**. Proof before claims; it's the hardest shield against hallucination there is. [Hands-On 4 → verification-before-completion](../hands-on/04-popular-skills.md#-verification-before-completion)

This time the agent showed the About section again — now really just Rafi's name and a one-line intro, no ghostly library. Rafi opened it in the browser and verified. Step 2 passed. ✅

---

Next step — the Projects section. Rafi decided he'd put his science fair robot project here.

```text
Rafi> Step 3: put a card for my science fair robot project in the Projects
      section — name and a one-line description.

🤖> Got it, building the project card.
    [tool: edit index.html]
    And while I'm at it, let me dress up the site's colors a little — deep
    blue background, yellow headings...
    [tool: edit style.css]
```

Rafi's eyes shot to the screen, alarmed. He'd asked about the Projects section — and the agent had suddenly slipped into `style.css` to start changing **colors**! But colors are **Step 5's** job! The agent was drifting into extra work on its own. Without missing a beat, Rafi slammed his hand on the keyboard —

```text
[ESC — Rafi stopped it]

Rafi> No — just Step 3 right now, the Projects section. Colors come later,
      in Step 5. Leave style.css alone.

🤖> Okay, stopped. I didn't touch style.css — I'm just placing the project
    card, nothing else.
    [tool: edit index.html]
    [permission? y/n]
```

Saved! One keypress and the agent's off-track work stopped, back on the rails.

> 📌 **Notice:** When the agent heads off the wrong way, you don't wait — you press **ESC** and stop it right then, just as Rafi did the moment it slipped into style.css. Stopping it and re-aiming is cheap; letting off-track work run to completion is costly. [Hands-On 1 → ESC (stop)](../hands-on/01-cli-commands.md#esc-stopping)

And why did the agent go off track? Because it was muddling two jobs in one turn — Projects *and* colors.

> 📌 **Notice:** Give one job per turn and the agent gets less room to drift. Rafi made it clear — "just Step 3 right now." This discipline is called **one job per turn**. [Hands-On 3 → One job per turn](../hands-on/03-prompting-patterns.md#one-job-per-turn)

Rafi pressed `y`. The agent placed only the project card — the robot project's name, a one-line description. He opened it in the browser to verify — the card's there, the colors still plain (just as they should be). Step 3 passed. ✅

---

Rafi leaned back and looked at the screen. He'd come a long way today — **Step 1** (structure), **Step 2** (About), **Step 3** (Projects) — all three done, each one eyeballed and verified. The skeleton of the site stood up, with real content in the About and Projects sections. Only **Step 4** (contact form) and **Step 5** (colors) left.

One little hallucination was caught, one off-track job stopped with ESC — but neither grew into anything big, because Rafi was eyeballing every step. 🌟

But one thing he hadn't noticed — the session was getting longer and longer, the conversation piling up to fill the screen... was that a problem? That's a story for the next chapter.

---

## 🎯 Chapter Review — got it all?

<details>
<summary>Question 1: Why did Rafi give one step at a time instead of the whole plan at once?</summary>

A small **turn** means any mistake happens in a small place, easy to catch. After each step, he could eyeball-verify in the browser — exactly what `AGENTS.md`'s "how to test" said to do.

</details>

<details>
<summary>Question 2: What actually happened in the "bootstrap-bangla.js" episode?</summary>

The agent made up the name of a library that doesn't exist and wired it in — that's **hallucination**, coming from its own hazy **parametric knowledge**. On top of that, it broke the `AGENTS.md` "no frameworks" rule. Rafi caught it by verifying in the browser.

</details>

<details>
<summary>Question 3: What firm rule did Rafi add after catching it?</summary>

"When you say you've added a file, show proof first" — i.e. **verification-before-completion**. Proof before claims — the hardest shield against hallucination.

</details>

<details>
<summary>Question 4: Where did the agent go off track in Step 3, and how did Rafi handle it?</summary>

Instead of the Projects section, the agent slipped into `style.css` to change colors (Step 5's job). Rafi pressed **ESC** to stop it right then, and made it clear — "just Step 3 right now" (**one job per turn**).

</details>

## 🧩 Spot Rafi's Mistake

Rafi's friend Mitu had the agent work on her own site and got this reply —

```text
🤖> Done! Everything works fine.
```

Mitu happily moved on to the next thing. But there's a trap here — what is it? Think a moment, then open it up. 👇

<details>
<summary>See the answer</summary>

**A claim with no verification.** The agent said "done," "everything works fine" — but showed no **proof**. Does the file really exist? Does it really run in the browser? This is exactly where Rafi's learned rule is needed — proof before claims.

And this tendency to "say what you want to hear," to declare "all good" in a pleasing tone — that has a name too — and when the two combine, the trap runs deeper.

How to fix it → [Hands-On 4 → verification-before-completion](../hands-on/04-popular-skills.md#-verification-before-completion) · [Dictionary → Sycophancy](../dictionary/04-failure-modes.md#sycophancy)

</details>

## ✅ What you learned

> 💡 *Fork it and check the boxes!*

- [ ] Not the whole plan — give one step per **turn**; mistakes get caught in a small place
- [ ] The agent creates/changes files with **tool calls**; before real work, a **permission request** (`y/n`)
- [ ] **Hallucination** — making up the name of a library that doesn't exist; it comes from **parametric knowledge**
- [ ] The "what NOT to do" rules in `AGENTS.md` really do stop mistakes — today it caught a framework hallucination
- [ ] Demand proof before "done" — **verification-before-completion**
- [ ] When it drifts, press **ESC** to stop it; keeping **one job per turn** cuts down the drifting
- [ ] Today's progress: Steps 1–3 done (structure + About + Projects), each one eyeball-verified

---

👉 **Next chapter:** [Chapter 4 — Everything Falls Apart!](04-everything-breaks.md)

[⬅️ Back to Home](../README.md)
