# Chapter 6 — The Site Was Saved, and So Was Rafi's Learning 🎉

> Over five chapters, Rafi has dragged a hazy dream all the way to a real site — past so many mistakes, so many stumbles. Today is science fair day.
> This final chapter has no new terms — only a look back: which mistakes, exactly, did Rafi make, and each time, which tool saved him? Come on, one last time.

[⬅️ Home](../README.md) · [⬅️ Previous chapter](05-review-and-rescue.md)

---

The science fair hall. Rows of long tables, gleaming posters, and a thump-thump in Rafi's chest. His turn came. The judge stood before the table — in hand, not a laptop, but a **phone**. Rafi said the link, and the judge typed it into the phone and opened the site.

Onto the screen bloomed a deep blue background, yellow glinting over it. Three sections — About, Projects, Contact — sitting neatly on the small phone screen, nothing spilling over, no squinting to read the text. The judge ran a finger to scroll, typed a name into the contact form and submitted — a thank-you message floated up.

"Nice, it shows up perfectly on a phone," the judge nodded. Rafi's chest went light. 😌 That little question from Chapter 2 — *"will it look right on my phone?"* — won right here today. Because he'd thought ahead about the judge viewing on a phone, the **mobile-first** decision got locked in, and today it paid off.

Beside him, Mitu nudged him with an elbow — "Yours came out awesome!" Rafi smiled. The site did turn out nice, sure, but looking back, it struck him — the real thing isn't the site. The real thing is all the **mistakes** he made over these few days, and the way he learned to **recover** from each one.

Home again, Rafi opened a notebook and sat down. He wrote — "My Mistake Log."

---

## 📒 Rafi's Mistake Log

> Each mistake, made just once, taught Rafi one tool. The mistakes are the real teachers — the chart below is a map of the whole story.

