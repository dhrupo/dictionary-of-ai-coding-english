# Chapter 2 — The Design and the Plan 📐

> Last chapter, one picture stood firm in both heads — but only in *words*. Goldi warned: a new session tomorrow will forget all of it.
> So today's first job is to **write that picture down** somewhere. Then, before touching anything, a plan. Come on, over Rafi's shoulder again.

[⬅️ Home](../README.md) · [⬅️ Previous chapter](01-the-dream.md)

---

The moment he woke up, Rafi remembered Goldi's whisper — "the agent won't remember a thing tomorrow." A shiver ran through him. Yesterday's whole grilling session, the 3 sections, the deep blue and yellow — all of it back to square one? No. This time he'd write it down first.

```text
Rafi> I want to write down everything we decided yesterday somewhere, so
      you can remember it in a new session too.

🤖> Smart move. I can build you a memory file — give me /init and I'll
    dig through the project and make one myself. Shall I?
```

Rafi paused. If he let the agent build it on its own, it might just fill it with guesses again — remember yesterday's John Doe! Better still, he knew there was a ready-made `AGENTS.md` in the templates folder; all he had to do was fill in the blanks. He opened that instead.

> 📌 **Notice:** `AGENTS.md`, placed at the root of the project, is the agent's "cheat sheet" — it's read **at the start of every session**. So if yesterday's decisions are written here, then despite being stateless the agent will read them and start from there tomorrow. [Dictionary → AGENTS.md](../dictionary/06-memory-and-steering.md#agentsmd)

Rafi opened the template and filled the empty brackets with his own details —

```text
Rafi> Copied templates/AGENTS.md, filling in the blanks.
```

After filling it in, his `AGENTS.md` looked like this —

````markdown
# Rafi's Portfolio

A simple portfolio website for the science fair.
Plain HTML/CSS/JS only — index.html, style.css, script.js.

## How to run

```
Open index.html in a browser   # no install needed, just double-click
```

## How to test

```
Eyeball it: are all three sections (About/Projects/Contact) there?
```

> Passing this is mandatory whenever code changes.

## Conventions

- Colors: deep blue main, yellow accent
- Sections: exactly 3 — About, Projects, Contact
- Audience: science fair judges and friends

## What NOT to do

- Don't pull in new frameworks (React/Vue, etc.) — plain HTML/CSS/JS only
- Don't drop in made-up names or fake sections (Pricing, Blog)
````

With the file written, Rafi let out a sigh of relief. As long as this file exists, yesterday's grilling session won't have been for nothing.

> 📌 **Notice:** Instead of building the template himself, Rafi copied a **ready-made starter** — no need to reinvent the wheel, just fill in the blanks. The full copy-ready files live in the templates folder. [Templates folder](../templates/README.md)

> 📌 **Notice:** Where `AGENTS.md` goes and what's inside it — the full hands-on for that is in [Hands-On 2](../hands-on/02-folder-structure.md). Notice the file is **small**: only the everyday essentials, because it eats tokens every single turn. [Hands-On 2](../hands-on/02-folder-structure.md)

Right then Goldi 🐠 peeked out from a corner of the aquarium —

> 🐠 "There you go! Now even if I forget three seconds later, no harm done — the words aren't floating in the air anymore, they're *written in a file*. A fresh agent tomorrow will just read it and know exactly what to build. 🎉"

---

The file was done — now build it? Rafi's hands itched again, but this time he didn't pounce. Better to look at a **plan** first. He put the agent into a mode where all it does is think — touches no files.

```text
Rafi> /plan

[plan mode on — no files will be touched]

Rafi> Read AGENTS.md, then give me a step-by-step plan for building the
      site. Don't write any code yet.

🤖> [reads AGENTS.md]
    Got it, here's the plan — not creating any files yet:

    Step 1: the basic structure of index.html (head, body, 3 empty sections)
    Step 2: About section (Rafi's name, one-line intro)
    Step 3: Projects section (a few project cards)
    Step 4: Contact section (a simple form)
    Step 5: style.css — deep blue + yellow colors, full styling

    Give me the green light and I'll start from Step 1?
```

Rafi read the plan and nodded — tidy, each step its own. The agent really hadn't built a single file; it had just thought.

> 📌 **Notice:** This — where the agent only *thinks* first, never touching a file — is called **plan mode**. Plan first, code later. If there's a mistake, it's caught cheaply, because nothing's been written yet. [Hands-On 5 → Plan mode](../hands-on/05-new-terms.md#plan-mode)

