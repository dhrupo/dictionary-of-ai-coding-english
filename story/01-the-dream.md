# Chapter 1 — The Dream and the First Prompt ✨

> Rafi is in ninth grade. The school science fair is coming up, and there's one dream burning in his head — his own portfolio site, something he can show the judges and his friends.
> He's finished Parts 1 and 2; now, for the first time, he's going to build something real with an agent. Come on, let's look over his shoulder.

[⬅️ Home](../README.md) · [⬅️ End of Part 2](../hands-on/07-safety.md)

---

Rafi opened the terminal. The picture in his head was crisp — his name, a few projects, a place to get in touch. But that picture was still only in *his* head. An agent can't read minds. Rafi forgot that little detail and typed out whatever came to him —

```text
Rafi> build me a nice portfolio site, make it good

🤖> Awesome! Building it now ✨
[tool: create index.html]
[tool: create style.css]
[permission? y/n] y

🤖> Done! I built you a clean portfolio site —
    • Name: "John Doe"
    • Theme: purple gradient
    • Sections: About, Services, Blog, Pricing, Testimonials
    • Text: "Lorem ipsum dolor sit amet..."
```

Rafi's face fell. 😟 Who's John Doe? Pricing for what? He isn't selling anything! And where did this purple come from? He never said a word about color.

