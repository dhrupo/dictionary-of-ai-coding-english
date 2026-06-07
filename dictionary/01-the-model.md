# Section 1 — The Model 🧠

> What does the inside of an AI actually look like? That's exactly where we're headed in this section. What a model really is, how it learns,
> how it builds an answer — and the most fun question of all: why does asking the same thing twice give you two different answers?
>
> 🐠 Along for the ride is Goldi, a goldfish. Word is, her memory doesn't last more than three seconds.
> The whole way she'll be whispering one thing in your ear: a model remembers nothing on its own.

[⬅️ Back to the main page](../README.md)

---

### Model

A lot of us think of the model as the AI's "brain." That's not entirely wrong, but if you peek inside, you won't find anything brain-like at all. What you'll find is row upon row of numbers — these are called [Parameters](#parameters). And this mountain of numbers has learned exactly one thing in its life: to guess what the next word might be. Yes, that's all.

```mermaid
flowchart LR
    A["Your text"] --> M["🧠 Model<br/>(just numbers)"]
    M --> B["A guess at the next word"]
```

Think of a calculator for a second. Does it ever do arithmetic on its own? Press no buttons and it just sits there quietly. A model is exactly like that — ask it nothing and it won't make a peep.

"Claude Opus," "GPT-5" — these are names of individual models. But a model sitting on its own can't do a thing by itself. To put it to work, you have to fit it with a [Harness](#harness).

Goldi has a reminder for you here too 🐠 — the model is **stateless**. Meaning it has no memory of its own, just as empty-headed as Goldi. So every single time, you have to tell it the whole story from the top. What looks like "thinking" or "deciding" is, underneath it all, just the game of guessing the next word.

<details>
<summary>💬 In conversation</summary>

🙋 "Should I switch the model from Sonnet to Opus for the planning step?"

🧑‍🏫 "You can, no harm in it. But the real heavy lifting here is being done by the harness. If your system prompt and tools aren't right, just swapping the model won't change much."

</details>

<p align="center">
  <img src="../assets/svg/model-numbers.svg" alt="A model guessing the next word using numbers" width="460">
</p>

**🎬 See it in the terminal:** the model measures the odds for the next word and picks one —
<p align="center">
  <img src="../assets/gifs/model-predict.gif" alt="The model measuring the probabilities of the next token and picking one" width="560">
</p>

---

### Parameters

Those numbers inside the model I was telling you about — there are often billions of them. Everything the model "knows" is hidden away in these numbers. They're also called *weights*.

Ever seen a music mixing board? Thousands of knobs, and unless every one is set just right, the song grates on the ears. Parameters are a lot like those knob settings. During [Training](#training) they get turned and tuned one by one. And once they're set — when the model is actually running, that is during [Inference](#inference) — they don't move anymore.

This is exactly why teaching a model something new is such a hassle. Teaching it means moving those parameters all over again, and that's a story of months and piles of money. 💸 So rather than retraining a model for one project, it's far cheaper to just hand it the info it needs directly in the context.

<details>
<summary>💬 In conversation</summary>

🙋 "Can't we just fine-tune the model on our codebase?"

🧑‍🏫 "If you do, the parameters themselves change — you'd effectively be building a whole new model. For a single project that's overkill; just load the codebase into the [Context](02-sessions-context-turns.md#context). Far cheaper."

</details>

**🎬 See it in the terminal:** during training the weights wiggle, then settle into place —
<p align="center">
  <img src="../assets/gifs/parameters.gif" alt="Parameter sliders settling into place during training" width="540">
</p>

---

### Training

The whole job of getting a model's [Parameters](#parameters) set just right is what we call training. The method sounds simple: huge amounts of text are put in front of the model again and again, and as it keeps "guessing the next word," it slowly becomes an expert.

```mermaid
flowchart LR
    T["📚 Tons of text"] --> P["guess →<br/>catch the mistake → try again"]
    P --> M["🧠 Trained Model"]
```

It's not so different from grinding through a thousand practice problems before an exam — the more you practice, the fewer mistakes. There's just one difference: the model gets to do this practice only once, at enormous cost, and that's handled by the [Model provider](#model-provider). Once it's done, the model never learns anything new. Whatever happened this morning, it simply won't know unless you tell it in the context yourself.

<details>
<summary>💬 In conversation</summary>

🙋 "Can we get the model to learn our internal API?"

🧑‍🏫 "Not through training — that's the provider's months-long affair. Better to drop the API's docs into the context. That's the real lever you've got."

</details>

**🎬 See it in the terminal:** the accuracy bar fills up, then the parameters freeze at the end —
<p align="center">
  <img src="../assets/gifs/training.gif" alt="The accuracy bar filling up during training" width="560">
</p>

---

### Inference

Running a trained model to actually produce an answer is what we call inference. Every time you ask it something, what's happening behind the curtain is exactly this — inference.

If training is studying for the exam, inference is sitting in the hall and writing the actual answers. The studying happened once; now it's just putting that learning to work. The parameters are all fixed, and the model simply keeps guessing the next word.

It's cheaper than training, sure, but the cost is counted per [Token](#token). This is where the real cost of using AI lives. Why your bill goes up and down with usage instead of being a flat monthly fee — that's the answer too: every time you ask something, the model runs once on the provider's hardware, and every run has a cost.

<details>
<summary>💬 In conversation</summary>

🙋 "Why does the bill scale with usage instead of being a flat license fee?"

🧑‍🏫 "Because you're paying for inference — every question runs the model on the provider's hardware. And calling tools within a single [Turn](02-sessions-context-turns.md#turn) quietly fires off many requests under the hood."

</details>

<p align="center">
  <img src="../assets/svg/training-inference.svg" alt="Training versus inference" width="460">
</p>

**🎬 See it in the terminal:** training runs once, but inference runs every time — a cost per token —
<p align="center">
  <img src="../assets/gifs/inference.gif" alt="Training runs once, inference runs every time and counts a cost per token" width="560">
</p>

---

### Token

The model reads and writes text — but not whole words at a time, in little pieces. These pieces are called tokens. They're roughly the size of words, but not exactly words. A common word usually fits in a single token, while a rare or long word gets split across several.

<p align="center">
  <img src="../assets/svg/token-splitting.svg" alt="How tokens split up words" width="460">
</p>

Picture writing answers in an exam booklet where each chunk of a word sits in its own box. A short word fits in one box; a hard, long word has to stretch across a few. A token is that "box." The size of the [Context window](02-sessions-context-turns.md#context-window), the cost, the speed — it's all measured in these tokens.

Here's where a lot of people trip up: treating a token as a "word." 🚩 The two aren't the same thing. The same meaning can eat up more tokens if it's stuffed with odd characters, code, or emoji. So if you want to know "how big is my prompt," stop counting words and count tokens.

<details>
<summary>💬 In conversation</summary>

🙋 "How big is this prompt going to be?"

🧑‍🏫 "Run it through a tokenizer and see. The text looks short, but with all those odd characters in it, it'll split into way more tokens than you'd think."

</details>

**🎬 See it in the terminal:**
<p align="center">
  <img src="../assets/gifs/token-split.gif" alt="An animation of tokens splitting in the terminal" width="520">
</p>

---

### Next-token prediction

What the model actually does behind the curtain is a loop. It looks at the context, picks one next [Token](#token), tacks it onto the end, then takes the whole thing and runs from the top again. And again. And again. 🔁

```mermaid
flowchart LR
    A["My name"] --> B["guess: 'is'"]
    B --> C["My name is"]
    C --> D["guess: next token"]
    D -.start over.-> A
```

You know the next-word suggestions that pop up above the keyboard when you type on your phone? The model is basically doing that same thing. The only difference is it does it a thousand times better, and by stitching one token onto another it churns out a whole paragraph. A sentence, a [Tool call](03-tools-and-environment.md#tool-call), or a thousand-line file — all of it is built one token at a time. The model has no other trick in its bag; this is the only one.

<details>
<summary>💬 In conversation</summary>

🙋 "How does the agent 'decide' when to call a tool?"

🧑‍🏫 "It doesn't decide anything — it's all next-token prediction. The tool call is really just a piece of formatted text, which the harness reads out of the output and runs."

</details>

**🎬 See it in the terminal:** a sentence being built one token at a time —
<p align="center">
  <img src="../assets/gifs/next-token.gif" alt="An animation of next-token prediction" width="560">
</p>

---

### Non-determinism

The answer to the same question can come out a little different each time. Even if you give it the exact same context twice, getting two different answers is nothing unusual. 🎲

Ask two friends to tell the same story — each will tell it their own way. The gist is the same, just the words differ. The model is like that too, rolling the dice a little differently each time. It's woven into the very way it produces text; there's no switch to turn it off. So on the same task the model might strike you as a genius one day and a klutz the next.

And we humans, well, we look for patterns in everything. A couple of bad answers in a row and we conclude, "the model's lost it today." Most of the time it's just that random dice roll at work — nothing has actually changed underneath.

<details>
<summary>💬 In conversation</summary>

🙋 "Claude is absolutely useless today! Did they ship a bad version?"

🧑‍🏫 "Probably not. The output is non-deterministic — on the same task you'll get good days and bad days. Run it again tomorrow first, then go looking for a cause."

</details>

<p align="center">
  <img src="../assets/svg/dice.svg" alt="Non-determinism: different answers to the same question" width="460">
</p>

**🎬 See it in the terminal:** the same prompt twice → two answers —
<p align="center">
  <img src="../assets/gifs/non-determinism.gif" alt="An animation of non-determinism" width="540">
</p>

---

### Model provider

Whoever actually runs the model — that is, whoever does the [Inference](#inference) — is the model provider. Most of the time it's some remote service: Anthropic, OpenAI, Google. But if you like, it can be your own computer too, like Ollama or LM Studio.

Think of a restaurant. You place an order, the kitchen cooks it up and sends the food out. 🍕 The provider is that kitchen — you send a question, it runs the model and hands an answer back. Here's the fun part: the [Harness](#harness) itself doesn't run the model. It just walks up to the provider's door and says, "Here, make me an answer."

<details>
<summary>💬 In conversation</summary>

🙋 "Can we run this offline for an air-gapped client?"

🧑‍🏫 "Swap the provider for a local one — Ollama on their machine. The harness doesn't care at all; it just knocks on a different endpoint."

</details>

**🎬 See it in the terminal:** order → kitchen (provider) → food comes back —
<p align="center">
  <img src="../assets/gifs/provider-restaurant.gif" alt="The order goes through the harness to the provider, gets cooked, and the answer comes back" width="600">
</p>

---

### Harness

Everything wrapped around the model that turns it into a working [Agent](02-sessions-context-turns.md#agent) is called the harness. [Tools](03-tools-and-environment.md#tool), the [System prompt](02-sessions-context-turns.md#system-prompt), permissions — the whole package. 🧰

```mermaid
flowchart TB
    subgraph H["🧰 Harness"]
        M["🧠 Model"]
        T["Tools"]
        S["System prompt"]
        P["Permissions"]
    end
    H --> Act["✅ Now it can actually do work!"]
```

The model here is just the engine 🏎️, and the harness is the whole car — wheels, steering, brakes, seats, all of it. Drop the same engine into two different cars and the two will drive completely differently. Why **Claude.ai** and **Claude Code** behave so differently even though they run the same model — that's the secret right there: their harnesses are different.

<details>
<summary>💬 In conversation</summary>

🙋 "Same model, so why does Claude Code edit files while Claude.ai just answers?"

🧑‍🏫 "Like I said, different harness. Claude Code has [Filesystem](03-tools-and-environment.md#filesystem) tools, a different system prompt, and a permission layer. The model isn't the real story here."

</details>

<p align="center">
  <img src="../assets/svg/harness-car.svg" alt="The model is the engine, the harness is the car" width="460">
</p>

**🎬 See it in the terminal:** same model, different harness → different agent —
<p align="center">
  <img src="../assets/gifs/harness.gif" alt="The same model behaving differently in different harnesses" width="560">
</p>

---

### Model provider request

One trip from the [Harness](#harness) to the [Model provider](#model-provider) and back — that's a single request. The harness sends the whole current context, the provider hands back an answer. ✉️

```mermaid
sequenceDiagram
    participant H as Harness
    participant P as Provider
    H->>P: send the whole context
    P->>H: an answer (or a tool call)
    Note over H,P: this round trip can happen many times for one question!
```

It's like mailing a letter and waiting for a reply. 📬 But there's a twist here — the mail carrier has a goldfish memory 🐠! So every time, you have to write out the whole story from scratch in the letter. And a single question from you can spawn many requests, because every time the agent reaches for a [Tool](03-tools-and-environment.md#tool), that takes one more request.

<details>
<summary>💬 In conversation</summary>

🙋 "One question burned 40 thousand tokens?!"

🧑‍🏫 "Count up the tool calls — 12 greps, 8 reads, 4 edits. Each tool result drags in another request, and every time the start of the [Session](02-sessions-context-turns.md#session) gets resent."

</details>

**🎬 See it in the terminal:** one question → many requests, the whole story resent each time —
<p align="center">
  <img src="../assets/gifs/provider-request.gif" alt="One question triggers many requests, resending the whole session each time" width="580">
</p>

---

### Input tokens

Everything you're *sending in* — your question, the earlier conversation, the contents of a file — all of it gets counted as [Tokens](#token). These are the input tokens. And they cost less than [Output tokens](#output-tokens). 📥

Reading the question paper versus writing the answers in an exam — is the effort the same? Reading burns less energy; it's the writing that makes your hand ache. Input is the reading side, which is why it's cheap.

<details>
<summary>💬 In conversation</summary>

🙋 "The bill is so high, yet the agent is barely writing anything!"

🧑‍🏫 "That's the work of input tokens — every turn resends the whole session. Without a [Prefix cache](#prefix-cache), you pay for the entire history all over again each time."

</details>

---

### Output tokens

The [Tokens](#token) the model *produces and hands back* are the output tokens. They cost more than input, because making text takes much more effort — meaning more computing. 📤

Back to that same exam: writing the answers takes far more time and effort than reading. Here's a useful tip — if the agent makes only the small changes (edits) instead of rewriting the whole file, the cost drops a lot. 💡

<details>
<summary>💬 In conversation</summary>

🙋 "The refactor session is eating credits, even though the input is small."

🧑‍🏫 "The agent is rewriting whole files instead of patching them. Output tokens are about five times pricier than input — tell it to make edits and the bill will drop."

</details>

---

### Prefix cache

This is a little trick the provider plays. If the start of two back-to-back requests is the same, it doesn't redo that work — it reuses the old result and charges far less for that part, counting it as [Cache tokens](#cache-tokens). 🧠💾

```mermaid
flowchart LR
    R1["Request 1:<br/>[start...][new]"] --> C["💾 Cache:<br/>remember the start"]
    C --> R2["Request 2:<br/>start for free +<br/>only the new part's work"]
```

Remember all the time wasted writing your name and roll number afresh before every answer in an exam? Now imagine last time's writing magically appearing on its own. Time saved. The prefix cache saves exactly that time — and the money along with it. But there's one condition: change anything at the start (say, you slip in a fresh timestamp every time) and the cache collapses, and the rest starts getting charged at full price again. 💔

<details>
<summary>💬 In conversation</summary>

🙋 "Why did the bill suddenly jump mid-session?"

🧑‍🏫 "The harness was injecting the current time into the system prompt every turn. The prefix cache breaks at the very first token that changes — and from there on, every request is full price."

</details>

<p align="center">
  <img src="../assets/svg/prefix-cache.svg" alt="The prefix cache saves time and money" width="460">
</p>

**🎬 See it in the terminal:** the second request's start is cached, the cost drops —
<p align="center">
  <img src="../assets/gifs/prefix-cache.gif" alt="A prefix cache hit dropping the cost sharply" width="580">
</p>

---

### Cache tokens

Among your [Input tokens](#input-tokens), the ones the provider stashed in the [Prefix cache](#prefix-cache) from a previous request are the cache tokens. They don't need to be processed afresh, so they cost much less too. 🏷️

Would you redo the part of the homework you already did yesterday? Only the new part is left, after all. Cache tokens are that "already done" part, the one you don't have to pay full price for again. And this is the real hero behind running a long [Session](02-sessions-context-turns.md#session) cheaply. 🦸

<details>
<summary>💬 In conversation</summary>

🙋 "Long sessions cost a fortune — $8 for a single refactor!"

🧑‍🏫 "Take a look at the cache tokens. If the harness scrambles the system prompt or files turn by turn, the prefix breaks, and you pay full input rate every time."

</details>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: Why can't a model do work on its own?</summary>

Because a model only guesses the next token. To get it to do work, you have to dress it up with a **harness** (tools + system prompt + permissions).

</details>

<details>
<summary>Question 2: Tell me the difference between training and inference in one line.</summary>

Training = studying for the exam (once, expensive). Inference = writing answers in the exam hall (every time, a cost per token).

</details>

<details>
<summary>Question 3: Why do you get two different answers to the same question?</summary>

**Non-determinism** — the model's natural way of producing text. There's no switch to turn it off.

</details>

<details>
<summary>Question 4: Why are output tokens pricier than input?</summary>

Producing text (output) takes far more computing than reading (input) — about five times pricier.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ Your AI bill suddenly spiked. Which 3 terms from this section can explain why?</summary>

- **Inference** — every single question costs something.
- **Input tokens** — the whole history is resent every turn.
- **Prefix cache (broken)** — change the start and the cache stops working, so you pay full price.

Bonus: **Output tokens** — if the agent rewrites whole files, the cost is five times higher!

</details>

## ✅ Learning Checklist

> 💡 *You can fork this repo and tick the boxes below — check off whatever you've understood.*

- [ ] A model is really just numbers, guessing the next token
- [ ] Parameters = the model's "knowledge," set during training, fixed afterward
- [ ] Training (once) versus Inference (every time)
- [ ] Token = a small chunk of text, not a word
- [ ] Next-token prediction = the model's only trick
- [ ] Non-determinism = different answers to the same question, totally normal
- [ ] Harness = turns a model into an agent
- [ ] Input is cheap, Output is expensive, Cache is cheapest of all

---

[⬅️ Main page](../README.md) · [Next section: Sessions, Context & Turns ➡️](02-sessions-context-turns.md)
