#!/usr/bin/env bash
# Symlink every skill in skills/ into the user-level skill folders.
# Claude Code reads ~/.claude/skills; OpenCode and most other harnesses
# read ~/.claude/skills or ~/.agents/skills as well.
#
# Usage: scripts/install.sh [target-dir ...]
#   default targets: ~/.claude/skills ~/.agents/skills
set -euo pipefail

repo="$(cd "$(dirname "$0")/.." && pwd)"
targets=("$@")
[ ${#targets[@]} -eq 0 ] && targets=("$HOME/.claude/skills" "$HOME/.agents/skills")

for target in "${targets[@]}"; do
  mkdir -p "$target"
  for skill in "$repo"/skills/*/; do
    name="$(basename "$skill")"
    link="$target/$name"
    if [ -e "$link" ] && [ ! -L "$link" ]; then
      echo "skip $link (exists and is not a symlink)" >&2
      continue
    fi
    ln -sfn "${skill%/}" "$link"
    echo "linked $link" >&2
  done
done
