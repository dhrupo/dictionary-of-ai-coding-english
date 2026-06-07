# 🎬 GIF animations

The terminal-demo GIFs in this folder were made with [**VHS**](https://github.com/charmbracelet/vhs)
— from `.tape` text scripts. That means they're **reproducible**: the source scripts are in the repo,
and anyone can rebuild or tweak them. 🎉

## ✅ Done (VHS)

| GIF | Where it's used | Source |
|---|---|---|
| `model-predict.gif` | Section 1 — Model | [`../vhs/model-predict.tape`](../vhs/model-predict.tape) |
| `parameters.gif` | Section 1 — Parameters | [`../vhs/parameters.tape`](../vhs/parameters.tape) |
| `training.gif` | Section 1 — Training | [`../vhs/training.tape`](../vhs/training.tape) |
| `inference.gif` | Section 1 — Inference | [`../vhs/inference.tape`](../vhs/inference.tape) |
| `token-split.gif` | Section 1 — Token | [`../vhs/token-split.tape`](../vhs/token-split.tape) |
| `next-token.gif` | Section 1 — Next-token prediction | [`../vhs/next-token.tape`](../vhs/next-token.tape) |
| `non-determinism.gif` | Section 1 — Non-determinism | [`../vhs/non-determinism.tape`](../vhs/non-determinism.tape) |
| `harness.gif` | Section 1 — Harness | [`../vhs/harness.tape`](../vhs/harness.tape) |
| `provider-restaurant.gif` | Section 1 — Model provider | [`../vhs/provider-restaurant.tape`](../vhs/provider-restaurant.tape) |
| `provider-request.gif` | Section 1 — Model provider request | [`../vhs/provider-request.tape`](../vhs/provider-request.tape) |
| `prefix-cache.gif` | Section 1 — Prefix cache | [`../vhs/prefix-cache.tape`](../vhs/prefix-cache.tape) |
| `context-window.gif` | Section 2 — Context window | [`../vhs/context-window.tape`](../vhs/context-window.tape) |
| `sandbox.gif` | Section 3 — Sandbox | [`../vhs/sandbox.tape`](../vhs/sandbox.tape) |
| `smart-dumb-zone.gif` | Section 4 — Smart zone | [`../vhs/smart-dumb-zone.tape`](../vhs/smart-dumb-zone.tape) |
| `slash-commands.gif` | Hands-on 1 — /compact | [`../vhs/slash-commands.tape`](../vhs/slash-commands.tape) |
| `plan-mode.gif` | Hands-on 1 — Plan mode | [`../vhs/plan-mode.tape`](../vhs/plan-mode.tape) |
| `folder-tree.gif` | Hands-on 2 — Folder structure | [`../vhs/folder-tree.tape`](../vhs/folder-tree.tape) |
| `handoff.gif` | Hands-on 4 — Handoff | [`../vhs/handoff.tape`](../vhs/handoff.tape) |
| `esc-interrupt.gif` | Hands-on 1 — ESC (interrupt) | [`../vhs/esc-interrupt.tape`](../vhs/esc-interrupt.tape) |
| `bad-good-prompt.gif` | Hands-on 3 — Give the file's address | [`../vhs/bad-good-prompt.tape`](../vhs/bad-good-prompt.tape) |
| `tdd-cycle.gif` | Hands-on 4 — Test-driven development | [`../vhs/tdd-cycle.tape`](../vhs/tdd-cycle.tape) |
| `subagent.gif` | Hands-on 4 — Subagent-driven development | [`../vhs/subagent.tape`](../vhs/subagent.tape) |
| `temperature.gif` | Hands-on 5 — Temperature | [`../vhs/temperature.tape`](../vhs/temperature.tape) |
| `rag.gif` | Hands-on 5 — RAG | [`../vhs/rag.tape`](../vhs/rag.tape) |
| `cache-hit.gif` | Hands-on 6 — Cache-friendly habits | [`../vhs/cache-hit.tape`](../vhs/cache-hit.tape) |
| `prompt-injection.gif` | Hands-on 7 — Prompt injection | [`../vhs/prompt-injection.tape`](../vhs/prompt-injection.tape) |

### How to rebuild them

```bash
# install once: vhs + ffmpeg + ttyd
brew install vhs            # macOS

cd assets/vhs
vhs token-split.tape        # -> ../gifs/token-split.gif
```

> ⚠️ **Note:** the VHS terminal font has no Bangla glyphs, which is one reason the text inside the GIFs is in
> English (which is just as natural as a real AI-coding terminal). The explanations sit outside the GIF, in the
> surrounding markdown.

## 🟢 No placeholders left

Every GIF placeholder in the dictionary is now filled with a VHS terminal demo. To add a GIF for a new term:
write a small ANSI bash script in `assets/vhs/scripts/`, put a `.tape` next to it, run `vhs <name>.tape`,
then embed it in the relevant section.
