<h1 align="center">📖 Dictionary of AI Coding</h1>
<p align="center"><em>The hard words of AI-assisted coding — in plain English, with pictures and examples.</em></p>

---

## 😟 Does AI coding feel hard? Don't worry!

When you sit down to learn coding with AI, you're suddenly surrounded by intimidating words — *token, context window, hallucination, harness* — and your head starts spinning just hearing them. 😵 It feels like this is territory reserved for the big experts.

**But that's really not true at all.** Behind every one of these words hides a perfectly simple idea — all it takes is someone explaining it clearly. That's exactly what this dictionary does: it opens up each word with everyday, familiar examples, with pictures, and with samples of real conversations.

> 🎯 **Who is it for?** Anyone. Knowing nothing about AI beforehand won't hold you back — all you need is a little curiosity.

> 😟 **"AI will take my job," "my English isn't great"...?** Read this first 👉 [Busting the Myths (FAQ)](FAQ.md)

> 🌏 Prefer Bangla? This book is also available in Bengali → [dictionary-of-ai-coding-bangla](https://github.com/dhrupo/dictionary-of-ai-coding-bangla)

> 🐠 **Let us introduce you to Goldi** — our guide, a goldfish whose memory supposedly lasts only 3 seconds!
> Throughout the book she'll keep reminding you of one fun truth: **an AI model remembers nothing on its own** — just like Goldi.

<p align="center">
  <img src="assets/svg/goldi.svg" alt="Goldi — our goldfish guide" width="460">
</p>

---

## 📚 How to read this

- 🔢 **The sections are arranged from easy to hard** — you'll understand best if you read them one by one from the start.
- 🌟 Every word is explained with an **everyday, familiar example** — tied to something you already know.
- 💬 Check the **"In conversation"** box to see how the word shows up in real talk — in a short exchange between two people.
- 🎯 At the end of each section there's a **🎯 Section Review** quiz, a **🧩 Mini-Challenge**, and a **✅ Learning Checklist** — fork the repo and tick the boxes off!

---

## 📑 Table of Contents

### Part 1 — Learning the Words 📖

| # | Section | What you'll learn |
|---|--------|----------|
| 1 | [🧠 The Model](dictionary/01-the-model.md) | What sits at the heart of AI, how it learns and builds answers |
| 2 | [💬 Sessions, Context & Turns](dictionary/02-sessions-context-turns.md) | How AI "remembers" what was said earlier |
| 3 | [🧰 Tools & Environment](dictionary/03-tools-and-environment.md) | How AI reads files, writes code, gets work done |
| 4 | [⚠️ Failure Modes](dictionary/04-failure-modes.md) | When and why AI makes mistakes, and how to spot them |
| 5 | [🤝 Handoffs](dictionary/05-handoffs.md) | Passing work from one session to the next |
| 6 | [🧭 Memory & Steering](dictionary/06-memory-and-steering.md) | Helping AI remember and keeping it on the right track |
| 7 | [🛠️ Patterns of Work](dictionary/07-patterns-of-work.md) | How you actually work with an agent |
| 🎓 | [What Next?](dictionary/08-what-next.md) | You've learned the words — now put them to use |

### Part 2 — Hands-On 🛠️

| # | Section | What you'll learn |
|---|--------|----------|
| 1 | [CLI Command Guide](hands-on/01-cli-commands.md) | `/clear`, `/compact`, plan mode — everyday commands, hands-on |
| 2 | [AI-Friendly Folder Structure](hands-on/02-folder-structure.md) | AGENTS.md, `.claude/` — which file goes where, who reads what and when |
| 3 | [Prompting Patterns](hands-on/03-prompting-patterns.md) | Bad prompt → good prompt, in 5 patterns |
| 4 | [Popular Skills & Workflows](hands-on/04-popular-skills.md) | From brainstorming to handoff — which skill, when |
| 5 | [New Terms](hands-on/05-new-terms.md) | RAG, hooks, plan mode — 17 words beyond the main dictionary |
| 6 | [Tokens & Cost](hands-on/06-cost.md) | Where the bill comes from, and how to cut it |
| 7 | [Safety](hands-on/07-safety.md) | secrets, review, prompt injection |

### Part 3 — A First Project, Told as a Story 📜

| # | Chapter | What happens |
|---|--------|--------|
| 1 | [✨ The Dream and the First Prompt](story/01-the-dream.md) | Rescued from the swamp of a vague prompt by brainstorming |
| 2 | [📐 Design and Planning](story/02-the-plan.md) | Writing decisions down in AGENTS.md, checking them in plan mode |
| 3 | [🧱 Building Begins](story/03-building.md) | Moving forward step by step, eyeballing each step |
| 4 | [🌪️ Everything Breaks!](story/04-everything-breaks.md) | Saved from the dumb zone by a handoff, then `/clear` |
| 5 | [🔍 The Final Step and the Review](story/05-review-and-rescue.md) | Bringing an empty session up to speed with artifacts, the final push at review |
| 6 | [🎉 The Site Is Saved, and Rafi Learned Too](story/06-shipped.md) | Looking back — which mistakes, which tools saved the day |

> 🧰 Comes with [templates/](templates/README.md) — copy the starter files used in the story straight into your own project.

> 🗓️ **Done reading? Now practice:** [The 30-Day Practice Path](30-days.md) — one small mission a day, and the first two weeks need nothing installed.

**Part 1 has 60+ words, Part 2 has 7 hands-on guides, and Part 3 has a 6-chapter story.** 🎉

> 🗺️ **In a hurry? See it all on one page:** [Concept Map & Cheat Sheet](dictionary/00-concept-map-and-cheatsheet.md) — how all the words connect + one-line meanings for 62+17 words, for quick revision. · Looking for a specific word? [Alphabetical Index](dictionary/word-index.md)

---

## 🙏 Acknowledgements & Inspiration

This dictionary is **inspired by and adapted into Bangla from** Matt Pocock's wonderful **[Dictionary of AI Coding](https://github.com/mattpocock/dictionary-of-ai-coding)**. Full credit for the original idea and word list goes to him. 💙

What's new in this adaptation:
- 🌍 Written in plain yet grown-up language
- 🖼️ A diagram or picture for every concept
- 🌟 Everyday, familiar examples
- 📝 A review quiz and mini-challenge in every section
- 🛠️ Part 2: CLI commands, folder structure, popular skills — hands-on content beyond the original dictionary
- 📜 Part 3: the whole workflow brought together in Rafi's story + copy-ready templates/

**Credit for the structural patterns in the `templates/` folder:**
- 🧩 [poshan0126/dotclaude](https://github.com/poshan0126/dotclaude) — the way the `.claude/` folder shares agents/skills/rules/hooks
- 📚 [nkb-bd/ff-team-skills](https://github.com/nkb-bd/ff-team-skills) — the skill-library pattern and keeping a `references/` folder in each skill

> To learn more about the original English dictionary and AI engineering: [aihero.dev](https://www.aihero.dev/ai-coding-dictionary)

---

## 🤝 Want to contribute?

Fixing a mistake, a new example, a better translation, or a fresh picture — every kind of help is welcome! Take a look 👉 [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 📄 License

The content of this book is under the [**CC BY 4.0**](LICENSE) license — you can use, share, and modify it freely, just give credit. 🤝

---

<p align="center"><em>The vocabulary of AI coding is no longer a mystery. Start learning! 🚀</em></p>
