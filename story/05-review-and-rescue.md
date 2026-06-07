# Chapter 5 — The Final Steps and the Review 🔍

> Last chapter, Rafi used `/handoff` to write every decision with its reasons into an artifact, then `/clear`ed away the muddled session.
> Ahead now is a blank, newborn session — it knows nothing. The one question: is that bit of paper really enough? Come on, over Rafi's shoulder one last time.

[⬅️ Home](../README.md) · [⬅️ Previous chapter](04-everything-breaks.md)

---

The empty prompt is blinking. The agent is stateless — none of yesterday's mess is in its head, the good or the bad. Rafi knows: to get this blank head working, he has to make it read the paper first. So the first prompt is no work instruction at all — it's just to *read*.

```text
Rafi> First read AGENTS.md and docs/specs/handoff-2026-06-05.md, then
      start Step 4 from "what's left." Don't assume anything on your own.

🤖> [tool: read AGENTS.md]
    [tool: read docs/specs/handoff-2026-06-05.md]

    Read them. Got it —
    • Colors: deep blue + yellow (not pink)
    • Exactly 3 sections: About, Projects, Contact
    • mobile-first — the judges will view it on phones
    • plain HTML/CSS/JS only, no new frameworks
    • Steps 1-3 done; left now is Step 4 (contact form, logic → script.js)
      and Step 5 (colors → style.css)

    So I'll start from Step 4 — right where it left off.
```

A smile broke across Rafi's face. 😊 Yesterday's pink suggestion, the old question coming back, the wrong file — not a trace of it. A blank session, two files read, and it picked up exactly where the work had stopped. The paper saved yesterday's whole grilling session.

> 📌 **Notice:** A new session remembers nothing from before — the agent is **stateless**, starting from zero. Yesterday's decisions aren't in its head; they're not supposed to be. So before getting to work, Rafi had it *read* the paper — and that alone turned a zero session into a working session. [Dictionary → Stateless](../dictionary/02-sessions-context-turns.md#stateless)

And the paper it read to pick up from the right place — that's what `/handoff` wrote yesterday.

> 📌 **Notice:** "What's done / what's left / decisions and why" — that paper binding it all in one place is called the **handoff artifact**. Reading it, the new session could start from exactly Step 4 without any of yesterday's memory. Memory fades, paper stays. [Dictionary → Handoff artifact](../dictionary/05-handoffs.md#handoff-artifact)

Right then Goldi 🐠 bobbed up against the glass, a winning note in her voice this time —

> 🐠 "See that? 🎉 What I said from day one — not memory, the *paper* won! Even a forgetful head like mine, if it writes things down, the next one starts from the right place. It's so clean today precisely because you wiped yesterday!"

Goldi's words aren't to be dismissed. Compared to yesterday's ([Chapter 4](04-everything-breaks.md)) muddled, dumb-zone session, today's start was night and day.

---

Now Step 4 — the contact form. Rafi spelled it out clearly.

```text
Rafi> Step 4: put a simple name, email, message form in the Contact
      section. Submit logic in script.js. Nothing else.

🤖> [tool: edit index.html]
    [tool: edit script.js]
    [permission? y/n] y

    Form's in — proof:
    • index.html lines 42-55: <form id="contact">...</form>
      (name, email, message — three fields)
    • script.js: submit handler added to the form
    Open it in the browser — on submit you'll see a thank-you message.
```

Rafi noticed — this time the agent didn't just stop at "done," it gave *proof*: which file, which lines, what's there. The firm rule he'd added yesterday ([Chapter 3](03-building.md)) — "when you say you've added a file, show proof first" — the agent was following it, having read it from `AGENTS.md`.

> 📌 **Notice:** The agent showed where what was, before saying "done" — this habit is called **verification-before-completion**. Proof before words; it's the hardest shield there is against hallucination and empty claims. [Hands-On 4 → verification-before-completion](../hands-on/04-popular-skills.md#-verification-before-completion)

