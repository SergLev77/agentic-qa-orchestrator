#!/usr/bin/env bash
# Creates the execution layer (layer B) for the Agentic QA Orchestrator.
# Copies starter templates without overwriting existing files.
#
# Usage:
#   bash bootstrap/new-workspace.sh "$HOME/Documents/qa-project"
set -euo pipefail

TARGET="${1:-$HOME/Documents/qa-project}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATES="$SCRIPT_DIR/templates"

if [ ! -d "$TEMPLATES" ]; then
  echo "Templates folder not found: $TEMPLATES" >&2
  exit 1
fi

dirs=(
  "core"
  "knowledge/domain"
  "knowledge/integrations"
  "knowledge/qa"
  "features"
  "scripts"
  "tools"
  ".secrets"
)

echo "Creating workspace at $TARGET"
for d in "${dirs[@]}"; do
  mkdir -p "$TARGET/$d"
done

# Copy templates, never overwrite.
(cd "$TEMPLATES" && find . -type f) | while read -r rel; do
  rel="${rel#./}"
  dest="$TARGET/$rel"
  if [ -e "$dest" ]; then
    echo "  skip (exists): $rel"
  else
    mkdir -p "$(dirname "$dest")"
    cp "$TEMPLATES/$rel" "$dest"
    echo "  create: $rel"
  fi
done

cat <<EOF

Done. Next steps:
  1. Edit core/STANDS.md and core/knowledge-index.md with your real stands and routes.
  2. Put real scripts into scripts/ (names must match AGENTS.md and the skills).
  3. Put tokens into env / .secrets/ / .env (never into tracked files).
  4. Run the 'agent-onboarding' skill, then 'access-verify'.
  5. Confirm the first real fact (SQL row, log, fetched test case).
EOF
