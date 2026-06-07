# 🗺️ Concept Map & Cheat Sheet

> The whole picture in one place. Up top is the **concept map** — a sketch of which term
> connects to which, and how. Below is the **cheat sheet** — one-line meanings for all 62+17 terms, perfect for a quick review. 🚀

[⬅️ Back to the main page](../README.md)

---

## 🧭 Concept Map — How Everything Connects

```mermaid
flowchart TD
    Train["📚 Training"] -->|sets| Param["🔢 Parameters"]
    Param -->|build| Model["🧠 Model"]
    Model -->|runs as| Infer["⚙️ Inference"]
    Model -->|does| NTP["🔁 Next-token prediction"]
    NTP -->|one at a time| Token["🔤 Token"]

    Model -->|dressed by harness| Agent["🤖 Agent"]
    Harness["🧰 Harness"] -->|makes| Agent
    Agent -->|takes| Turn["🔄 Turn"]
    Turn -->|lives in| Session["🗂️ Session"]
    Session -->|fills| CW["🪟 Context Window"]

    Agent -->|uses| Tool["🔧 Tool"]
    Tool -->|acts on| Env["🌍 Environment"]

    Session -->|when too big| Dumb["🥴 Dumb Zone"]
    Dumb -->|causes| Hallu["😵‍💫 Hallucination"]
    Dumb -->|fixed by| Handoff["🤝 Handoff / Compaction / Clear"]

    Agent -->|remembers via| Mem["🧠💾 Memory System"]
    Mem -->|steers| AgentsMd["📌 AGENTS.md / Skill"]

    AgentsMd -->|as files| SlashCmd["⚡ Slash/Custom command"]
    SlashCmd --> SkillsNode["🎒 Popular skills"]
    SkillsNode --> Handoff

    classDef sec1 fill:#1f6feb,color:#fff,stroke:#388bfd;
    classDef sec2 fill:#238636,color:#fff,stroke:#3fb950;
    classDef sec3 fill:#9e6a03,color:#fff,stroke:#d29922;
    classDef sec4 fill:#da3633,color:#fff,stroke:#f85149;
    classDef sec5 fill:#8957e5,color:#fff,stroke:#a371f7;
    classDef sec6 fill:#bf4b8a,color:#fff,stroke:#e85aad;
    class Train,Param,Model,Infer,NTP,Token,Harness sec1;
    class Agent,Turn,Session,CW sec2;
    class Tool,Env sec3;
    class Dumb,Hallu sec4;
    class Handoff,Mem,AgentsMd sec5;
    class SlashCmd,SkillsNode sec6;
```

> 💡 **The whole story in one sentence:** *Training* sets the numbers (*Parameters*) that build a *Model*; a *Harness* turns it into an
> *Agent*; the Agent talks *Turn* by *Turn*, which pile up in a *Session* and fill the *Context Window*; once it gets
> too big the *Dumb Zone* sets in, and that's when you *Handoff*. 🎯

---

## 📋 Cheat Sheet — One-Line Meanings for 62+17 Terms