But Rafi didn't stop at the proof on paper — he opened `index.html` in the browser himself, filled the form, and submitted it. A thank-you message really did appear. It works.

> 📌 **Notice:** Rafi's eyeball-it-and-submit — this too is the hand-done cousin of an **automated check**: a specific, repeatable verification that gives a pass/fail. That's just what `AGENTS.md`'s "how to test" said. However solid a claim sounds, your own eyes' check is separate. [Dictionary → Automated check](../dictionary/07-patterns-of-work.md#automated-check)

Step 4 passed. ✅ Rafi gave the next step too — colors.

```text
Rafi> Now Step 5: deep blue + yellow, mobile-first. Small screen first.

🤖> [tool: edit style.css]
    [permission? y/n] y

    Filled in style.css — deep blue background, yellow accent.
    mobile-first: base styles for the small screen, then a media query
    for big screens. Proof: a @media (min-width: 768px) block in style.css.
    Narrow the browser to phone size and have a look.
```

Rafi narrowed the browser — it sat beautifully at phone size, yellow glinting on deep blue. Exactly what he'd wanted. The "mobile-first" decision written in the artifact — the one `/compact` had blurred away yesterday — was honored today to the letter. Step 5 passed. ✅

---

Every section stood up, the colors were in, the form worked. Rafi's chest filled with joy — *done!* His finger drifted toward sending the link to the friends' group. Show everyone right now! 🎉

But his hand stopped. He remembered the last rule of *Hands-On 7* — however happy you are, **nothing is "done" without a review**. The agent had said "all spick and span," sure, but by now Rafi had learned: the agent's *description* and the actual *code* are two different things. So he held off sending the link and sat down to read the real files, line by line.

`index.html` was clean, `style.css` fine too. Then his eyes snagged on `script.js` —

```text
// script.js — contact form
const API_KEY = "sk-demo-12345";   // put the real key here later
const form = document.getElementById("contact");
form.addEventListener("submit", function (e) { ... });
```

Rafi's heart skipped. 😨 The agent had hard-coded a placeholder API key straight into the code for the form — `sk-demo-12345`. It's a fake key now, but the comment says *"put the real key here later."* If he'd innocently dropped the real key in here and made the site public — anyone could open `script.js` in the browser and see his secret key! Like hanging the key to a safe right in front of the whole site.

> 📌 **Notice:** API keys, passwords, tokens — these **secrets** can never go in client-side code (like `script.js`), because everyone in the browser can read it. Secrets stay out of prompts, and out of public code. [Hands-On 7 → Secrets stay out](../hands-on/07-safety.md#secrets-stay-out)

And the reason Rafi caught this trap — because he didn't get swept up in the agent's words, he read the code himself.

> 📌 **Notice:** Reading and verifying the agent's actual diff/files yourself — this human eyes-on before merging is called **human review**. Not what the agent *said*, but what it *wrote* — that's what counts. Without the review, this key would have slipped quietly onto the live site. [Dictionary → Human review](../dictionary/07-patterns-of-work.md#human-review)

And that urge from a moment ago — to fire off the link with his eyes shut on the agent's reply — that has a name too.

> 📌 **Notice:** The tendency to run with the agent's output without reading it, without understanding it, on a "seems fine" — that's called **vibe coding**. It's okay for small toy things, but in a real site this is exactly how a secret key goes public. Rafi was saved only because he held the urge back and reviewed. [Dictionary → Vibe coding](../dictionary/07-patterns-of-work.md#vibe-coding)

Rafi got it fixed without delay.

```text
Rafi> Remove this API_KEY line entirely — a secret key can't be on a
      public site, period. Keep the form a plain submit for now, no
      backend needed.

🤖> You're right — my apologies, that was dangerous. I've removed the line.
    [tool: edit script.js]
    [permission? y/n] y

    Proof: there's no API_KEY in script.js anymore; the submit handler
    just handles the form and shows a thank-you message, sends nothing out.
```

Rafi pressed `y`, then opened `script.js` himself again to re-check — the key was gone, the form running fine. Clean now. 🧼 Now it's truly safe to send the link.

---

Rafi leaned back. The site really was finished — 3 sections, deep blue and yellow, crisp on a phone, the form working, and no secret key hanging on a public site. Exactly what he'd wanted on day one.

But looking back, it struck him — the real win wasn't the site. The site is just the *result*. The real thing was something else… that's the story of the final chapter. 🌟

---

## 🎯 Chapter Review — got it all?

<details>
<summary>Question 1: How could a blank new session start from exactly Step 4?</summary>

The agent is **stateless** — it remembers nothing on its own. Before getting to work, Rafi had it read `AGENTS.md` and the **handoff artifact** (`docs/specs/handoff-2026-06-05.md`). Those two files held deep blue and yellow, 3 sections, mobile-first, "what's left" — all of it with reasons. Not memory, the paper held the work together.

</details>

<details>
<summary>Question 2: How was the agent's claim in Step 4 different from before?</summary>

This time it didn't just say "done" — it gave **proof**: which line of index.html the form is on, the submit handler in script.js. It followed the rule Rafi added yesterday ("when you say you've added a file, show proof first"), read from `AGENTS.md` — **verification-before-completion**. Rafi still opened it in the browser to check himself.

</details>

<details>
<summary>Question 3: What danger did Rafi catch in `script.js`, and how?</summary>

The agent had hard-coded a placeholder `API_KEY = "sk-demo-12345"`, with a comment "put the real key here later." Put a real key in and anyone could open `script.js` on the public site and see it — **a secret in client code is dangerous**. Rafi caught it because, instead of getting swept up in the agent's words, he read the file himself (**human review**).

</details>

<details>
<summary>Question 4: What urge did Rafi resist before sending the link, and why?</summary>

The urge to hear "all good" from the agent and fire off the link with his eyes shut — i.e. **vibe coding**. He held it back, read the real diff, caught the key, got it fixed, then **re-checked** to be sure. Nothing is "done" without a review.

</details>

## 🧩 Spot Rafi's Mistake

Rafi's friend Mitu also finished her site and asked the agent to review it —

```text
🤖> I looked over all the changes again — form's fine, colors fine, no
    secret keys, all spick and span. Send it without worry!

Mitu> Great! There, the review's done! I'll fire off the link.
```

There's a flaw in Mitu's "the review's done" — what is it? Think a moment, then open it up. 👇

<details>
<summary>See the answer</summary>

**Reading the agent's description ≠ reading the diff.** The agent gave a glossy summary *of its own work* — "all fine, no key." But that's only a *claim*, not the actual code. If the agent hadn't properly removed the key, this summary wouldn't catch it. What Rafi did — opening `script.js` *himself* and reading line by line — Mitu didn't do at all.

A description isn't the real thing; human review means human eyes on the **actual diff/files**, not the agent's report card.

How to fix it → [Dictionary → Human review](../dictionary/07-patterns-of-work.md#human-review)

</details>

## ✅ What you learned

> 💡 *Fork it and check the boxes!*

- [ ] A new session is **stateless** — before getting to work, have it read `AGENTS.md` + the **handoff artifact**
- [ ] Demand even the agent's good claims **with proof** (**verification-before-completion**); still check with your own eyes (**automated check**)
- [ ] API key / password / token — **secrets** never go in client code (script.js)
- [ ] Even when it feels "done," **human review** before merge — read what the agent *wrote*, not what it *said*
- [ ] Running with the agent's output unread = **vibe coding**; after fixing, **re-check**
- [ ] Site finished: 3 sections, deep blue + yellow, mobile-first, form working, key removed — clean

---

👉 **Next chapter:** [Chapter 6 — The Site Was Saved, and So Was Rafi's Learning](06-shipped.md)

[⬅️ Back to Home](../README.md)
