# Hands-On 5 — New Words (Beyond the Main Dictionary) 📖

> In Part 1 you learned 62 words — but in your day-to-day work you'll keep bumping into more: someone mentions a slash command, someone else RAG, someone else temperature. 🆕
> This section covers those extra words — in the same dictionary style, one at a time. After the core 62, these are your next step.

[⬅️ Main page](../README.md) · [⬅️ Previous section](04-popular-skills.md)

---

### Slash command

A short instruction that starts with `/` and never reaches the [Model](../dictionary/01-the-model.md#model) — the [Harness](../dictionary/01-the-model.md#harness) catches and runs it itself. There's a hands-on list of the everyday ones in [Hands-On 1](01-cli-commands.md).

Like the buttons on a TV remote 📺 — you're commanding the device, not the show. `/clear`, `/compact`, `/model` — none of these ever reach the agent's ears; the harness handles them on its own.

<details>
<summary>💬 In conversation</summary>

🙋 "I typed `/clear` and the agent didn't even understand 'clear'!"

🧑‍🏫 "It won't — that's a slash command, the harness catches it. If you want to say something to the model, write it as a plain sentence; the moment you start with `/`, it becomes the harness's job."

</details>

---

### Custom command

A [Slash command](#slash-command) you build yourself — and it's dead simple: drop a markdown file into the `.claude/commands/` folder, and the file's name becomes a command (`handoff.md` → `/handoff`). You met that folder back in [Hands-On 2](02-folder-structure.md).

Like a shortcut you create on your phone 📱 — an instruction you type again and again, set up once, and from then on it runs with a single tap. Take the `/handoff` command, for example — there's a full walkthrough of how to build it in [Hands-On 4](04-popular-skills.md).

<details>
<summary>💬 In conversation</summary>

🙋 "I'm tired of typing the same long handoff instruction at the end of every session."

🧑‍🏫 "Make a custom command — write the instruction once in `.claude/commands/handoff.md`. After that, just typing `/handoff` does it."

</details>

---

### Plan mode

The agent lays out a plan first and touches no files — coding only begins once you approve the plan. Think first, do later. Its close cousin is [Grilling](../dictionary/07-patterns-of-work.md#grilling) — both nail down a shared understanding before any code is written.

Like making a shopping list before you cook 📝 — decide what you need up front and you won't be wandering the market in a daze. With a plan in hand, the risk of the agent writing a pile of code in the wrong direction drops sharply.

<details>
<summary>💬 In conversation</summary>

🙋 "It's a big feature, and I'm worried the agent will misunderstand and write a ton of the wrong thing."

🧑‍🏫 "Go into Plan mode — it'll only show you the plan first and won't touch a single file. Let it write code only once you like the plan."

</details>

---

### Checkpoint / Rewind

At every step the agent takes, a save-point (a checkpoint) gets created; if something goes wrong, going back to an earlier safe checkpoint is what Rewind means ⏪. You saw this as a command in [Hands-On 1](01-cli-commands.md) under `/rewind`.

Like a save-point in a video game 🎮 — died mid-play? Start again from the last save; no need to replay the whole level from scratch. When the agent has scrambled everything over three steps, just go back to the checkpoint before the mess started and run it fresh.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent has botched everything over the last few steps — how do I undo?"

🧑‍🏫 "Rewind — go back to the checkpoint before the trouble began, and give a fresh instruction from there. Every step has a save, after all."

</details>

---

### Hooks

A script that runs all by itself when a specific event happens — say, automatically running the linter after every file edit. You don't have to tell the agent separately; the moment the event happens, the hook fires. It's a way of wiring up an [Automated check](../dictionary/07-patterns-of-work.md#automated-check) so it happens on its own.

Like a motion-sensor light by a door 💡 — someone walks up and the light comes on; no one flips a switch. Event (someone at the door / a file gets edited) → reaction (the light comes on / the linter runs), all on its own.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent edits files sometimes but forgets to format them."

🧑‍🏫 "Set up a hook — the formatter will run on its own on the 'file edit' event. Whether the agent remembers or not, the hook runs just the same."

</details>

---

### Git worktree

A way to keep several separate working copies of the same git repo side by side — each on its own branch, with its own files. So a handful of agents can work alongside each other, none rummaging through another's files. When you launch a bunch of agents together in an [AFK](../dictionary/07-patterns-of-work.md#afk) run, this is the real trick that keeps them apart.

Like handing several separate copies of the same book to several people 📚 — each marks up their own copy, and no one's notes bleed onto another's pages. At the end, you can review and merge everyone's changes separately.

<details>
<summary>💬 In conversation</summary>

🙋 "I put three agents on a refactor at once — and they're erasing each other's changes!"

🧑‍🏫 "That's exactly what happens when three of them work on the same copy. Give each agent its own git worktree — separate folder, separate branch. Then there's no more collision."

</details>

---

### Headless mode

Running the agent with no chat UI at all — straight from a script, or inside a CI pipeline. Giving commands, taking answers, all through code; no human sitting in front, typing.

Like a driverless automatic metro 🚇 — no one's holding the wheel, yet it runs and stops right on time. In headless mode too, the agent does the whole job on its own, with no human hand on the interface.

<details>
<summary>💬 In conversation</summary>

🙋 "I want a review to run automatically by an agent on every PR — not me sitting and doing it by hand each day."

🧑‍🏫 "Then run it in headless mode — call the agent right from a CI script; no chat window needed. The script reads the answer and puts it to use in the next step."

</details>

---

### Background agent

An agent quietly chugging along in the background, one you're not staring at every moment. The term is in use, sure — but a word of caution: it pulls attention toward the machine. To convey the *kind* of work, Part 1's word [AFK](../dictionary/07-patterns-of-work.md#afk) does the job better — because the real point isn't that the machine is running "in the background," it's that **the user has stepped away from the keyboard**.

Like a washing machine running in the background 🧺 — but the focus isn't on the machine, it's on you: you've gone off to do something else in the meantime. That "going off" is what AFK captures well, not "background."

<details>
<summary>💬 In conversation</summary>

🙋 "Should I just run this on a background agent?"

🧑‍🏫 "Go ahead, but use the term carefully. Saying 'background' makes it sound like the machine is the main thing. Say AFK instead — because the point is that you're stepping away, which is exactly why keeping the sandbox and permissions right matters."

</details>

---

### Thinking tokens

The "rough draft thinking" the model produces for itself before writing the final answer — those are thinking tokens. They aren't part of the final answer, but on the billing ledger they're counted as [Output tokens](../dictionary/01-the-model.md#output-tokens) all the same.

Like the rough-work sheet in an exam ✍️ — where you scratch out messy calculations before writing the answer. The rough sheet costs the same as any page; the model's thinking is the same — unseen, but it still costs.

<details>
<summary>💬 In conversation</summary>

🙋 "The answer is short, so why did so many tokens burn?"

🧑‍🏫 "Before the final answer, the model spent a lot of thinking tokens — like rough work. Those count as output and cost just the same, even though you didn't see all of it on screen."

</details>

---

### Temperature

A knob that measures the "daring" of the model's answers: low means cautious, monotonous, the same kind of answer over and over; high means creative, but with a bigger risk of going haywire. It ties directly to Part 1's [Non-determinism](../dictionary/01-the-model.md#non-determinism) — the higher the temperature, the more wildly the dice tumble.

Like the level of spice in cooking 🌶️ — go light and it suits everyone but tastes plain; go heavy and it's delicious, but now and then it can burn your mouth. You set the knob to fit the dish.

<details>
<summary>💬 In conversation</summary>

🙋 "In code generation it sometimes invents bizarre things."

🧑‍🏫 "Turn the temperature down — the answers get more cautious and predictable. For poetry or stories you might want the opposite, but for code, low temperature is the safer bet."

</details>

**🎬 See it in the terminal:** at low temperature, the same safe answer over and over; at high temperature, wild, creative, risky —
<p align="center">
  <img src="../assets/gifs/temperature.gif" alt="The same answer at low temperature, varied wild answers at high temperature" width="560">
</p>

---

### RAG

**Retrieval-Augmented Generation** — before answering, the model first goes and fetches the relevant information, then writes its answer with that in front of it. Instead of relying on its own internal memory, it pulls in fresh information each time. It's an automatic way of supplying [Contextual knowledge](../dictionary/04-failure-modes.md#contextual-knowledge).

Like an open-book exam 📖 — no need to memorize everything; read the question, first find the right page in the book, then write your answer from there. Fewer mistakes, and fresher facts too.

<details>
<summary>💬 In conversation</summary>

🙋 "The company's entire documentation won't fit in the context window."

🧑‍🏫 "No need to cram it all in — use RAG. Figure out what the question needs, fetch just that part into the context, then answer. Like an open-book exam."

</details>

**🎬 See it in the terminal:** RAG first searches the docs, pulls the needed file into context, then answers from it — open-book, not from memory —
<p align="center">
  <img src="../assets/gifs/rag.gif" alt="RAG searches the docs, attaches refunds.md, and gives an open-book answer" width="560">
</p>

---

### Embedding

A technique for turning text into a numeric "address" based on meaning — text with similar meaning gets a nearby address. That makes finding things that are similar in meaning easy. The search part of [RAG](#rag) is often done with exactly these embeddings.

Like the subject-based shelves in a library 🗂️ — all the cookbooks on one shelf, all the history books on another. Go looking for a book and the nearby topic is on the nearby shelf. Embeddings work the same way: a nearby address means a nearby meaning.

<details>
<summary>💬 In conversation</summary>

🙋 "I get RAG, but how does it find the 'relevant part' — just by matching words?"

🧑‍🏫 "Not by words, by meaning — using embeddings. The question and every chunk of the docs get turned into numeric addresses; the closest addresses are the ones pulled in."

</details>

---

### Fine-tuning

Polishing a ready-made model a bit further on your own data — which in effect means nudging its [Parameters](../dictionary/01-the-model.md#parameters) all over again. It's a smaller version of [Training](../dictionary/01-the-model.md#training) — expensive, fiddly, and quick to go stale. So almost always, getting by with [Contextual knowledge](../dictionary/04-failure-modes.md#contextual-knowledge) is cheaper.

Like sending a seasoned cook back to culinary school 👨‍🍳 — you can teach them, but it costs both time and money, plenty of both. Far easier to just hand them the new recipe on the spot (context).

<details>
<summary>💬 In conversation</summary>

🙋 "Should I fine-tune the model to teach it our codebase?"

🧑‍🏫 "That changes the parameters themselves — effectively a new model, and the cost is huge. For a single project, don't go that far; put the needed stuff in context or use RAG. Far cheaper."

</details>

---

### Streaming

Instead of waiting for the model to finish the whole answer, it shows each [Token](../dictionary/01-the-model.md#token) on screen the moment it's produced. This arrival of tokens one by one is just the nature of [Next-token prediction](../dictionary/01-the-model.md#next-token-prediction) — streaming simply brings it straight before your eyes.

Like food coming to the table the moment it's cooked 🍽️ — no sitting around waiting for the whole spread to be laid out at once; whatever's ready comes first. So the wait feels shorter, and you can see the work moving along.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent's gone silent — has it hung?"

🧑‍🏫 "With streaming on, you'd never have wondered — tokens would appear before your eyes the moment they were produced, and you'd know the work was moving. No sitting around waiting for the whole answer."

</details>

---

### Plugin

Commands, skills, and agents — one or more things bundled together into a single package that all gets added with one install. No hassle of setting each one up separately.

Like a tiffin-box set 🍱 — rice, dal, curry, each in its own bowl, but all packed in one bag; pick it up and you've got the whole meal. A plugin is the same — the whole set in one package.

<details>
<summary>💬 In conversation</summary>

🙋 "I want to grab a whole team's workflow — commands, skills, reviewer agent — all at once."

🧑‍🏫 "No need to set them up one by one — if it's packaged as a plugin, one install brings the whole set."

</details>

---

### Marketplace

A place to find and download [Plugins](#plugin) — people in the community share their own packages here. You've already seen plenty of which skill-patterns are out there in [Hands-On 4](04-popular-skills.md).

Like the app store on your phone 🛍️ — search for what you need, install it if you like it, no building from scratch. You put someone else's hard work to use for yourself in a single click.

<details>
<summary>💬 In conversation</summary>

🙋 "Do I have to write all these skills by hand myself?"

🧑‍🏫 "No, no — a lot of it is already neatly packaged in the marketplace, like an app store. Find the plugin you need and install it, then tweak it to your taste if you have to."

</details>

---

### SKILL.md

The recipe file for a [Skill](../dictionary/06-memory-and-steering.md#skill). Inside are three things: a `name`, a `description` (the agent reads this to know when the skill should *trigger*), and the steps of the work. It's just this description that loads first, the rest only when needed — that's [Progressive disclosure](../dictionary/06-memory-and-steering.md#progressive-disclosure). There's a full hands-on walkthrough of building a `SKILL.md` in [Hands-On 4](04-popular-skills.md).

Like a recipe card in cooking 🍳 — at the top, the name and "when to make it," below, step-by-step instructions. The agent reads the name part of the recipe to decide whether this dish is needed right now; only if it is does it dive into the steps inside.

🐠 Goldi's happy here — "I've got a three-second memory! But if it's written in the `SKILL.md` file, I don't have to remember it — the agent pulls it in itself when needed."

<details>
<summary>💬 In conversation</summary>

🙋 "The skill runs sometimes and not others — why?"

🧑‍🏫 "Look at the `description` in `SKILL.md` — that's the trigger. If you don't spell out clearly when the skill is needed, the agent won't know when to pull it in. Make the description clear."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: What happens to the answer when you raise the temperature?</summary>

The answer gets more **creative and varied**, but along with that the risk of it being **wild and unpredictable** goes up too. Low temperature = cautious, predictable, monotonous. For code, low is usually better.

</details>

<details>
<summary>Question 2: To teach it the company's docs — fine-tune or RAG/context?</summary>

Almost always **RAG / context** is cheaper and easier. Fine-tuning means nudging the parameters again — expensive, fiddly, and you have to redo it whenever the docs change. Putting the information straight into context or pulling it in via RAG is the practical choice.

</details>

<details>
<summary>Question 3: What's the difference between a Hook and a Skill?</summary>

A **Hook** runs by itself on a specific event (like a file edit) — no decision from the agent needed. A **Skill** the agent pulls in itself when needed (by reading the `SKILL.md` description). One is event-driven, the other agent-driven.

</details>

<details>
<summary>Question 4: Do thinking tokens cost money?</summary>

Yes — even though they don't show up in the final answer, they're counted as **output tokens**. Like the rough-work sheet in an exam; unseen, but it costs the same as any page.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ You want to teach the agent your company's own documentation — do you fine-tune, or use RAG/context? Why?</summary>

Almost certainly **RAG / context** —

- **Cost:** fine-tuning means nudging the parameters again (a smaller form of [Training](../dictionary/01-the-model.md#training)) — expensive and time-consuming. Putting the information in context is many times cheaper.
- **Staying fresh:** the docs will keep changing. RAG fetches the latest information each time; a fine-tuned model goes stale, and you have to retrain it all over again.
- **Reliability:** with RAG the answer rests on the [Contextual knowledge](../dictionary/04-failure-modes.md#contextual-knowledge) placed in front of it — easy to verify, and fewer hallucinations.

Bottom line: to teach it docs, fine-tuning is almost always overkill — RAG/context gets the job done.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick away!*

- [ ] Slash command = `/` instruction, the harness catches it
- [ ] Custom command = your own slash command in `.claude/commands/`
- [ ] Plan mode = plan first, code later (touches no files)
- [ ] Checkpoint / Rewind = a save at every step, ⏪ back on a mistake
- [ ] Hook = a script that runs by itself on a specific event
- [ ] Git worktree = multiple working copies, agents safely side by side
- [ ] Headless mode = running the agent from a script/CI with no UI
- [ ] Background agent = an agent running in the background (AFK is the better word for the *kind* of work)
- [ ] Thinking tokens = rough-draft thinking, costs as output
- [ ] Temperature = the "daring" knob for answers (low = cautious, high = wild)
- [ ] RAG = fetch first, then answer (an open-book exam)
- [ ] Embedding = turning text into a meaning-address; nearby address = nearby meaning
- [ ] Fine-tuning = nudging the parameters again; RAG/context is often cheaper
- [ ] Streaming = showing tokens the moment they're produced
- [ ] Plugin = one package of commands + skills + agents
- [ ] Marketplace = the plugin store (community-shared)
- [ ] SKILL.md = a skill's recipe (name + description-trigger + steps)

---

👉 **Next section:** [Hands-On 6 — Tokens and Cost](06-cost.md)

[⬅️ Back to the main page](../README.md)