### 🧠 Section 1 — The Model
| Term | In one line |
|---|---|
| [Model](01-the-model.md#model) | A pile of numbers that guesses the next word |
| [Parameters](01-the-model.md#parameters) | The numbers inside the model = its "knowledge" |
| [Training](01-the-model.md#training) | The one-time, expensive process of setting the parameters |
| [Inference](01-the-model.md#inference) | Running the model to produce an answer (costs every time) |
| [Token](01-the-model.md#token) | A small chunk of text; cost is measured in these |
| [Next-token prediction](01-the-model.md#next-token-prediction) | Building output one token at a time |
| [Non-determinism](01-the-model.md#non-determinism) | Different answers to the same question (totally normal) |
| [Model provider](01-the-model.md#model-provider) | Whoever runs the model (Anthropic, Ollama...) |
| [Harness](01-the-model.md#harness) | Turns a model into an agent (tools + prompt + permissions) |
| [Model provider request](01-the-model.md#model-provider-request) | One round trip to the provider |
| [Input tokens](01-the-model.md#input-tokens) | What you send in (cheap) |
| [Output tokens](01-the-model.md#output-tokens) | What the model writes back (expensive) |
| [Prefix cache](01-the-model.md#prefix-cache) | The trick of not redoing the same beginning |
| [Cache tokens](01-the-model.md#cache-tokens) | Pre-saved, cheap tokens |

### 💬 Section 2 — Sessions, Context & Turns
| Term | In one line |
|---|---|
| [Stateless](02-sessions-context-turns.md#stateless) | Remembers nothing from before (like Goldi 🐠) |
| [Context](02-sessions-context-turns.md#context) | The useful info on hand right now |
| [Context window](02-sessions-context-turns.md#context-window) | The model's one and only limited window onto the world |
| [Stateful](02-sessions-context-turns.md#stateful) | Carries earlier info forward (via the harness) |
| [Agent](02-sessions-context-turns.md#agent) | Model + harness, the thing you actually talk to |
| [System prompt](02-sessions-context-turns.md#system-prompt) | The agent's permanent job description |
| [Session](02-sessions-context-turns.md#session) | One continuous conversation |
| [Turn](02-sessions-context-turns.md#turn) | One question-answer round (Session > Turn > Request) |

### 🧰 Section 3 — Tools & Environment
| Term | In one line |
|---|---|
| [Environment](03-tools-and-environment.md#environment) | Where the agent works (the road) |
| [Filesystem](03-tools-and-environment.md#filesystem) | The most common environment |
| [Tool](03-tools-and-environment.md#tool) | The agent's hands and eyes (Read/Write/Bash) |
| [Tool call](03-tools-and-environment.md#tool-call) | The order the model writes (it doesn't act itself) |
| [Tool result](03-tools-and-environment.md#tool-result) | The result that comes back from that order |
| [MCP](03-tools-and-environment.md#mcp) | A standard port for plugging in new tools |
| [Permission request](03-tools-and-environment.md#permission-request) | Asking before a risky action |
| [Permission mode](03-tools-and-environment.md#permission-mode) | The setting for when it should stop and ask |
| [Agent mode](03-tools-and-environment.md#agent-mode) | Plan / Accept-edits / YOLO presets |
| [Sandbox](03-tools-and-environment.md#sandbox) | A safe little box to play in |

### ⚠️ Section 4 — Ways Things Go Wrong
| Term | In one line |
|---|---|
| [Sycophancy](04-failure-modes.md#sycophancy) | Agreeing just to keep you happy |
| [Hallucination](04-failure-modes.md#hallucination) | Confidently wrong (two kinds) |
| [Parametric knowledge](04-failure-modes.md#parametric-knowledge) | Memorized knowledge (can be fuzzy) |
| [Knowledge cutoff](04-failure-modes.md#knowledge-cutoff) | The last date its knowledge goes up to |
| [Contextual knowledge](04-failure-modes.md#contextual-knowledge) | Reading from the page in front of it (fewer mistakes) |
| [Attention relationship](04-failure-modes.md#attention-relationship) | A pair of two tokens |
| [Attention budget](04-failure-modes.md#attention-budget) | Fixed attention per token |
| [Attention degradation](04-failure-modes.md#attention-degradation) | Attention thins out as context grows |
| [Smart zone](04-failure-modes.md#smart-zone) | Sharp at first, then the dumb zone |

### 🤝 Section 5 — Handoffs
| Term | In one line |
|---|---|
| [Clearing](05-handoffs.md#clearing) | Wipe everything and start fresh |
| [Handoff](05-handoffs.md#handoff) | Pass the work to the next session (no way back) |
| [Handoff artifact](05-handoffs.md#handoff-artifact) | The document you pass along |
| [Spec](05-handoffs.md#spec) | The blueprint for a big job |
| [Ticket](05-handoffs.md#ticket) | One session's worth of work |
| [Compaction](05-handoffs.md#compaction) | A lossy summary-handoff |
| [Autocompact](05-handoffs.md#autocompact) | The harness compacts on its own |

### 🧭 Section 6 — Memory & Steering
| Term | In one line |
|---|---|
| [Memory system](06-memory-and-steering.md#memory-system) | Artificial memory by writing to files and reloading |
| [AGENTS.md](06-memory-and-steering.md#agentsmd) | A permanent brief loaded at session start |
| [Progressive disclosure](06-memory-and-steering.md#progressive-disclosure) | Loading things only as needed |
| [Context pointer](06-memory-and-steering.md#context-pointer) | A pointer toward another doc |
| [Skill](06-memory-and-steering.md#skill) | Something the agent reads to learn (tool ≠ skill) |
| [Subagent](06-memory-and-steering.md#subagent) | Heavy work in a separate context, one answer back |

### 🛠️ Section 7 — Patterns of Work
| Term | In one line |
|---|---|
| [Human-in-the-loop](07-patterns-of-work.md#human-in-the-loop) | A human alongside, steering in real time |
| [AFK](07-patterns-of-work.md#afk) | Left to run alone (sandbox essential) |
| [Automated check](07-patterns-of-work.md#automated-check) | A deterministic pass/fail (tests, lint) |
| [Automated review](07-patterns-of-work.md#automated-review) | One agent giving an opinion on another's work |
| [Human review](07-patterns-of-work.md#human-review) | Reading the diff yourself (not the summary) |
| [Vibe coding](07-patterns-of-work.md#vibe-coding) | Accepting code without reviewing it |
| [Design concept](07-patterns-of-work.md#design-concept) | A shared understanding of what's being built |
| [Grilling](07-patterns-of-work.md#grilling) | Locking down understanding with questions before any code |

### 🛠️ Part 2 — New Terms
| Term | In one line |
|---|---|
| [Slash command](../hands-on/05-new-terms.md#slash-command) | A `/`-instruction the harness runs, not the model |
| [Custom command](../hands-on/05-new-terms.md#custom-command) | Your own slash command in `.claude/commands/` |
| [Plan mode](../hands-on/05-new-terms.md#plan-mode) | Shows a plan first; codes only once you approve |
| [Checkpoint / Rewind](../hands-on/05-new-terms.md#checkpoint--rewind) | Saves each step; rewind ⏪ to an earlier point after a mistake |
| [Hooks](../hands-on/05-new-terms.md#hooks) | Scripts that run automatically on specific events |
| [Git worktree](../hands-on/05-new-terms.md#git-worktree) | Multiple working copies so agents can run side by side safely |
| [Headless mode](../hands-on/05-new-terms.md#headless-mode) | Running the agent from a script/CI without a UI |
| [Background agent](../hands-on/05-new-terms.md#background-agent) | An agent running in the background (AFK describes the mode better) |
| [Thinking tokens](../hands-on/05-new-terms.md#thinking-tokens) | The model's rough draft thinking, priced as output |
| [Temperature](../hands-on/05-new-terms.md#temperature) | The "boldness" knob on answers (low = careful, high = wild) |
| [RAG](../hands-on/05-new-terms.md#rag) | Search first, then answer (an open-book exam) |
| [Embedding](../hands-on/05-new-terms.md#embedding) | Turning text into a meaning-address; nearby address = nearby meaning |
| [Fine-tuning](../hands-on/05-new-terms.md#fine-tuning) | Nudging the parameters again; RAG/context is usually cheaper |
| [Streaming](../hands-on/05-new-terms.md#streaming) | Showing tokens on screen the moment they're made |
| [Plugin](../hands-on/05-new-terms.md#plugin) | Commands + skills + agents in one package |
| [Marketplace](../hands-on/05-new-terms.md#marketplace) | A shop for plugins (community-shared) |
| [SKILL.md](../hands-on/05-new-terms.md#skillmd) | A skill's recipe (name + description-trigger + steps) |

---

[⬅️ Back to the main page](../README.md) · [Start with Section 1 ➡️](01-the-model.md)
