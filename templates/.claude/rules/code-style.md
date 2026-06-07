# Code-style rules

> 💡 **The idea behind this folder:** when AGENTS.md gets bloated, it eats into the [attention budget](https://github.com/dhrupo/dictionary-of-ai-coding-english/blob/main/dictionary/04-failure-modes.md#attention-budget).
> So split topic-specific rules into small files like this one, and in AGENTS.md just say it in one line:
> *"Code-style rules: see .claude/rules/code-style.md"* — it gets read only when needed.
> (This splitting pattern is borrowed from the [poshan0126/dotclaude](https://github.com/poshan0126/dotclaude) template pattern.)

- Names should tell you what they do — not `data2`, `temp`, `x`.
- A function does one thing; if it does ten, break it up.
- Write comments for the "why", not the "what" — the code already says what's happening.
- Follow the style that's already in the file — don't impose your own taste.
