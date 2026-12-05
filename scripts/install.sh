#!/usr/bin/env bash
# Install or update odin-skill in a project (Linux/macOS).
#   install.sh <project-dir> [source]
# source: git URL or path of the odin-skill repo. Default: $ODIN_SRC, else the public GitHub repo.
#   e.g. https://github.com/neocor7ex/odin-skill.git, ~/src/odin-skill, user@host:/path/to/odin-skill
# Run again later to update (git pull).
set -euo pipefail

PROJECT="${1:?usage: install.sh <project-dir> [source]}"
SRC="${2:-${ODIN_SRC:-https://github.com/neocor7ex/odin-skill.git}}"
DEST="$PROJECT/.claude/skills/odin-skill"

[ -d "$PROJECT" ] || { echo "Project folder not found: $PROJECT" >&2; exit 1; }

if [ -d "$DEST/.git" ]; then
  echo "Updating $DEST"
  git -C "$DEST" pull --ff-only
elif [ -e "$DEST" ]; then
  echo "$DEST exists but is not a git clone. Rename or remove it, then run again." >&2
  exit 1
else
  mkdir -p "$PROJECT/.claude/skills"
  echo "Cloning $SRC -> $DEST"
  git clone "$SRC" "$DEST"
fi

[ -f "$DEST/SKILL.md" ] || { echo "SKILL.md missing in $DEST" >&2; exit 1; }
echo "OK: odin-skill installed. Restart Claude in the project to load it."
