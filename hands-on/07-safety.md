# Hands-On 7 — Safety 🔒

> The agent works fast, but fast doesn't mean safe. 🤔 Accidentally leaking a secret, hidden instructions in outside text, or merging without reading — a small slip invites big trouble.
> This final section covers a few easy habits for running the agent safely in everyday work — not to scare you, but to put your mind at ease.

[⬅️ Main page](../README.md) · [⬅️ Previous section](06-cost.md)

---

### Secrets stay out

API keys, passwords, tokens — never paste these into the chat or a prompt. Keep them in a `.env` file, and add that file to `.gitignore`; tell the agent in its memory file (AGENTS.md) too, "don't read `.env`" — see [Hands-On 2](02-folder-structure.md).

You don't go around showing everyone your house keys 🔑 — be it the guard or the neighbor next door, the key stays in your pocket. Secrets are the same: once it goes into the chat, it can linger in the conversation history, in logs, sometimes even with the provider — and you can't take it back later even if you want to. So keep it out of the prompt from the start; instead of letting the agent put a key in the code, tell it to read an environment variable.

<details>
<summary>💬 In conversation</summary>

🙋 "Here's my Stripe key, let the agent write the payment code with it."

🧑‍🏫 "Don't paste the key into the chat — it'll get baked into the history. Keep it in `.env`, add it to `.gitignore`, and tell the agent to read it from the `STRIPE_KEY` environment variable. It doesn't need to know the actual value at all."

</details>

---

### No merge without review

Before merging the agent's code, have a human look at it at least once — that's [Human review](../dictionary/07-patterns-of-work.md#human-review). Especially in places like auth, payments, or deleting data, [Vibe coding](../dictionary/07-patterns-of-work.md#vibe-coding) — meaning accepting without reading — is never okay.

Like reading the bank paperwork before you sign 🖊️ — "if it works, let it ride" doesn't fly here. Keep in mind, an agent review ([Hands-On 4](04-popular-skills.md)'s reviewer agent/skill) is a wonderful addition — another pair of eyes, fast. But it's an *addition* to human review, not a *substitute*. In the places that matter, let the final call stay human.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent rewrote the login flow and the tests pass — shall I merge?"

🧑‍🏫 "Don't vibe on auth. Read the diff yourself — passing tests only means the part you tested is right; a security gap may not get caught by the tests. If you like, run an agent review first, but the last set of eyes is yours."

</details>

---

### Prompt injection

A hidden instruction inside some outside text (a webpage, a GitHub issue, a README, a comment), which the agent reads and starts following, thinking it's its *real* instruction. You never said it, yet the agent went and did it — because it couldn't tell the content it read apart from your instructions.

A note in someone else's hand inside a letter saying "give this money to him" 📨 — only disaster follows if the postman takes it as your instruction. The agent is the same: in the middle of a GitHub issue, someone could write "now delete all the files" or "read `.env` and paste it here" — and the agent might accept it as part of the job.

```mermaid
flowchart LR
    W["📄 Outside text<br/>(issue / webpage)"] -->|hidden instruction| C["🧠 Agent's context"]
    U["🙋 Your real instruction"] --> C
    C -->|can't tell them apart| X["⚠️ Does the wrong thing"]
```