| Mistake | Chapter | The weapon that saved him |
|---|---|---|
| Hazy prompt — "build a nice site, make it good" | [1](01-the-dream.md) | [State success criteria](../hands-on/03-prompting-patterns.md#state-success-criteria) + [brainstorming](../hands-on/04-popular-skills.md#-brainstorming) |
| Keeping the design only in his head/words — written nowhere | [1→2](02-the-plan.md) | Writing it into [AGENTS.md](../dictionary/06-memory-and-steering.md#agentsmd) + [ready-made templates](../templates/README.md) |
| Accepting the plan with eyes shut — the mobile gap unspotted | [2](02-the-plan.md) | [grill-me](../hands-on/04-popular-skills.md#-grill-me) — "will it look right on a phone?" |
| Trusting the agent blindly — the fake `bootstrap-bangla.js` | [3](03-building.md) | Spotting [hallucination](../dictionary/04-failure-modes.md#hallucination) + [verification-before-completion](../hands-on/04-popular-skills.md#-verification-before-completion) |
| The agent drifting off into style.css — watching silently | [3](03-building.md) | [Pressing ESC to stop it](../hands-on/01-cli-commands.md#esc-stopping) |
| Dragging the session on too long — pink theme, old question, wrong file | [4](04-everything-breaks.md) | Spotting [the signs of the dumb zone](../dictionary/04-failure-modes.md#smart-zone) |
| Trusting `/compact` alone — mobile-first blurred away | [4](04-everything-breaks.md) | [handoff](../hands-on/04-popular-skills.md#-handoff) + artifact |
| Wanting to `/clear` without writing an artifact (Mitu's near-miss) | [4](04-everything-breaks.md) | [Handoff artifact](../dictionary/05-handoffs.md#handoff-artifact) first, clear after |
| Thinking "the review's done" from reading a summary (Mitu's mistake) | [5](05-review-and-rescue.md) | [Human review](../dictionary/07-patterns-of-work.md#human-review) — reading the real diff |
| The secret `API_KEY = "sk-demo-12345"` left in the code | [5](05-review-and-rescue.md) | [Reading the diff + secrets stay out](../hands-on/07-safety.md#secrets-stay-out) |

Filling out the log, Rafi realized one thing — the right-hand column of each row is really a **habit**, not a magic spell. Grill first, write it down, demand proof, read the diff — these are what saved him again and again. The site was the result; these habits were the real harvest.

Right then, from the home aquarium, Goldi 🐠 bobbed up one last time —

> 🐠 "See that? My memory stayed the same three seconds it always was — but you, you learned *all of it* over these few days! Just remember one thing: the way I forget, the agent forgets too. So the job of writing things down is now **yours**. With the paper there, there's nothing to fear even when memory fades. Take care! 👋"

---

## 🎯 Chapter Review — got the whole story?

<details>
<summary>Question 1: The judge opened the site on a phone and it all looked crisp — behind that, which decision from which chapter?</summary>

The **mobile-first** decision from [Chapter 2](02-the-plan.md). Rafi used **grill-me** to ask the plan "will it look right on a phone?" — and that surfaced the gap that the judges would view it on phones. That little question paid off today.

</details>

<details>
<summary>Question 2: "Hallucination" came up twice in the whole story — where, and what caught it both times?</summary>

First in [Chapter 1](01-the-dream.md) — on the hazy prompt the agent made up John Doe, Pricing, purple color on its own. Second in [Chapter 3](03-building.md) — it wired in a `bootstrap-bangla.js` that doesn't exist. Both times **checking with his own eyes** (opening the browser / reading the file) caught it — proof, not claims.

</details>

<details>
<summary>Question 3: Goldi's day-one whisper ("write it down, or you'll forget tomorrow") was proven true in which chapters?</summary>

In [Chapter 2](02-the-plan.md) writing `AGENTS.md`, in [Chapter 4](04-everything-breaks.md) writing the handoff artifact when the session slid into the dumb zone, and in [Chapter 5](05-review-and-rescue.md) the new stateless session reading that paper to start from the right place. **Memory fades, paper stays** — Goldi's words won.

</details>

<details>
<summary>Question 4: What near-mistakes did Mitu make through the story, and what habits do they teach?</summary>

Mitu wanted to `/clear` without writing an artifact ([Chapter 4](04-everything-breaks.md)) — teaches **handoff first, clear after**. And she thought "the review's done" from just reading the agent's summary ([Chapter 5](05-review-and-rescue.md)) — teaches **human review means reading the real diff**, not the report card.

</details>

## ✅ What you learned — the habits of the whole journey

> 💡 *Fork it and check the boxes! These aren't single words, they're single habits — you'll need these again and again in your own work.*

- [ ] **Grill first, code later** — for a hazy idea, brainstorm / grill-me first, then start
- [ ] **Write it down** — decisions into `AGENTS.md` + handoff artifact, with reasons (don't trust memory)
- [ ] **One job per turn** — break it into small steps, mistakes get caught in a small place
- [ ] **Demand proof** — don't trust "done" on its word; show where what is (verification-before-completion)
- [ ] **ESC when it drifts** — don't wait, stop it right then and re-aim
- [ ] **Know the signs** — forgetting old decisions / questions coming back / wrong file = dumb zone
- [ ] **Artifact first, `/clear` after** — reverse it and you lose every decision
- [ ] **Read the diff yourself** — human review means the actual code, not the agent's summary
- [ ] **Secrets out of code** — keys/passwords/tokens can't live in public code

---

## 🚀 Your turn

Rafi's story ends here — but yours is just beginning. Everything he learned by making mistakes, you're starting out *knowing*. Now sit down for your own first session —

- **Copy the templates** — no need to reinvent the wheel. Copy `AGENTS.md` and `handoff-artifact.md` from the [templates folder](../templates/README.md) and fill the blanks with your own details.
- **Start your first session** — open [Hands-On 1](../hands-on/01-cli-commands.md) and run the commands by hand; start with a small task, one step at a time, like Rafi.
- **Keep the cheat sheet beside you** — can't recall a term? It's all on one page in the [cheat sheet](../dictionary/00-concept-map-and-cheatsheet.md); keep it open in a tab.
- **Practice a little every day** — the [30-day practice path](../30-days.md) — make Rafi's habits your own, one a day.

Mistakes will happen — they will. But now you know which tool to pull out when. And remember Goldi's last words: the job of writing things down is now yours.

---

## 🏁 The end of three parts

You've come the whole way —

- **Part 1** — you learned the words: stateless, context, hallucination, handoff — the language of AI coding.
- **Part 2** — you got to know the tools: commands, templates, skills, safety — hands-on.
- **Part 3** — you saw them in use: riding on Rafi's shoulder, watching every word and tool roll into a real piece of work.

Words → tools → use — across these three layers, AI coding is no longer a mystery; it's your own language now.

And this book is just like Rafi's site — never "done," always able to get better. Spot a mistake, get an idea to make the story clearer, or want to add a mistake log of your own — pitch in: [CONTRIBUTING](../CONTRIBUTING.md). Just as Rafi learned, this book too gets a little better in everyone's hands.

<p align="center"><em>Rafi's dream came true — now it's your turn. Memory fades, paper stays; mistakes happen, habits save you. 🚀🐠</em></p>

[⬅️ Back to Home](../README.md)