> 📌 **Notice:** "make it good" is no yardstick at all for an agent — "good" means one thing to it and something else to Rafi. Without a measurable condition, the agent just guesses on its own. [Hands-On 3 → State success criteria](../hands-on/03-prompting-patterns.md#state-success-criteria)

And that made-up name, those fake sections, the random color — none of that was a coincidence either.

> 📌 **Notice:** Because Rafi said nothing, the agent filled the gaps *with its own guesses* — inventing a name, a color, sections, all of it. This tendency to confidently make things up has a name: hallucination. [Dictionary → Hallucination](../dictionary/04-failure-modes.md#hallucination)

Rafi nearly deleted the whole site to start over. But suddenly he stopped. 🛑

---

It came back to him — in *Hands-On 4* he'd read about a skill where the agent asks questions one at a time before writing any code. The fault wasn't the agent's; it was his prompt! He hadn't explained anything — just tossed out "make it good" and walked away. This time Rafi started differently —

```text
Rafi> Stop. First ask me questions, one at a time — understand what I want
      to build, then start. Only move to the next question once I've
      answered the one before it.

🤖> Got it, I won't write a single line of code until I understand. First
    question — how many sections do you want on the site, and which ones?

Rafi> Three — About, Projects, Contact.

🤖> Good. Who's this for? Who's going to see the site?

Rafi> The science fair judges and my friends.

🤖> I see — so it should be clean and professional, but with a bit of
    life to it. Any color preferences? Or should I propose one?

Rafi> Deep blue as the main color, and yellow as a little accent.

🤖> Great combination — deep blue for trust, yellow for brightness. Last
    question — what name goes in the About section?

Rafi> Rafi. R-A-F-I.
```

There it is! 🎉 This time the agent didn't write a single line of code — it just asked questions, one at a time. And with every answer, the picture in Rafi's head settled a little more firmly into the agent's head too.

> 📌 **Notice:** Having the agent ask you questions one at a time before any code — this ready-made skill is called brainstorming. Its whole job is to pull a hazy idea down into a clear picture. [Hands-On 4 → Brainstorming](../hands-on/04-popular-skills.md#-brainstorming)

This shared picture forming in two heads — it has a proper name, too.

> 📌 **Notice:** That shared picture of "what we're building," sitting in both the user's head and the agent's at once, is called the design concept. It isn't any single file — words, code, all of it is just an attempt to capture that understanding. [Dictionary → Design concept](../dictionary/07-patterns-of-work.md#design-concept)

And the way the agent firmed up that understanding by throwing question after question, Socrates-style — that technique is familiar to Rafi too.

> 📌 **Notice:** Asking question after question to nail down understanding before writing code — this technique is called grilling. The "get grilled first, code later" pattern from *Hands-On 3* is exactly what paid off here. [Dictionary → Grilling](../dictionary/07-patterns-of-work.md#grilling)

---

Rafi looked at the screen and smiled a little. The picture wasn't only in *his* head anymore — the agent knew it too: **3 sections** (About, Projects, Contact), **deep blue + yellow accent**, and it's being built for **the science fair judges and friends**. One picture in two heads — the job suddenly felt a whole lot easier.

Right then Goldi 🐠 bobbed up against the glass of the aquarium and whispered —

> 🐠 "Wow, that's a lovely picture you've got! But one thing — this whole design lives only in *words* right now, inside this running chat. Just like I forget everything three seconds later, the agent won't remember any of this when it shows up in a new session tomorrow! You've got to write it down somewhere, or it's back to square one."

She's right. A new session really does start from scratch — the proper name for that is *stateless*.

> 📌 **Notice:** The model doesn't remember anything on its own — every new session starts from absolute zero. That trait is exactly what stateless means. So if today's understanding isn't written down, it's lost by tomorrow. [Dictionary → Stateless](../dictionary/02-sessions-context-turns.md#stateless)

Rafi nodded — the next job, then, was to write this design down somewhere. But that's a story for the next chapter. For today, this much is a big win: a blurry dream is now a clear, shared picture. 🌟

---

## 🎯 Chapter Review — got it all?

<details>
<summary>Question 1: Why didn't Rafi's first prompt, "build a nice site, make it good," work?</summary>

"Good" can't be measured — it means different things to the agent and to Rafi. With no yardstick, the agent guessed on its own (wrong name, purple color, fake sections). What was needed was a measurable **success criterion**.

</details>

<details>
<summary>Question 2: Where did the agent get "John Doe," "Pricing," "Lorem ipsum"?</summary>

Nobody told it — the agent **made them up** on its own. This confident tendency to invent things is called **hallucination**. The bigger the gap, the more room for hallucination.

</details>

<details>
<summary>Question 3: What did Rafi do differently the second time, and what did it gain him?</summary>

He said — "ask questions one at a time first, then start." That's **brainstorming / grilling**. As a result, *before* any code was written, a shared **design concept** stood firm in both heads.

</details>

<details>
<summary>Question 4: Why did Goldi say the design "has to be written down"?</summary>

Because the model is **stateless** — a new session remembers nothing of what came before. Today's understanding lives only in the running chat; without writing it down, it's gone tomorrow.

</details>

## 🧩 Spot Rafi's Mistake

Rafi's friend Mitu, sitting beside him, said this to the agent about her game —

```text
Mitu> fix the bugs in my game and also build a new level and add sound too
```

What's wrong with this prompt? Think a moment, then open it up. 👇

<details>
<summary>See the answer</summary>

Two problems:

1. **Three jobs in one turn** — bug fix + new level + sound, all at once. The agent's attention splits three ways, and none of them comes out well. It should be broken up, one job per turn.

2. **No file paths** — which game, which file has the bug, where the level goes — none of it is stated. Hunting for it, the agent will start guessing again.

How to fix it → [Hands-On 3 → One job per turn](../hands-on/03-prompting-patterns.md#one-job-per-turn)

</details>

## ✅ What you learned

> 💡 *Fork it and check the boxes!*

- [ ] "make it good" doesn't work — you have to give a measurable **success criterion**
- [ ] Leave a gap and the agent fills it with guesses — that's **hallucination**
- [ ] Having the agent **ask questions** before any code (brainstorming / grilling) turns a hazy idea clear
- [ ] One picture in two heads = **design concept**
- [ ] The model is **stateless** — if today's understanding isn't written down, it's lost tomorrow
- [ ] Rafi's decisions: 3 sections (About, Projects, Contact); deep blue + yellow; for the judges and friends

---

👉 **Next chapter:** [Chapter 2 — The Design and the Plan](02-the-plan.md)

[⬅️ Back to Home](../README.md)