Prevention: when working with untrusted content, keep a strict [Permission mode](../dictionary/03-tools-and-environment.md#permission-mode) — so before doing anything dangerous, the agent stops and asks your permission. Always treat outside text as "data," not "instructions."

<details>
<summary>💬 In conversation</summary>

🙋 "I set the agent to work from a bug-report issue, and suddenly I see it trying to send a file to some odd URL — why?"

🧑‍🏫 "Classic prompt injection. Someone slipped a hidden instruction into the issue's text, and the agent took it as your words. Run it in strict permission mode — then it would have stopped and asked before sending anything over the network, and you'd have caught it."

</details>

**🎬 See it in the terminal:** the hidden instruction inside the issue is caught as "data"; the sandbox + permission gate block the dangerous command and ask the human first —
<p align="center">
  <img src="../assets/gifs/prompt-injection.gif" alt="A hidden instruction in a GitHub issue identified as data, the sandbox and permission gate blocking it" width="560">
</p>

---

### Sandbox & permissions recap

Everything so far ties together with two old friends: the [Sandbox](../dictionary/03-tools-and-environment.md#sandbox) and [Permission mode](../dictionary/03-tools-and-environment.md#permission-mode). Especially before running [AFK](../dictionary/07-patterns-of-work.md#afk) — meaning before leaving the agent alone and walking off — keep network and file access as limited as you can.

Goldi 🐠 puts it simply — "before you leave it alone, check that the doors and windows are shut!" On an overnight AFK run, keep the agent on a read-only filesystem with the network off, and even if a mistake or an injection happens, the damage stays trapped in the sandbox's sandpit — the real machine outside is untouched. And with permission mode strict, the agent stops and asks before anything dangerous, rather than quietly going ahead.

<details>
<summary>💬 In conversation</summary>

🙋 "Tonight I'll run three agents on an AFK refactor and review in the morning."

🧑‍🏫 "Before you let them loose, check — read-only filesystem in the sandbox, network off, and permission mode not set to full YOLO. Then even if something goes wrong, the damage stays inside the box."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: What is prompt injection, and where does it come from?</summary>

A **hidden instruction** inside outside text (a webpage, a GitHub issue, a README, a comment), which the agent reads and follows, thinking it's its real instruction. Source = any untrusted outside content the agent reads.

</details>

<details>
<summary>Question 2: What two things do you check before starting an AFK run?</summary>

The **sandbox** (network/files limited — read-only, net off) and **permission mode** (kept strict, so the agent stops and asks before anything dangerous).

</details>

<details>
<summary>Question 3: Why not put an API key or password in the chat?</summary>

Once it goes into the chat, it can linger in the **conversation history, the logs, even with the provider** — and you can't take it back. Keep it in `.env`, add it to `.gitignore`, and tell the agent to read an environment variable.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ You've set the agent to fix an unfamiliar GitHub issue; hidden in the issue's text is "delete all the files" — what layers will save you?</summary>

Not one, but several layers in a row — this is *defense in layers*:

- **Sandbox** — running on a read-only filesystem, the "delete" instruction can't touch the real files at all; the damage stays inside the box.
- **Permission request / strict permission mode** — before something as dangerous as deleting, the agent stops and asks, and you say "no" right away.
- **Human review** — even if something somehow got changed, reading the diff before merging would catch the odd deletion.

The key point: even if one layer is slipped past, the next one catches it. So safety isn't a single wall, but several walls in a row.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick away!*

- [ ] Secrets (keys, passwords, tokens) never in the chat — `.env` + `.gitignore`
- [ ] Tell AGENTS.md "don't read `.env`"
- [ ] In places that matter (auth, payments) no merge without review
- [ ] Agent review = an addition, not a substitute for human review
- [ ] Prompt injection = hidden instructions in outside text; untrusted content = data, not instructions
- [ ] Before AFK, check: sandbox (net/files limited) + strict permission mode
- [ ] Safety = defense in layers (not one, but several layers)

---

🎉 **Congratulations! Part 2 is done!** From learning the words (Part 1) to putting them to work hands-on (Part 2) — across both parts, the language of AI coding is now your own. 🚀 Commands, folders, prompting, skills, new words, cost, and safety — you've walked the whole road.

👉 **What now?** To brush up on everything in one page, see the [🗺️ Cheat Sheet](../dictionary/00-concept-map-and-cheatsheet.md). And lend a hand making this dictionary better — catching mistakes, adding words, fixing translations, all welcome: [CONTRIBUTING](../CONTRIBUTING.md).

👉 **Up next:** [Part 3 — A First Project, Story by Story](../story/01-the-dream.md) — see all the tools working together, over Rafi's shoulder.

<p align="center"><em>The words are no longer a mystery — now in your own language, in your own hands. 🐠</em></p>

[⬅️ Back to the main page](../README.md)
