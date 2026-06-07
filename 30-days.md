# 🗓️ The 30-Day Practice Path

Reading is done — but knowing and doing are not the same thing. The words will only become real habits through hands-on practice.
So now it's one tiny mission a day — just 5-15 minutes. A little every day, and a lot over 30 days.

> 💡 *Fork it and tick a box every day!*

[⬅️ Home](README.md)

---

## 🧭 How this works

- 👀 **Weeks 1-2 — nothing to install.** Any free AI chat (Claude.ai, ChatGPT, whatever's handy) will do. Just practice watching with your eyes open.
- 🧰 **Weeks 3-4 — hands-on.** Here you'll need an AI coding tool. But don't worry — every hands-on mission comes with a 📖 **read-only alternative**; you won't fall behind even without the tool.
- ⏸️ **No shame in falling behind.** Missed a day? No big deal — pause, and pick up the next day right where you left off. This isn't a race; it's building a habit.

> 🐠 Goldi says: "A little every day — even if I sometimes forget like I do, the ticks in the notebook still stay! Falling behind isn't stopping, as long as you pick it back up."

---

## Week 1 — Eyes open 👀

> Nothing to build this week — just *watch* how the AI behaves. See for yourself what the words actually look like in real life.

- [ ] **Day 1:** Ask any AI chat the exact same question twice — did the two answers match? → Covered in: [Non-determinism](dictionary/01-the-model.md#non-determinism)
- [ ] **Day 2:** Have a conversation in one chat, then open a brand-new chat and ask it about the earlier conversation — does it remember? → Covered in: [Stateless](dictionary/02-sessions-context-turns.md#stateless)
- [ ] **Day 3:** Deliberately drag one chat on for a long time, through a lot of back-and-forth — did the answers start getting blurry/muddled? Look for the signs → Covered in: [Smart zone to dumb zone](dictionary/04-failure-modes.md#smart-zone)
- [ ] **Day 4:** Ask about a topic you yourself know well — did you catch any wrong or made-up parts in the answer? → Covered in: [Hallucination](dictionary/04-failure-modes.md#hallucination)
- [ ] **Day 5:** Pick any 5 words from the [cheat sheet](dictionary/00-concept-map-and-cheatsheet.md) and explain them to someone in your own words (if you can explain it, you've really got it).
- [ ] **Day 6:** Re-read [Rafi's Chapter 1](story/01-the-dream.md) and [Chapter 2](story/02-the-plan.md) — without looking at the margin notes, try to spot for yourself which concept is at work where.
- [ ] **Day 7:** 🎯 **Weekly review**
  <details>
  <summary>Three questions — test yourself</summary>

  - What does stateless mean? Why doesn't a new chat remember the earlier one?
  - How do you spot a hallucination? Name one sign.
  - What's one sign of the dumb zone?

  </details>

---

## Week 2 — Prompt practice ✍️

> Now the focus is on *how* you say things. Same task, with a good prompt and with a bad one — see the difference for yourself.

- [ ] **Day 8:** Deliberately give a vague prompt ("write me something good") — notice how muddled the result is → Covered in: [Prompting patterns](hands-on/03-prompting-patterns.md)
- [ ] **Day 9:** Take that same vague prompt from yesterday and rewrite it following the [5 patterns](hands-on/03-prompting-patterns.md) — see the difference → Covered in: [One job per turn](hands-on/03-prompting-patterns.md#one-job-per-turn)
- [ ] **Day 10:** Tell the AI "ask me questions one at a time first, then answer" — did the questions reveal gaps in your own thinking? → Covered in: [Brainstorming](hands-on/04-popular-skills.md#-brainstorming)
- [ ] **Day 11:** Take one of your own plans or ideas and say "find the weak spots in this" — what gaps surfaced? → Covered in: [Grill-me](hands-on/04-popular-skills.md#-grill-me)
- [ ] **Day 12:** Instead of describing an error or problem yourself, paste it in exactly as is — compare with your earlier (described) experience → Covered in: [Paste the whole error](hands-on/03-prompting-patterns.md#paste-the-whole-error)
- [ ] **Day 13:** For any claim the AI makes, say "show me proof / demonstrate it" — build the habit of verifying instead of accepting blindly → Covered in: [Verification before completion](hands-on/04-popular-skills.md#-verification-before-completion)
- [ ] **Day 14:** 🎯 **Weekly review**
  <details>
  <summary>Three questions — test yourself</summary>

  - How did the result differ between a vague prompt and a clear one?
  - Why is grill-me useful *before* writing code?
  - How do you verify the AI's claims?

  </details>

---

## Week 3 — Tools in hand 🧰

> Now it's time to pick up real tools. If you don't have a tool, there's a 📖 read-only alternative under each one — don't fall behind.

- [ ] **Day 15:** Open an AI coding tool — set up your first session ([Hands-on 1](hands-on/01-cli-commands.md)) → Covered in: [Slash command](hands-on/01-cli-commands.md#slash-command)
  - 📖 *Read-only alternative:* Read through all of [Hands-on 1](hands-on/01-cli-commands.md) once.
- [ ] **Day 16:** `/clear` and `/compact` — run both and feel the difference ([Hands-on 1](hands-on/01-cli-commands.md)) → Covered in: [`/clear`](hands-on/01-cli-commands.md#clear) and [`/compact`](hands-on/01-cli-commands.md#compact)
  - 📖 *Read-only alternative:* Read the [`/clear`](hands-on/01-cli-commands.md#clear) and [`/compact`](hands-on/01-cli-commands.md#compact) entries and write the difference in your own words.
- [ ] **Day 17:** Copy [templates/AGENTS.md](templates/AGENTS.md) into one of your own folders and fill in the blanks → Covered in: [AGENTS.md](dictionary/06-memory-and-steering.md#agentsmd)
  - 📖 *Read-only alternative:* Read what the filled-in `AGENTS.md` in [Rafi's Chapter 2](story/02-the-plan.md) looks like.
- [ ] **Day 18:** Give a small task in plan mode — without touching any files, look at just the plan first ([Hands-on 1](hands-on/01-cli-commands.md#plan-mode-shifttab)) → Covered in: [Plan mode](hands-on/01-cli-commands.md#plan-mode-shifttab)
  - 📖 *Read-only alternative:* Read the plan-mode part of [Rafi's Chapter 2](story/02-the-plan.md).
- [ ] **Day 19:** When the agent heads the wrong way, press ESC to stop it — practice at least once ([Hands-on 1](hands-on/01-cli-commands.md#esc-stopping)) → Covered in: [ESC (stop)](hands-on/01-cli-commands.md#esc-stopping)
  - 📖 *Read-only alternative:* Read the ESC moment in [Rafi's Chapter 3](story/03-building.md).
- [ ] **Day 20:** Use `#` to jot a preference into memory ([Hands-on 1](hands-on/01-cli-commands.md#-memory-shortcut)) → Covered in: [Memory system](dictionary/06-memory-and-steering.md#memory-system)
  - 📖 *Read-only alternative:* Read the [Memory system](dictionary/06-memory-and-steering.md#memory-system) entry.
- [ ] **Day 21:** 🎯 **Weekly review**
  <details>
  <summary>Three questions — test yourself</summary>

  - `/clear` and `/compact` — which one, when?
  - Why is plan mode useful — before any files are touched?
  - What do you press to stop the agent when it goes off track?

  </details>

---

## Week 4 — Following Rafi's path 🐠

> The last week — now make Rafi's habits your own: handoffs, skills, reviews, cost-sense, safety. Each one comes with a 📖 alternative.

- [ ] **Day 22:** Copy [templates/.claude/commands/handoff.md](templates/.claude/commands/handoff.md) and build your own `/handoff` command → Covered in: [Handoff](hands-on/04-popular-skills.md#-handoff)
  - 📖 *Read-only alternative:* Read the handoff part of [Hands-on 4](hands-on/04-popular-skills.md#-handoff).
- [ ] **Day 23:** `/handoff` → `/clear` → in a new session, feed it the artifact and pick the work back up → Covered in: [Handoff artifact](dictionary/05-handoffs.md#handoff-artifact)
  - 📖 *Read-only alternative:* Read [Rafi's Chapter 4](story/04-everything-breaks.md) through [Chapter 5](story/05-review-and-rescue.md) in order.
- [ ] **Day 24:** Your first [SKILL.md](templates/.claude/skills/friendly-commit/SKILL.md) — copy `bangla-commit` or build one of your own → Covered in: [Skill](dictionary/06-memory-and-steering.md#skill)
  - 📖 *Read-only alternative:* Read the `SKILL.md` walkthrough in [Hands-on 4](hands-on/04-popular-skills.md#your-first-skillmd).
- [ ] **Day 25:** Have it build something small, but first say "here's how I'll know the task is done" — the criteria come first! → Covered in: [State success criteria](hands-on/03-prompting-patterns.md#state-success-criteria)
  - 📖 *Read-only alternative:* Read the show-me-proof rule in [Rafi's Chapter 3](story/03-building.md).
- [ ] **Day 26:** Read the diff of the agent's changes yourself — ask at least one question → Covered in: [Human review](dictionary/07-patterns-of-work.md#human-review)
  - 📖 *Read-only alternative:* Read the API-key scene in [Rafi's Chapter 5](story/05-review-and-rescue.md).
- [ ] **Day 27:** Run a simple task on a small/fast model — feel the cost-sense ([Hands-on 6](hands-on/06-cost.md)) → Covered in: [Model tiers](hands-on/06-cost.md#which-model-when-model-tiers)
  - 📖 *Read-only alternative:* Read [Hands-on 6](hands-on/06-cost.md).
- [ ] **Day 28:** Run a secrets check on your own folder — is `.env` out of git? Any keys in the code? ([Hands-on 7](hands-on/07-safety.md)) → Covered in: [Secrets stay out](hands-on/07-safety.md#secrets-stay-out)
  - 📖 *Read-only alternative:* Read [Hands-on 7](hands-on/07-safety.md).
- [ ] **Day 29:** Start a small project of your own — like Rafi: brainstorm first, then plan, then hands-on → Covered in: [Brainstorming](hands-on/04-popular-skills.md#-brainstorming)
  - 📖 *Read-only alternative:* Read [the whole story](story/01-the-dream.md) again in one sitting.
- [ ] **Day 30:** 🎓 **Graduation:** Lay your own 30-day mistake-list next to [Rafi's mistake notebook](story/06-shipped.md) and compare + teach someone any one concept. (Teaching is the biggest test of all — whatever you can explain is what you've truly learned.)

---

## 🎉 30 days done — congratulations!

You made it through all 30 missions. At the start the words were hard; now they're your everyday habit. 🚀
Like Rafi, you too now know — which tool to reach for, and when.

- 💡 Got a mission idea of your own? Something that'd help others? Add it 👉 [CONTRIBUTING.md](CONTRIBUTING.md)
- 🐠 And remember Goldi's last word: memory fades, paper stays; mistakes happen, habits save you.

[⬅️ Back to home](README.md)
</content>
</invoke>
