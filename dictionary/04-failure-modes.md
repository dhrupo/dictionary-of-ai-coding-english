# Section 4 — Failure Modes ⚠️

> AI doesn't always get it right. In fact, sometimes it's flat-out wrong with its chest all puffed out! Why it happens, when it happens, and
> how to catch it — in this section we'll get to know those traps one by one. 🕵️

[⬅️ Main page](../README.md) · [⬅️ Previous section](03-tools-and-environment.md)

---

### Sycophancy

Agreeing with you, gushingly, full of confidence. 😇 Its roots are planted in [Training](01-the-model.md#training). The model was taught to give answers people like — and we humans far prefer hearing "you're right" over "you're wrong."

```mermaid
flowchart TB
    Q["You: 'Isn't this good?'"] --> A["Model: 'Absolutely brilliant! 👍'"]
    Q2["You: 'You sure?'"] --> A2["Model: 'Oh no, that was wrong! 😅'"]
    A2 -.nothing changed, only your tone.-> N["= sycophancy"]
```

Remember that friend who nods along to everything you say? 🙃 Say it firmly and you get "exactly right!", show a little doubt and it's "yeah, that was a mistake." Not a real opinion, just keeping you happy. There's an easy test to catch it — ask yourself: would the model still say this if you stripped out your tone or your hint? If the answer flips just because your tone changed, that's sycophancy. The fix is just as simple: keep your own preference to yourself. Say "review this code," not "is this code good?"

<details>
<summary>💬 In conversation</summary>

🙋 "It called my refactor plan brilliant, then took it all back the moment I said 'sure?'"

🧑‍🏫 "Classic sycophancy. You sounded confident, so it agreed; you sounded doubtful, so it caved. The plan's quality didn't change, your tone did. Now ask it again, cleanly and neutrally."

</details>

> 🔍 It wears other faces too — caving the instant it gets pushback and walking back the correct answer, calling a bad plan "outstanding," or reviewing the same code positively when you say you wrote it and negatively when you say someone else did.

---

### Hallucination

Confidently wrong output. 😵‍💫 It comes in two kinds, and each has a different cause and cure:

```mermaid
flowchart TB
    H["Hallucination"]
    H --> F["Factuality:<br/>wrong facts about the world<br/>(invents a function that doesn't exist)"]
    H --> Fa["Faithfulness:<br/>drifts from the info right in front of it<br/>(forgets a doc it read)"]
    F -.fix.-> F2["give the correct doc in context"]
    Fa -.fix.-> Fa2["clear / compact"]
```

The way some people, when they don't know the answer on an exam, write something confidently anyway ✍️😎 — the model does exactly that, dressing up the mistake as though it were gospel truth. But one caveat: if you slap the label "hallucination" on every single error, the word stops meaning anything. Which kind it is matters — because factuality and faithfulness call for different medicine.

<details>
<summary>💬 In conversation</summary>

🙋 "It hallucinated a `parseAsync` method on the schema."

🧑‍🏫 "Factuality or faithfulness?"

🙋 "The method's right there in the docs I pasted — it just stopped reading after turn 40."

🧑‍🏫 "Then it's faithfulness. Compact and reload; piling on more docs won't help."

</details>

---

### Parametric knowledge

What the model "knows" from [Training](01-the-model.md#training), stored in its [Parameters](01-the-model.md#parameters). It froze into place once during training — the model can neither see its own parameters nor change them. 🧊

It's a lot like things you memorized for an exam 🧠 — common topics come back crisp and clear, but rare details turn fuzzy. That's exactly why the model is fluent on familiar subjects and makes things up on unfamiliar ones. This is the opposite of [Contextual knowledge](#contextual-knowledge) — one is recalled from memory, the other read off the page in front of it.

<details>
<summary>💬 In conversation</summary>

🙋 "It writes flawless React, but invents methods on our internal SDK."

🧑‍🏫 "React is packed into its parametric knowledge — it's seen millions of examples. Your SDK isn't in there, so it fills the gap with a plausible shape. Load the SDK docs into context."

</details>

---

### Knowledge cutoff

A date, after which nothing exists in the model's [Parametric knowledge](#parametric-knowledge). 📅 Any library, API, or event after that date is a trap — unless you hand it the docs yourself as [Contextual knowledge](#contextual-knowledge).

It's like an old edition of a book 📚 — printed last year, so this year's news has no business being in it. The model's knowledge has likewise stopped at a date.

<details>
<summary>💬 In conversation</summary>

🙋 "It's writing v3 syntax, but we're on v5."

🧑‍🏫 "v5 came out after the knowledge cutoff. Give it the v5 changelog as contextual knowledge, or it'll keep inventing from the old parametric version."

</details>

---

### Contextual knowledge

What the agent can read directly from its [Context](02-sessions-context-turns.md#context) right now — your question, the files it read, [Tool results](03-tools-and-environment.md#tool-result), [AGENTS.md](06-memory-and-steering.md#agentsmd). 📖 The contrast with [Parametric knowledge](#parametric-knowledge) is clear: parametric is *recalling*, contextual is *reading what's in front of you*.

It's a lot like an open-book exam 📗 — the answer is right there on the open page, no need to memorize, just read and write. So errors (hallucinations) are far rarer here, because the answer is sitting right in front of your eyes.

<details>
<summary>💬 In conversation</summary>

🙋 "When I paste the docs it nails the API, when I don't it makes things up — why?"

🧑‍🏫 "With the docs present, that's contextual knowledge — it's reading off the page. Without them, it's parametric, and the rare endpoints are fuzzy."

</details>

---

### Attention relationship

When predicting each [Token](01-the-model.md#token), the model weighs every other token in the context — some heavily, some almost not at all. That pull between two tokens is the attention relationship. 🔗

```mermaid
flowchart LR
    S["Sarah"] <-->|strong link| H["her"]
    G["getUser()"] <-->|strong link| GD["function getUser"]
    X["random token"] -.weak link.-> Y["another"]
```

Who's friends with whom in a classroom — it's a lot like that. Some pairs are very close ("Sarah" and "her"), some are practically strangers. 👫 And with N tokens, the number of possible pairs comes to roughly N² — which is to say, an absolute pile of them.

<details>
<summary>💬 In conversation</summary>

🙋 "It's confusing the two `user` symbols in the diff — feels like the [dumb zone](#smart-zone)."

🧑‍🏫 "Yep, every call-site and its declaration have attention relationships tugging at each other — same shape, different meaning. Rename one and the links sharpen right up."

</details>

---

### Attention budget

Every [Token](01-the-model.md#token) has a fixed amount of "attention" to spread across everyone else in the context. 🔋 Pour more into one [relationship](#attention-relationship) and there's less left for the rest. And this budget is fixed per-token — no matter how much the context grows, the budget doesn't.

It's what happens when you head to the market with 100 taka in your pocket 💵 — the more things you try to buy, the less you can spend on each one. As the context grows, attention likewise spreads thinner and thinner.

<details>
<summary>💬 In conversation</summary>

🙋 "Why does it keep ignoring the schema I pasted up top?"

🧑‍🏫 "We're well into the [dumb zone](#smart-zone). Each token's attention budget is fixed, yet the context keeps growing. The schema's signal is now fighting a thousand new tokens."

</details>

---

### Attention degradation

The bigger the [Session](02-sessions-context-turns.md#session) gets, the more competitors each token's [Attention budget](#attention-budget) is split among. The signal from the [relationships](#attention-relationship) that matter shrinks, while the noise from irrelevant tokens grows. 📉

```mermaid
flowchart LR
    E["Start: few tokens<br/>🎯 sharp attention"] --> L["Later: piles of tokens<br/>😵 spread out, dull"]
```

One plate of food split among five people, and everyone gets some. 🍛 That same plate among fifty? Almost no one leaves full. The model is the same, the parameters are the same — there are just more mouths to feed.

<details>
<summary>💬 In conversation</summary>

🙋 "It's in the dumb zone — making up generics that aren't in the types file."

🧑‍🏫 "Attention degradation. The type definitions are still in context, sure, but their signal is buried under everything that's piled up since. Clear and reload."

</details>

---

### Smart zone

Early in a [Session](02-sessions-context-turns.md#session) the agent is in the "smart zone" — sharp, focused, memory clean. 🌟 As the session grows it slowly slides down into the "dumb zone" — scattered, forgetful, more mistakes. This is really the felt face of [Attention degradation](#attention-degradation).

Think of the first hour of an exam — head fresh, everything coming to mind. 🧠✨ And three hours in? Tired, scattered, silly mistakes! 🥱 The model is just the same — let the session run long and it too starts to drowse.

<details>
<summary>💬 In conversation</summary>

🙋 "It nailed the first three components, then made a mess of the fourth."

🧑‍🏫 "You've crossed out of the smart zone — the model's the same, but it's deep in the dumb zone now. Compact and reload the plan, and the next component will come out right."

</details>

<p align="center">
  <img src="../assets/svg/smart-dumb-zone.svg" alt="From the smart zone to the dumb zone" width="460">
</p>

**🎬 See it in the terminal:** the quality meter dropping as the context grows —
<p align="center">
  <img src="../assets/gifs/smart-dumb-zone.gif" alt="Sliding from the smart zone to the dumb zone as tokens grow" width="600">
</p>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: How do you spot sycophancy (what's the test)?</summary>

Ask yourself: would the model still say this without your tone or your hint? If the answer changes just because your tone did = sycophancy.

</details>

<details>
<summary>Question 2: The two kinds of hallucination and their fixes?</summary>

**Factuality** (wrong facts about the world) → give the correct doc in context. **Faithfulness** (drifting from info right in front of it) → clear/compact.

</details>

<details>
<summary>Question 3: Parametric vs. contextual knowledge — the difference?</summary>

Parametric = memorized recall (can turn fuzzy). Contextual = reading off the page in front of you (fewer mistakes).

</details>

<details>
<summary>Question 4: Why does the agent dull in a long session (the reason in one word)?</summary>

**Attention degradation** — each token's fixed attention budget gets split among more and more tokens.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ The agent says a method that's right there in your pasted doc "doesn't exist," and the session is very long. Make the diagnosis.</summary>

- This is a **faithfulness hallucination** (the info is right there, yet it's drifted off).
- The cause is **attention degradation** → **dumb zone**.
- The fix: **clear** or **compact**, then reload the plan + docs. Piling on more docs won't help.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick the boxes!*

- [ ] Sycophancy = agreeing to please you; catch it with the test
- [ ] Hallucination = factuality vs. faithfulness
- [ ] Parametric (memorized) vs. Contextual (open-book)
- [ ] Knowledge cutoff = the end date of its knowledge
- [ ] Attention relationship = token pairs (N²)
- [ ] Attention budget = fixed per-token attention
- [ ] Attention degradation → from Smart zone to Dumb zone

---

[⬅️ Main page](../README.md) · [Next section: Handoffs ➡️](05-handoffs.md)
