#!/bin/sh
# PreToolUse hook, matcher Bash (mlmd trust). Asks Frank before any command that merges into main,
# pushes main, or releases, for each box checked in CLAUDE.md's Trust section. Pushing a work
# branch passes. A command it can't read asks.
dir="${CLAUDE_PROJECT_DIR:-.}"
cmd=$(jq -r '.tool_input.command // ""' 2>/dev/null) || cmd="?"
box() { grep -Eq "^- \[x\] \*\*$1:\*\*" "$dir/CLAUDE.md"; }
ask() {
  printf '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"ask","permissionDecisionReason":"mlmd trust: %s waits for Frank"}}\n' "$1"
  exit 0
}
[ "$cmd" = "?" ] && ask "an unreadable command"
if printf '%s\n' "$cmd" | grep -Eq -- '--no-verify'; then
  printf '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"mlmd: --no-verify skips the gates"}}\n'
  exit 0
fi
if box Push && printf '%s\n' "$cmd" | grep -Eq 'git[^;&|]*[[:space:]]push([^;&|]*(main|--all|--mirror)|[[:space:]]*($|[;&|]))'; then ask "pushing main"; fi
if box Merge && printf '%s\n' "$cmd" | grep -Eq 'pulls/[0-9]+/merge|merge\.sh|git[^;&|]*[[:space:]]merge[^;&|]*main|HEAD:main'; then ask "a merge into main"; fi
if box Release && printf '%s\n' "$cmd" | grep -Eq 'release\.sh|git[^;&|]*[[:space:]](tag|push[^;&|]*--tags)|releases'; then ask "a release"; fi
exit 0
