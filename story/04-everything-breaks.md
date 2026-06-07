# Chapter 4 — Everything Falls Apart! 🌪️

> Last chapter, Steps 1–3 were done — structure, About, Projects. Each one eyeball-verified, the work rolling along nicely.
> But one thing Rafi hadn't noticed — the session was getting longer and longer. Today, that's going to bite. Come on, over Rafi's shoulder again.

[⬅️ Home](../README.md) · [⬅️ Previous chapter](03-building.md)

---

Rafi started on Step 4 — the contact form. The screen was packed with conversation now; scroll up and the morning's words were already hard to find. He typed —

```text
Rafi> Step 4: put a simple form in the Contact section — name, email,
      message. Write the logic in script.js.

🤖> Great idea! And you know what — the contact form would look amazing in
    a pink theme! Shall I give it a soft pink gradient?
```

Rafi froze. 😦 *Pink?* But the colors were already settled — **deep blue + yellow**! Decided that very first day in the grilling session, written plain in `AGENTS.md` too. How could the agent forget that?

> 📌 **Notice:** The agent didn't suddenly start giving bad advice — the session has grown so long that the morning's decisions are now buried under a crowd of thousands of tokens. At the start of a session the agent is sharp, in the **smart zone**; as the session swells, it slowly slides down into the muddled, forgetful **dumb zone**. [Dictionary → Smart zone / Dumb zone](../dictionary/04-failure-modes.md#smart-zone)

But one question remains — `AGENTS.md` says deep blue and yellow right there, so why did it get lost?

> 📌 **Notice:** Each token's attention capacity is limited — that's the **attention budget**. The bigger the session, the more competitors that budget gets split among. The "deep blue and yellow" signal from `AGENTS.md` is still there in the context, sure, but its voice is drowned in the noise of so many new tokens. [Dictionary → Attention budget](../dictionary/04-failure-modes.md#attention-budget)

Rafi started to move on with a "no, not pink." But the agent's next line made his skin crawl even more —

```text
Rafi> No, drop the pink. First tell me whether you'll build the
      name-email-message form.

🤖> Of course! But let me make sure of one thing — say, who is this site
    actually for? Knowing that helps me design the form right.
```

Rafi's jaw dropped. *Who's it for?* That was settled on day one — **the science fair judges and friends**! Had the agent really forgotten? It was asking the same thing again, a question whose answer was somewhere right there in the context.

> 📌 **Notice:** Re-asking a question that was already answered is a classic sign of the dumb zone. The answer is still in the **context window** — but the session has filled up so much that the agent can no longer pull it back. The thing is in the box, but it's gotten hard to find. [Dictionary → Context window](../dictionary/02-sessions-context-turns.md#context-window)

Right then Goldi 🐠 bobbed up against the glass —

> 🐠 "Sound familiar? 🐠 Happens to me every day! Can't hold a thought from three seconds ago. Your agent's just like me now — head full, nothing new going in, and fumbling for the old stuff too."

Still, Rafi didn't give up. A third time, even more clearly — just the form logic in `script.js`. And what the agent did this time made Rafi absolutely certain something was wrong.

```text
Rafi> Listen, just write the form-submit logic in script.js. Nothing else.

🤖> Got it! Starting now —
    [tool: edit index.html]   ← editing the About section...
```

Rafi started. 😵 He said `script.js`, the agent opened `index.html` — and the **About** section at that, which has nothing to do with the contact form! Wrong file, wrong place entirely. This was no chance slip anymore — three signs in a row: forgetting the colors, an old question coming back, and now reaching into the wrong file. The agent was deep in the dumb zone.

---

Rafi pressed ESC and stopped it. Then he remembered — in *Hands-On 1* he'd read about a command that condenses a long conversation to free up room. He tried that.

```text
Rafi> /compact

[/compact — conversation condensed]

🤖> Summary ready — portfolio site, 3 sections, deep blue + yellow,
    Steps 1-3 done. Step 4 (contact form) remaining.
```

Things did get a bit better — the agent could remember deep blue and yellow again, stopped opening the wrong file. Rafi let out a breath. But a moment later, trouble again —

```text
Rafi> Now do the colors from Step 5.

🤖> Sure — let me start with a nice layout for desktop, it'll look great
    on big screens...
```

Again! Step 5 is **mobile-first** — small screen first, because the judges will view it on phones. That subtle decision is nowhere in the summary. Compact kept the site's broad strokes, but it blurred away that small-yet-crucial decision called "mobile-first."

> 📌 **Notice:** `/compact` condenses a long conversation into a **summary** to free up room — but a summary is lossy by nature, subtle details get lost. Here a small but crucial decision like "mobile-first" got buried in the summary. Remember: **compaction frees up room, but it doesn't give back the sharpness it lost.** [Dictionary → Compaction](../dictionary/05-handoffs.md#compaction)

Rafi understood — compact is a tool, sure, but it's not the cure, just a temporary ice pack. Letting the real decisions blur away like this wouldn't do.

---

Then Rafi remembered the chart from *Hands-On 4* — when to `/compact`, when to `/clear`, when to `/handoff`. The chart said it plainly: **to take a new step of a big job into a new session → first `/handoff`, then `/clear`.** That was exactly his situation — the portfolio is a big job, Steps 4–5 still remain, and the session is too heavy to drag on.

Rafi gave `/handoff`. The agent gathered all the threads in one place and wrote out an artifact —

````markdown
# Handoff — 2026-06-05

## Goal

Finish Rafi's portfolio site for the science fair — plain HTML/CSS/JS only.

## What's done

- Step 1: basic structure — 3 sections (About/Projects/Contact) — `index.html`
- Step 2: About section (Rafi's name + one-line intro) — `index.html`
- Step 3: Projects section (science fair robot project card) — `index.html`
- `style.css` exists, but still plain — no colors yet

## What's left

- Step 4: contact form (name, email, message) — logic goes in `script.js`
- Step 5: deep blue + yellow styling, **mobile-first** — `style.css`

## Decisions and why

- **Colors: deep blue + yellow** — eye-catching for the judges, professional yet lively. (Not pink.)
- **Exactly 3 sections** — About, Projects, Contact. No extra Pricing/Blog.
- **mobile-first** — the judges will view it at the science fair with phones in hand, the small screen is what matters; so small screen first, big screen after.
- **No new frameworks** — plain HTML/CSS/JS only; no React/Vue or outside libraries.

## Read first, next session

- `AGENTS.md` — all rules and "what NOT to do"
- `docs/specs/handoff-2026-06-05.md` — this very artifact
- `index.html` — what's been built so far
````

Rafi ran his eyes over the artifact — everything was captured, most importantly the one thing: **mobile-first**, which compact had lost a moment ago, was here in black and white, with its reason. Not just "what I did" but "why I did it" too.

> 📌 **Notice:** `/handoff` binds all the threads of the work — goal, what's done, what's left, decisions and **why** — into one artifact, so the next session can pick up exactly where this one stopped. What compact blurred, handoff wrote down and locked in. [Hands-On 4 → handoff](../hands-on/04-popular-skills.md#-handoff)

The artifact was written. Now Rafi took the next step without fear — wiping out the old, muddled session.

```text
Rafi> /clear

[conversation cleared — new session started]
```

> 📌 **Notice:** `/clear` wipes everything in the running chat and starts a brand-new session — it leaves no way back. So **handoff first, then clear** — otherwise the new session really will know nothing. It's only safe for Rafi to clear because he wrote the artifact first. [Dictionary → Clearing](../dictionary/05-handoffs.md#clearing) · [Template → handoff-artifact.md](../templates/handoff-artifact.md)

---

In an instant the screen went blank. 🧹 That heavy, muddled, sunk-in-the-dumb-zone session was gone. Ahead lay only a clean, white, new session — and the empty prompt blinking, waiting for an instruction.

The agent now knows nothing — stateless, starting from zero. But in Rafi's hand is that artifact, where deep blue and yellow, exactly 3 sections, mobile-first — all of it is written down with reasons. Can the new session read it and pick up from the right place?

That's a story for the next chapter. 🌟

---

## 🎯 Chapter Review — got it all?

<details>
<summary>Question 1: The agent suddenly suggested pink, re-asked an old question, opened the wrong file — what's the real cause?</summary>

The session got very long, and the agent has slid past the **smart zone** down into the **dumb zone**. The model is the same, but each token's **attention budget** is split among so many competitors that the morning's decisions (deep blue + yellow, audience) are buried in the noise.

</details>

<details>
<summary>Question 2: The info was right there in the context — so why couldn't the agent pull it up?</summary>

The **context window** is like a box — the thing is inside, sure, but the box has gotten so full that finding the one you need is hard. The attention budget is fixed, yet the context keeps growing — so old signals fade.

</details>

<details>
<summary>Question 3: How much did `/compact` solve, and where did the gap remain?</summary>

Compact helped some — the agent remembered deep blue and yellow again. But the summary is **lossy**: a subtle decision like "mobile-first" got blurred, and the agent suggested desktop-first again. **Compact frees up room, it doesn't bring back the sharpness it lost.**

</details>

<details>
<summary>Question 4: In what order did Rafi finally work, and why this order?</summary>

First **`/handoff`** (write every decision with its reason into an artifact), **then `/clear`** (wipe the muddled session and start fresh). Reverse the order — clear first — and every decision would be wiped, because clear leaves no way back. The chart in *Hands-On 4* says exactly this: a new step of a big job → handoff first, clear after.

</details>

## 🧩 Spot Rafi's Mistake

Rafi's friend Mitu's chat has also grown long and muddled. She said —

```text
Mitu> chat's a total mess. I'll just /clear it, then say it all again from memory
```

There's a big trap in Mitu's plan — what is it? Think a moment, then open it up. 👇

<details>
<summary>See the answer</summary>

**Clearing without writing an artifact = losing every decision.** `/clear` leaves no way back — once wiped, it's gone for good. "I'll say it all again from memory" — but can Mitu recall the colors, the sections, mobile-first, every rule *with its reasons* exactly? She can't — just as the agent forgot in the dumb zone, people forget too.

The right way: **`/handoff` first** to write every decision with its reason into an artifact, **then `/clear`**. That way the new session reads the artifact and picks up from the right place.

How to fix it → [Hands-On 4 → when to compact/clear/handoff (chart)](../hands-on/04-popular-skills.md#-handoff) · [Dictionary → Handoff artifact](../dictionary/05-handoffs.md#handoff-artifact)

</details>

## ✅ What you learned

> 💡 *Fork it and check the boxes!*

- [ ] In a long session the agent slides from the **smart zone** into the **dumb zone** — same model, but forgetful and muddled
- [ ] Signs: forgetting old decisions, re-asking answered questions, reaching into the wrong file
- [ ] Cause: **attention budget** is fixed, yet the **context window** fills up — signal buried in noise
- [ ] **`/compact`** frees up room, but it's lossy — subtle decisions (mobile-first) can blur
- [ ] The real solution is **handoff** — write every decision **with its reasons** into an artifact
- [ ] A new step of a big job → **`/handoff` first, then `/clear`** (reverse it and you lose everything)
- [ ] Locked in Rafi's artifact: deep blue + yellow, exactly 3 sections, mobile-first, no frameworks — Steps 4–5 left

---

👉 **Next chapter:** [Chapter 5 — The Final Steps and the Review](05-review-and-rescue.md)

[⬅️ Back to Home](../README.md)
