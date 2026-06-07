# 🤝 Contributing Guide

We'd love your help making this dictionary even better! 🎉 Fixing a mistake, a new example,
a better translation, or a fresh picture — every kind of contribution counts. The simple rules are laid out below.

> This repo has no build step — it's all just Markdown. So contributing is dead simple.

---

## ✍️ How to add or fix a word

Every word lives in a section file under `dictionary/`. Each word roughly follows this shape:

````markdown
### Token

A simple one- or two-line definition. Then an everyday, familiar example — not in a separate box,
but woven right into the flowing prose. If there's a caveat or common gotcha, weave that into the
prose too, without a separate label.

(Optional diagram: ```mermaid``` or SVG)

<details>
<summary>💬 In conversation</summary>
🙋 "..."  /  🧑‍🏫 "..."
</details>
````

The key idea: the explanation should read like flowing prose, not like every word stamped into the same
labeled-box template. Keep the `💬 In conversation` box, because it shows how the word comes up in real talk.

---

## 🗣️ Language and tone rules

| Rule | Example |
|---|---|
| Word heading = the English term | `Token` |
| Tone: simple and friendly, but grown-up — address the reader directly | not childish, like real human writing |
| It's fine to leave English tech words inline in the explanation | "model", "file", "context" |
| Weave one familiar **everyday example** into the prose for each word | an exam, a notebook, a goldfish... |
| 🐠 Goldi (the goldfish) = the guide for memory / statelessness — keep her consistent | |

Keep a term's wording **consistent across the whole repo** (e.g. always `context`, always `session`).
See the full list 👉 [Cheat Sheet](dictionary/00-concept-map-and-cheatsheet.md).

---

## ✅ Check before you submit

**1. That internal links work** (per GitHub anchors):

```bash
npm i github-slugger
node check-links.mjs   # use the script below
```

<details>
<summary>check-links.mjs (copy it)</summary>

The script used in the main repo's verification checks every `[..](file.md#anchor)` link. It builds the
slug from the heading with `github-slugger` and matches it. (Contributors are welcome to write their own
simple script too.)

</details>

**2. That Mermaid diagrams render:**

```bash
npm i -g @mermaid-js/mermaid-cli
mmdc -i yourfile.mmd -o out.svg   # if it passes without errors, you're good
```

**3. If you want to make a new GIF** ([VHS](https://github.com/charmbracelet/vhs)):

```bash
brew install vhs
cd assets/vhs && vhs your.tape
```
Commit the `.tape` source to the repo too, so others can rebuild it.

---

## 🔀 Pull Requests (PR)

1. **Fork** the repo.
2. Make a branch: `git checkout -b add-term-xyz`
3. Make your change and run the checks above.
4. Open a PR — briefly write what you added/changed and why.

Small PRs are best — one word or one fix at a time. 🙌

---

## 🙏 Acknowledgements

This project is inspired by Matt Pocock's [Dictionary of AI Coding](https://github.com/mattpocock/dictionary-of-ai-coding).
License: [CC BY 4.0](LICENSE) — use and modify freely, with credit.

You can contribute without writing any code — there are two ready-made issue forms: **🆕 New word request**
(asking for a word to be added) and **🐞 Found a mistake** (reporting an error or broken link). Just open a new
[Issue](https://github.com/dhrupo/dictionary-of-ai-coding-english/issues/new/choose) and pick one.

Got a question? Open an [Issue](https://github.com/dhrupo/dictionary-of-ai-coding-english/issues). Thank you! 💙
