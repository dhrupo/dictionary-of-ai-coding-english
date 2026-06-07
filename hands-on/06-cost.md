# Hands-On 6 — Tokens and Cost 💰

> At the end of the month you see the bill and your jaw drops — "what burned through all that money?" 😳 The agent was just doing its job, so where did the cost go?
> This section covers the arithmetic of tokens and the everyday tricks for cutting costs — which model when, how the cache helps, and which habits burn money.

[⬅️ Main page](../README.md) · [⬅️ Previous section](05-new-terms.md)

---

### Token pricing

Providers usually price per million tokens — and not all tokens cost the same: [Input tokens](../dictionary/01-the-model.md#input-tokens) are relatively cheap, [Output tokens](../dictionary/01-the-model.md#output-tokens) are several times more expensive, and [Cache tokens](../dictionary/01-the-model.md#cache-tokens) are the cheapest of all.

Think of your electricity bill ⚡ — not a fixed monthly fee, but a tally of how many units you burned. The more you talk to the agent, the more it reads and writes, the more tokens "burn." No need to memorize specific numbers — prices change all the time; just keep the ratio in mind: reading is cheap, writing is expensive, and reusing something already read is the cheapest of all.

<details>
<summary>💬 In conversation</summary>

🙋 "Output and input — same thing pricewise, right?"

🧑‍🏫 "Not at all. Output tokens are several times more expensive. So before you have the agent write piles of code or long explanations, think — writing (output) costs far more than reading (input)."

</details>

---

### Which model when (Model tiers)

A big [Model](../dictionary/01-the-model.md#model) means more intelligent, but expensive and slow; a small model means cheap and fast, but less deep. Hand simple, mechanical jobs to a small model, and save complex planning or design for a big one.

You walk to the corner shop 🚶 — you only pull the car out for the big market across town. A rename, fixing formatting, a small bug — burning a big model on these is just wasting money. You can swap mid-session with `/model` from [Hands-On 1](01-cli-commands.md) — go up for the hard parts, come down for the easy ones.

<details>
<summary>💬 In conversation</summary>

🙋 "I'm doing every job on the default big model — that's fine, right?"

🧑‍🏫 "For complex design, it's fine, but running the big one even for all the little jobs all day means burning money for no reason. Use `/model` to drop down to the small one for easy jobs — it'll be faster and cheaper too."

</details>

---

### Cache-friendly habits

Recall the key point of the [Prefix cache](../dictionary/01-the-model.md#prefix-cache): if the opening part of the conversation stays unchanged, the provider doesn't reprocess it — it reuses the old one, so it's cheaper and faster.

Goldi 🐠 gets this well — "if the start stays the same, no need to read it from scratch!" So make it a habit: don't change AGENTS.md or your opening prompt too often, and keep the early part of a long session as stable as you can. Shuffle a single word around at the start and the cache "misses" — and then the whole opening gets reprocessed at full price.

<details>
<summary>💬 In conversation</summary>

🙋 "Tell me one easy habit to keep my sessions fast and cheap."

🧑‍🏫 "Keep the opening part of the session stable — don't keep editing AGENTS.md or your starting instructions. If the start stays the same, the prefix cache hits, the provider doesn't reprocess that part — and that saves you both money and time."

</details>

**🎬 See it in the terminal:** if the start stays the same, cache hit (cheap, fast); edit AGENTS.md and the prefix changes, cache miss — the whole opening reprocessed at full price —
<p align="center">
  <img src="../assets/gifs/cache-hit.gif" alt="Cache hit with a stable prefix, cache miss and full reprocessing when AGENTS.md is edited" width="560">
</p>

---

### Cost-saving checklist

Take up a few of these everyday habits and the bill drops a lot. The root of why it costs is the [Context window](../dictionary/02-sessions-context-turns.md#context-window) — every turn, that entire window goes back to the provider, so the heavier it is, the higher the cost.

- **Small jobs on a small model.** Don't burn a big model on simple, mechanical work.
- **One job per turn.** Pile a jumble of things on at once and the agent gets confused and burns more tokens too — see [Hands-On 3](03-prompting-patterns.md).
- **Don't let long, rambling chats pile up.** The whole chat gets re-sent every turn = paying for the entire history each time. When you switch tasks, use `/clear` (a fresh start) or `/compact` (keeping a summary) from [Hands-On 1](01-cli-commands.md).
- **Send heavy searching to a subagent.** Move the work of rummaging through a big codebase to a separate subagent and the main session's window stays light — see [Hands-On 4](04-popular-skills.md).

<details>
<summary>💬 In conversation</summary>

🙋 "I'm working in the same session all day and the bill is shooting up — why?"

🧑‍🏫 "That long session is the reason. The context window is huge now, and the whole thing goes again every turn. When the task changes, `/clear`, and if you want to keep the thread, `/compact` — both lighten the window and bring the cost down."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: Input or output tokens — which is more expensive?</summary>

**Output** tokens are several times more expensive (what the agent *writes*). Input (what gets sent in) is relatively cheap, and cache tokens are the cheapest of all.

</details>

<details>
<summary>Question 2: How does the prefix cache "hit"?</summary>

When the **opening part of the conversation stays unchanged**. Then the provider, instead of reprocessing that part, reuses the previous one — cheaper and faster. Change the start and the cache misses.

</details>

<details>
<summary>Question 3: Why are long, rambling chats expensive?</summary>

Because **the whole chat is re-sent to the provider every turn** — you pay for the entire context window each time. The longer the chat, the higher the cost per turn.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ At the end of the month the bill has suddenly doubled! Name three possible causes and their fixes.</summary>

- **You're doing every job on the big model.** → Use `/model` to drop down to a small model for simple, mechanical work.
- **You're running long, rambling sessions.** → The whole window goes again every turn; when you switch tasks, `/clear`, and if you want to keep the thread, `/compact`.
- **You're changing AGENTS.md or your opening prompt too often.** → The prefix cache misses each time and the whole opening gets reprocessed at full price; keep the early part stable.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick away!*

- [ ] Priced per million tokens (not specific numbers — remember the ratio)
- [ ] Input cheap < output expensive; cache tokens cheapest of all
- [ ] Small, mechanical jobs on a small model, complex jobs on a big one (`/model`)
- [ ] Keep the opening part stable and the prefix cache hits — cheap and fast
- [ ] One job per turn; don't let long, rambling chats pile up (`/clear` / `/compact`)
- [ ] Heavy searching to a subagent — the main session's window stays light

---

👉 **Next section:** [Hands-On 7 — Safety](07-safety.md)

[⬅️ Back to the main page](../README.md)
