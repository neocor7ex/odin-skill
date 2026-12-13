#!/usr/bin/env bash
# Install or update odin-skill in a project (Linux/macOS), for one or more coding agents.
#   install.sh <project-dir> [source]
#   ODIN_AGENTS=claude,antigravity,opencode,hermes install.sh <project-dir>     (default: claude,antigravity)
# source: git URL or path of the odin-skill repo. Default: $ODIN_SRC, else the public GitHub repo.
#   e.g. https://github.com/neocor7ex/odin-skill.git, ~/src/odin-skill, user@host:/path/to/odin-skill
# Agents and where each one looks for skills:
#   claude       <project>/.claude/skills       Claude Code (OpenCode also reads it)
#   antigravity  <project>/.agents/skills       Antigravity (OpenCode also reads it)
#   opencode     <project>/.opencode/skills     OpenCode only (not needed when claude or antigravity is listed)
#   hermes       ~/.hermes/skills               Hermes (home folder; $HERMES_HOME overrides ~/.hermes)
# One real clone is kept (an existing one, else the first project-level agent listed); the other places get links to it.
# Run again later to update (git pull).
set -euo pipefail

PROJECT="${1:?usage: install.sh <project-dir> [source]}"
SRC="${2:-${ODIN_SRC:-https://github.com/neocor7ex/odin-skill.git}}"
AGENTS="${ODIN_AGENTS:-claude,antigravity}"

[ -d "$PROJECT" ] || { echo "Project folder not found: $PROJECT" >&2; exit 1; }
PROJECT="$(cd "$PROJECT" && pwd)"

dir_for() {  # agent -> project-level skills folder ("" for hermes)
  case "$1" in
    claude) echo ".claude/skills" ;;
    antigravity) echo ".agents/skills" ;;
    opencode) echo ".opencode/skills" ;;
    hermes) echo "" ;;
  esac
}

IFS=',' read -ra LIST <<< "$AGENTS"
for a in "${LIST[@]}"; do
  case "$a" in claude|antigravity|opencode|hermes) ;; *) echo "Unknown agent '$a' (use claude, antigravity, opencode, hermes)" >&2; exit 2 ;; esac
done

CANON=""
for d in .claude/skills .agents/skills .opencode/skills; do
  [ -d "$PROJECT/$d/odin-skill/.git" ] && { CANON="$d"; break; }
done
if [ -z "$CANON" ]; then
  for a in "${LIST[@]}"; do
    d="$(dir_for "$a")"
    [ -n "$d" ] && { CANON="$d"; break; }
  done
fi
[ -n "$CANON" ] || { echo "List at least one project-level agent (claude, antigravity or opencode)." >&2; exit 2; }
DEST="$PROJECT/$CANON/odin-skill"

if [ -d "$DEST/.git" ]; then
  echo "Updating $DEST"
  git -C "$DEST" pull --ff-only
elif [ -e "$DEST" ]; then
  echo "$DEST exists but is not a git clone. Rename or remove it, then run again." >&2
  exit 1
else
  mkdir -p "$PROJECT/$CANON"
  echo "Cloning $SRC -> $DEST"
  git clone "$SRC" "$DEST"
fi
[ -f "$DEST/SKILL.md" ] || { echo "SKILL.md missing in $DEST" >&2; exit 1; }

for a in "${LIST[@]}"; do
  if [ "$a" = hermes ]; then
    H="${HERMES_HOME:-$HOME/.hermes}/skills"; mkdir -p "$H"; link="$H/odin-skill"; target="$DEST"
  else
    d="$(dir_for "$a")"
    [ "$d" = "$CANON" ] && continue
    mkdir -p "$PROJECT/$d"; link="$PROJECT/$d/odin-skill"; target="../../$CANON/odin-skill"
  fi
  if [ -L "$link" ] || [ ! -e "$link" ]; then
    ln -sfn "$target" "$link"; echo "Linked $link"
  else
    echo "Skipped $link: it exists and is not a link" >&2
  fi
done
echo "OK: odin-skill installed for: $AGENTS. Restart the agent in the project to load it."
