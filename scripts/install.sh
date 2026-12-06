#!/usr/bin/env bash
# Copy hold-my-beer skills into the folders agents read.
#   ./scripts/install.sh          -> ./.claude/skills and ./.agents/skills (current project)
#   ./scripts/install.sh --user   -> ~/.claude/skills and ~/.agents/skills
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)/skills"
if [[ "${1:-}" == "--user" ]]; then BASE="$HOME"; else BASE="$(pwd)"; fi
for target in "$BASE/.claude/skills" "$BASE/.agents/skills"; do
  mkdir -p "$target"
  for d in "$SRC"/*/; do
    name="$(basename "$d")"
    rm -rf "${target:?}/$name"
    cp -R "$d" "$target/$name"
  done
  echo "Installed $(ls "$SRC" | wc -l | tr -d ' ') skills into $target"
done
