# Section 3 — Tools & Environment 🧰

> A model only guesses words. So how does it read files, write code, run commands?
> The answer is one word: **tools**. And the world the agent sits in while doing all this is called the **environment**.

[⬅️ Main page](../README.md) · [⬅️ Previous section](02-sessions-context-turns.md)

---

### Environment

The world the agent works in — everything outside the [Harness](01-the-model.md#harness) that the agent *sees* through a [Tool result](#tool-result) and *changes* through a [Tool call](#tool-call). 🌍

```mermaid
flowchart LR
    A["🤖 Agent"] -- tool call (changes) --> E["🌍 Environment<br/>(files, database, browser...)"]
    E -- tool result (sees) --> A
```

If the harness is the car, the environment is the road 🛣️ — the place the car actually drives. Don't mix the two up: the harness is the wrapper, the environment is the workspace. The [Filesystem](#filesystem) is the most familiar environment, but a database, a remote API, a browser — they can all happily be environments too.

<details>
<summary>💬 In conversation</summary>

🙋 "The agent can't see the staging DB schema."

🧑‍🏫 "Then add it to the environment — give it a `psql` tool scoped read-only to staging. The harness isn't at fault; this happens simply because it has nothing to work with."

</details>

---

### Filesystem

A tree of files and folders 🌳 where the agent reads, writes, and runs commands. This is a coding agent's most familiar [Environment](#environment).

Just picture the Documents or Downloads folder on your computer — files inside, more folders inside the files. 📁 This is exactly where the agent finds code, [AGENTS.md](06-memory-and-steering.md#agentsmd), [Skills](06-memory-and-steering.md#skill) — everything.

<details>
<summary>💬 In conversation</summary>

🙋 "Why isn't my AGENTS.md being picked up?"

🧑‍🏫 "It might be running on a different filesystem. The [Sandbox](#sandbox) may have mounted the parent folder instead of the project root. Point the harness at the right place."

</details>

---

### Tool

The functions the [Harness](01-the-model.md#harness) lets the agent use — Read, Write, Bash, Search. These tools are how the agent sees and changes the [Environment](#environment). 🔧

```mermaid
flowchart LR
    A["🤖 Agent"] --> R["📖 Read"]
    A --> W["✍️ Write"]
    A --> B["💻 Bash"]
    A --> S["🔍 Search"]
```

Think of a video game inventory 🎮 — sword, shield, key. You can only use what you're holding. Without tools the agent is effectively blind, unable to lay a finger on the environment. And keep in mind: every tool call costs one extra [request](01-the-model.md#model-provider-request) — because until the result goes back to the model, it can't take the next step.

<details>
<summary>💬 In conversation</summary>

🙋 "Can the agent query staging directly?"

🧑‍🏫 "Add a read-only `psql` tool to the harness. Without that tool, the agent is blind to everything outside the [Filesystem](#filesystem)."

</details>

---

### Tool call

The model's output where it names a [Tool](#tool) and spells out its input. It's really just a piece of structured text — it does nothing on its own; the [Harness](01-the-model.md#harness) has to read it and run it. 📞

Think of writing an order slip at a restaurant 🧾. You write "one plate of biryani." Does the slip cook itself? Not a chance. Only when the waiter (the harness, in this story) carries it to the kitchen does the pot go on the stove.

<details>
<summary>💬 In conversation</summary>

🙋 "It said it ran the tests, but the file timestamps didn't change."

🧑‍🏫 "Check the transcript — did it actually make a tool call, or did it just *say* it ran them? The model writes the call fine, but nothing happens until the harness runs it."

</details>

---

### Tool result

What the [Harness](01-the-model.md#harness) sends back after running a [Tool call](#tool-call) — the contents of a file, a command's output, or an error. This is the agent's only window into the [Environment](#environment). 🪟

Place an order and the kitchen either sends out the food or sends back the news that "we've run out" 🍽️ — that's the tool result. Tool call and tool result are really two ends of the same transaction, and both happen inside a single [Turn](02-sessions-context-turns.md#turn).

<details>
<summary>💬 In conversation</summary>

🙋 "It's acting like the file is empty."

🧑‍🏫 "The tool result returned a permission denial instead of the file's contents. The model only saw that error string — it has no other window into the file."

</details>

---

### MCP

**Model Context Protocol.** A standard for plugging external tool-servers into the [Harness](01-the-model.md#harness) — this is how an agent gets new [Tools](#tool) beyond the ones that ship with the harness. 🔌

A phone's charging port is standardized, so any company's charger fits 🔌 — MCP is exactly that kind of standard "port." A fun fact: the agent never makes an "MCP call." It just makes a tool call, and that tool happens to come from an MCP server.

<details>
<summary>💬 In conversation</summary>

🙋 "I need the agent to read tickets from Linear."

🧑‍🏫 "Let the harness use the Linear MCP server — it brings the Linear API in as tools. Saves you the hassle of writing a tool wrapper yourself."

</details>

---

### Permission request

Before running a risky [Tool call](#tool-call), the [Harness](01-the-model.md#harness) asks the user for the go-ahead — that's a permission request. ✋ Approve and it runs; deny and the harness tells the model via a [Tool result](#tool-result).

When your little brother reaches for the scissors, your mom stops him and asks, "What are you up to?" ✋ — that's a permission request. It's one way to keep a human [in the loop](07-patterns-of-work.md#human-in-the-loop) for risky work.

<details>
<summary>💬 In conversation</summary>

🙋 "It's been stuck on a permission request for 10 minutes — I was in a meeting."

🧑‍🏫 "That's the price of human-in-the-loop. Pre-approve the safe tools, and requests will only pop up for genuinely risky work."

</details>

---

### Permission mode

The part of [Agent mode](#agent-mode) that decides which [Tool calls](#tool-call) need a [Permission request](#permission-request) and which sail through unblocked. ⚙️

It works just like app permissions on your phone — which app gets the camera, which doesn't, that's something you set yourself. 📷

<details>
<summary>💬 In conversation</summary>

🙋 "It stopped on every single grep — the whole [AFK](07-patterns-of-work.md#afk) run was wasted!"

🧑‍🏫 "Loosen the permission mode for read-only tools, keep prompting on writes and shell commands. In a research session most permission requests are really just noise."

</details>

---

### Agent mode

A preset that decides how the agent behaves — it bundles a [Permission mode](#permission-mode) together with some behavioral guidance. You can switch it mid-session too. 🎛️

```mermaid
flowchart TB
    D["🟢 Default<br/>(stops on risk)"]
    PL["📝 Plan mode<br/>(research only, edits blocked)"]
    AE["✅ Accept-edits<br/>(edits go through automatically)"]
    Y["🚀 Bypass / YOLO<br/>(everything automatic!)"]
```

Think of the mode dial on a camera 📸 — Auto, Portrait, Sports. Whichever mode you set it to, that's exactly how the camera behaves. In "YOLO mode" everything happens automatically — fun, but it only belongs inside a [Sandbox](#sandbox). 😅 The names vary by vendor — Claude Code calls them "permission modes," Codex calls them "approval modes" — but the job is the same.

<details>
<summary>💬 In conversation</summary>

🙋 "I just want a plan, but it keeps editing files."

🧑‍🏫 "Switch to Plan mode — it blocks writes and keeps the agent stuck in research."

🙋 "And for an AFK run later?"

🧑‍🏫 "Bypass mode, but only inside a sandbox."

</details>

---

### Sandbox

A separate, isolated [Environment](#environment) the agent runs inside — a container, a VM, or a permission-limited shell. Even if the agent breaks something, the damage stays trapped in that box. 📦🛡️

Think of a child's sandbox 🏖️ — dig all the holes you want, build castles, knock them down; nothing happens to the world outside. Even if the agent accidentally runs some catastrophic command, the blast never reaches past the sandbox.

<details>
<summary>💬 In conversation</summary>

🙋 "I want to run [bypass-permissions](#agent-mode) overnight, but I don't dare."

🧑‍🏫 "Drop it in a sandbox — a fresh container, no credentials mounted, network off. Worst case it nukes its own filesystem, and you just throw the container away."

</details>

<p align="center">
  <img src="../assets/svg/sandbox.svg" alt="Sandbox — a safe little sandpit" width="460">
</p>

**🎬 See it in the terminal:** a catastrophic command inside the sandbox, yet the host stays safe —
<p align="center">
  <img src="../assets/gifs/sandbox.gif" alt="rm -rf runs inside the sandbox while the outside machine stays untouched" width="540">
</p>

---

## 🎯 Section Review — got it all?

<details>
<summary>Question 1: What can an agent not do without tools, and why?</summary>

Nothing — tools are the only way to see (tool result) or change (tool call) the environment. Without tools the agent is blind.

</details>

<details>
<summary>Question 2: What's the relationship between a tool call and a tool result?</summary>

Two ends of the same transaction — the call goes out, the result comes back, both inside one **turn**.

</details>

<details>
<summary>Question 3: What does MCP actually do?</summary>

It's the standard "port" for plugging external tool-servers into the harness — it brings in new tools.

</details>

<details>
<summary>Question 4: Why is a sandbox essential for making AFK runs safe?</summary>

Even if the agent slips up, the damage stays trapped in the box — the real systems outside take no hit.

</details>

## 🧩 Mini-Challenge

<details>
<summary>🕵️ You want to leave the agent alone overnight. Which 3 settings/terms must you get right or risk disaster?</summary>

- **Permission mode** — too strict and it stops at every step; too loose and it's risky.
- **Sandbox** — without it, the agent's mistakes can hurt the real system.
- **Agent mode (bypass)** — safe only when kept inside the sandbox.

</details>

## ✅ Learning Checklist

> 💡 *Fork it and tick the boxes!*

- [ ] Environment = where the agent works (the road)
- [ ] Filesystem = the most common environment
- [ ] Tool = the agent's hands and eyes; Read/Write/Bash/Search
- [ ] Tool call (the order) ↔ Tool result (the food)
- [ ] MCP = the standard port for bringing in new tools
- [ ] Permission request/mode = decides when it stops
- [ ] Agent mode = Plan / Accept-edits / YOLO
- [ ] Sandbox = a safe little sandpit

---

[⬅️ Main page](../README.md) · [Next section: Failure Modes ➡️](04-failure-modes.md)
