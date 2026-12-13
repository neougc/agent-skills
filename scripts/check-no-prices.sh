#!/usr/bin/env bash
# Fails if a skill or rules file contains what looks like a hardcoded price.
# Agents read these files when a user asks about cost, and quote what they find.
# Prices must come from the live quote endpoint instead.
set -u
cd "$(dirname "$0")/.."

pattern='([0-9][0-9,.]*[[:space:]]*(credits?|cr)\b)|(\$[0-9]+(\.[0-9]+)?)|([0-9]+(\.[0-9]+)?[[:space:]]*(USD|usd)\b)'
files=$(ls CLAUDE.md AGENTS.md .cursor/rules/*.mdc skills/*/SKILL.md skills/*/*.md 2>/dev/null | sort -u)

hits=$(grep -nEi "$pattern" $files || true)
if [ -n "$hits" ]; then
  echo "Possible hardcoded prices found. Use the quote endpoint instead:"
  echo "$hits"
  exit 1
fi
echo "No hardcoded prices."