> 📌 **Notice:** This step-by-step design of the whole big job is called a **spec** — the full design of a large task, broken into small pieces. Each step is one manageable chunk. [Dictionary → Spec](../dictionary/05-handoffs.md#spec)

---

The plan looked good, but Rafi had picked up a habit by now — never agree with his eyes shut. Yesterday's grilling session had taught him: ask questions and the gaps show. So he turned around and grilled the plan itself.

```text
Rafi> Where's the weak spot in this plan? Will it look right on my phone?

🤖> Good question — and right there a gap shows up. 😅
    I'd assumed the site would be viewed on a big screen (a laptop). But
    at the science fair, the judges will be walking around with phones in
    hand — the small screen is what matters. The current plan says
    nothing about mobile.

    Fixing it — I've changed Step 5:

    Step 5: style.css — deep blue + yellow, mobile-first
            (style the small screen first, then the big screen)
```

There! One little question — "will it look right on my phone?" — and a whole big gap came out. The judges will see it on phones, yet the plan had nothing about that.

> 📌 **Notice:** What Rafi did — turning a ready-made plan over and grilling out its gaps — this ready-made skill is called **grill-me**. "Where's the weak spot?", "Have you thought about this case?" — those are the questions that surface the real gaps. [Hands-On 4 → grill-me](../hands-on/04-popular-skills.md#-grill-me)

> 📌 **Notice:** "The judges will see it on phones" is now part of the plan. That shared picture of "what we're building" in both heads is the **design concept**, and it just got clearer. [Dictionary → Design concept](../dictionary/07-patterns-of-work.md#design-concept)

Now Rafi was genuinely pleased. The plan wasn't just tidy — it was checked, its gaps filled. **5 steps**, and the **mobile-first** decision locked into the last one. Yesterday there was no file, today there is; yesterday he pounced, today he thought it through. Building is the next chapter's work. 🌟

---

## 🎯 Chapter Review — got it all?

<details>
<summary>Question 1: What was Rafi's first move in response to Goldi's warning?</summary>

**Write the design down** — copy `templates/AGENTS.md` and fill the blanks with his own details. `AGENTS.md` is read at the start of every session, so despite being stateless, yesterday's decisions won't be lost.

</details>

<details>
<summary>Question 2: What's written in Rafi's `AGENTS.md`?</summary>

The project name (Rafi's Portfolio), how to run it (open index.html in a browser), how to test it (eyeball the 3 sections), the conventions (deep blue + yellow, exactly 3 sections), and **what NOT to do** (don't pull in new frameworks).

</details>

<details>
<summary>Question 3: What is plan mode, and what does it gain you?</summary>

The agent only **thinks** first, touches no files — plan first, code later. So if a gap or mistake shows up, it's caught cheaply, because nothing's been written yet.

</details>

<details>
<summary>Question 4: Which gap did one question surface in the plan?</summary>

"Will it look right on my phone?" — that surfaced the fact that nobody had thought about mobile, even though the judges will view it on phones. The plan was revised: Step 5 became **mobile-first** styling. (An application of the grill-me skill.)

</details>

## 🧩 Spot Rafi's Mistake

Rafi's friend Mitu, building her own plan, wrote this into one step —

```text
Step 2: write the About, build the Projects, add the form, and do the colors too
```

What's wrong with this step? Think a moment, then open it up. 👇

<details>
<summary>See the answer</summary>

**Four separate jobs in one step** — About + Projects + form + colors. The agent's attention splits four ways, none of it comes out clean, and if something goes wrong it's hard to tell which job broke. The whole point of a plan is to break work into **small, single pieces** — like Rafi's plan (Step 1 = structure, Step 2 = About, each one separate).

How to fix it → [Hands-On 3 → One job per turn](../hands-on/03-prompting-patterns.md#one-job-per-turn)

</details>

## ✅ What you learned

> 💡 *Fork it and check the boxes!*

- [ ] Beat stateless by **writing decisions into `AGENTS.md`** (it's read every session)
- [ ] No need to build it yourself — **copy a template** and fill the blanks
- [ ] Keep `AGENTS.md` **small** — only the everyday essentials (it costs tokens every turn)
- [ ] **Plan mode** — only think before coding, don't touch files; gaps are caught cheaply
- [ ] The step-by-step design of the whole job = **spec**
- [ ] Grill even a ready-made plan with **grill-me** — one question surfaces a big gap
- [ ] Rafi's plan: **5 steps**, with **mobile-first** in the last (the judges will see it on phones)

---

👉 **Next chapter:** [Chapter 3 — Building Begins](03-building.md)

[⬅️ Back to Home](../README.md)
