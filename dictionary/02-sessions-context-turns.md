# Section 2 — Sessions, Context & Turns 💬

> The model doesn't remember what came before — you haven't forgotten Goldi 🐠, surely. So how does it "remember"
> earlier parts of the chat while you talk to it? The secret hides in three words — session, context, turn.

[⬅️ Main page](../README.md) · [⬅️ Previous section](01-the-model.md)

---

### Stateless

Remembers nothing from before, starts completely fresh every time — that's stateless. The model gets the whole [Context window](#context-window) anew on every [request](01-the-model.md#model-provider-request), because that's the only way it has to see anything at all. The exact opposite is [Stateful](#stateful).

It's just like our Goldi 🐠 — one lap around the bowl and she's forgotten what happened before. Opening a new chat means a totally blank page in front of the model, not a trace of anything that came before.

<p align="center">
  <img src="../assets/svg/goldi.svg" alt="Goldi — a 3-second memory" width="460">
</p>

<details>
<summary>💬 In conversation</summary>

🙋 "Why does it forget the convention every time I [clear](05-handoffs.md#clearing)?"

🧑‍🏫 "The model is stateless — a new session starts empty-handed. If you want to carry something forward, write it into [AGENTS.md](06-memory-and-steering.md#agentsmd) or a memory file, and the harness will pull it in at the start of the session."

</details>

---

### Context

All the useful info the agent has at hand right this moment, taken together, is the context. Put simply, it's *what the agent knows right now* to do the job. 🧳

Picture the exam hall. Whatever's on your desk — the question paper, the answer booklet, the admit card — that's your "context." The book sitting on your shelf at home isn't on the desk, which means it's of no use at this moment. To "bring something into context" means picking it up and putting it on the desk.

<details>
<summary>💬 In conversation</summary>

🙋 "It keeps making up fields that don't even exist on the type!"

🧑‍🏫 "The type file isn't in the context — it's guessing from the call site. Have it read the definition first."

</details>

---

### Context window

Everything the model can *see* on each [request](01-the-model.md#model-provider-request), taken together, is the context window. It's limited, it varies by model, and it's the model's one and only window onto its entire world. 🪟

```mermaid
flowchart TB
    subgraph CW["🪟 Context Window (say, 200k tokens)"]
        direction TB
        S["System prompt"]
        H["Earlier conversation"]
        F["Files read"]
        N["Your new question"]
    end
    CW --> M["🧠 This is all the Model sees"]
```

Think of a whiteboard 🧑‍🏫 — you can only write as much as there's room for. Once the board fills up, you have to erase something old to write something new. The model's window is bounded just like that.

Here's a mistake a lot of people make — calling it "memory." 🚩 The two aren't the same. The context window is the workspace for right now; once the session ends, it's gone. The actual [Memory system](06-memory-and-steering.md#memory-system) is a completely different thing. It's because of this limit that pasting an entire monorepo into the prompt doesn't work — the window might be 200k tokens, while the whole repo could be five times that. Give only the files you actually need; let the rest stay behind tool calls.

<details>
<summary>💬 In conversation</summary>

🙋 "Can't I just paste the whole monorepo into the prompt?"

🧑‍🏫 "The context window is only 200k tokens — maybe a fifth of the whole repo. Give just the files you'll use, and leave the rest behind tool calls."

</details>

<p align="center">
  <img src="../assets/svg/context-window-fill.svg" alt="The context window filling up" width="460">
</p>

**🎬 See it in the terminal:** the context window fills up and slides into the dumb zone —
<p align="center">
  <img src="../assets/gifs/context-window.gif" alt="An animation of the context window filling up" width="560">
</p>

---

### Stateful

Carries earlier info forward — that's stateful. A [Session](#session) is stateful turn by turn, with the conversation piling up. And the result of all that piling up is that a long session slowly drifts toward the [dumb zone](04-failure-modes.md#smart-zone). The exact opposite of [Stateless](#stateless).

Say you keep a diary 📔 — what you wrote yesterday is still there today, untouched. The model itself is Goldi 🐠, but if the harness jots the conversation into the diary (that is, some file) and reads it back the next day, then from the outside the agent looks perfectly stateful. Not learning — just being read back to.

<details>
<summary>💬 In conversation</summary>

🙋 "It's remembered my preferences since yesterday — so the model has learned them?"

🧑‍🏫 "No, no, the agent is stateful because the harness wrote that into a memory file and reloaded it at the start of the session. The model itself saw nothing of yesterday."

</details>

---

### Agent

A [Model](01-the-model.md#model) gets dressed up with a [Harness](01-the-model.md#harness) — tools, system prompt, context window, all of it — and that dressed-up thing is what talks to you, [Turn](#turn) by Turn. The thing you're actually talking to is the agent. 🤖

```mermaid
flowchart LR
    M["🧠 Model"] --> A["🤖 Agent"]
    T["Tools"] --> A
    S["System prompt"] --> A
    A <--> U["👤 You"]
```

Claude Code is an agent. Cursor is an agent. Claude.ai is an agent too. The same model can sit inside each, yet because the harness differs, so do their personalities — like one actor playing different roles. 🎭 This is exactly why it's better to avoid saying "the AI" or "the bot" when you talk — you can't even tell whether you mean just the model or the whole agent.

<details>
<summary>💬 In conversation</summary>

🙋 "Which agent are you using for the migration?"

🧑‍🏫 "Claude Code locally, and Cursor for the UI work — same model inside, different harness."

</details>

---

### System prompt

The instructions the [Harness](01-the-model.md#harness) tacks on at the start of every request — that's the system prompt, the agent's "job description." Who it is, how it should behave, which tools it can reach for — it's all written here. It usually stays the same throughout the session. 📋

Think of the sheet of rules they hand you on your first day at a new job 📄 — "who you are, what you do, what you don't." The agent glances at that sheet once before it opens its mouth, every time. So the same model, given the same message, can have two agents behave differently — one's system prompt might be tuned for tiny code edits, the other's for explaining things.

<details>
<summary>💬 In conversation</summary>

🙋 "Two harnesses, same model, same prompt — yet completely different behavior!"

🧑‍🏫 "Different system prompts, that's the real thing. One's tuned for short, terse code edits, the other for explaining — the difference starts before your message even arrives."

</details>

---

### Session

One continuous conversation with an agent. It starts empty-handed, then messages, tool results, files read — all of it piles up. And it ends when you [clear](05-handoffs.md#clearing), close it, or [compact](05-handoffs.md#compaction). 🗂️

If you think of the [Context window](#context-window) as an empty box 📦, then the session is the stuff that slowly fills that box up. If the job grows bigger than the box, you have to split it across a few boxes — that is, a few sessions. How long a session stays good depends on the job. A focused refactor stays sharp for a long time, while sprawling open-ended research goes murky fast. When a session swells up, no need to force your way through — do a [Handoff](05-handoffs.md#handoff), or compact it.

<details>
<summary>💬 In conversation</summary>

🙋 "How long can a session run before it falls apart?"

🧑‍🏫 "Depends on the job — a focused refactor stays sharp for a while, open-ended research doesn't. When a session swells up, don't force it — do a [Handoff](05-handoffs.md#handoff) or compact."

</details>

---

### Turn

One message from you, and everything the agent does in reply — right up until it comes back to you — all of that together is one turn. Inside it there can be one or many [requests](01-the-model.md#model-provider-request). 🔄

```mermaid
flowchart TB
    S["🗂️ Session (the whole chat)"] --> T["🔄 Turn (one question-answer round)"]
    T --> R["✉️ Request (one round trip)"]
    T -.many.-> R
```

You ask a question in class. The teacher works a few steps on the board, then looks at you and says, "Got it?" — all of that together is one turn. Your next question means the next turn. Keep the order in mind: **Session > Turn > Request**.

<details>
<summary>💬 In conversation</summary>

🙋 "A single turn took two minutes?!"

🧑‍🏫 "There were 14 tool calls inside that turn — each a separate request. The latency piled up to two minutes before it got back to you."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: If the model is stateless, how does it "remember" earlier parts of the chat?</summary>

The harness resends the whole **session** history into the **context window** every time. The model doesn't remember on its own — the harness keeps reminding it.

</details>

<details>
<summary>Question 2: Session, Turn, Request — what's the order?</summary>

**Session > Turn > Request.** Many turns in a session, many requests in a turn.

</details>

<details>
<summary>Question 3: Why isn't it right to call the context window "memory"?</summary>

Because the context window is the workspace for right now, gone the moment the session ends. The actual memory is a separate system.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ In a long session the agent suddenly went haywire. Which terms would you use to explain it, and what would you do?</summary>

- The session grew so big that the **context window** filled up, and the agent is in the dumb zone.
- The fix: **clear** for a new session, or **handoff/compaction** (coming up in Section 5!).

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick the boxes!*

- [ ] Stateless = remembers nothing from before (Goldi 🐠)
- [ ] Context = the useful info on hand right now
- [ ] Context window = the model's one and only limited window
- [ ] Stateful = artificial "remembering" via the harness
- [ ] Agent = model + harness, the thing you talk to
- [ ] System prompt = the agent's permanent job description
- [ ] Session > Turn > Request — got the order down

---

[⬅️ Main page](../README.md) · [Next section: Tools & Environment ➡️](03-tools-and-environment.md)
