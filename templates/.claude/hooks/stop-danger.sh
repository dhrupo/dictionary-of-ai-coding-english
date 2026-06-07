#!/usr/bin/env bash
# What: an example hook — blocks dangerous commands before they ever run
# Where taught: hands-on/05 (hooks — the sensor light by the door), hands-on/07 (security)
# Use: copy it to .claude/hooks/stop-danger.sh in your own project,
#      then wire it up in settings.json (see the settings.json next to this) and chmod +x it.
#
# How a hook works: this script runs by itself *before* the agent runs any Bash command.
# exit 2 means "stop!" — the command won't run, and the agent sees the stderr message.

INPUT=$(cat)   # the hook gets JSON on stdin; to keep it simple we just search the raw text

DANGER=(
  "rm -rf /"
  "rm -rf ~"
  "git push --force"
  "git reset --hard origin"
)

for p in "${DANGER[@]}"; do
  if printf '%s' "$INPUT" | grep -qF "$p"; then
    echo "⛔ Danger! '$p' — this command was blocked. If you really need it, let a human run it." >&2
    exit 2
  fi
done

exit 0   # safe — let it run
