#!/usr/bin/env bash
# CI checks: every skill has valid front matter, and no file an agent reads holds a price.
set -u
cd "$(dirname "$0")/.."
fail=0

# Each skill needs a SKILL.md with a description and a name that matches its folder.
for dir in skills/*/; do
  name=$(basename "$dir")
  f="$dir/SKILL.md"
  if [ ! -f "$f" ]; then echo "$name: missing SKILL.md"; fail=1; continue; fi
  head -1 "$f" | grep -q '^---$' || { echo "$name: no front matter"; fail=1; continue; }
  fm=$(awk 'NR==1{next} /^---$/{exit} {print}' "$f")
  printf '%s\n' "$fm" | grep -q "^name: $name\$" || { echo "$name: front matter name does not match folder"; fail=1; }
  printf '%s\n' "$fm" | grep -q '^description:' || { echo "$name: no description"; fail=1; }
done

# Agents quote what they read, so prices must come from the live quote endpoint instead.
pattern='([0-9][0-9,.]*[[:space:]]*(credits?|cr)\b)|(\$[0-9]+(\.[0-9]+)?)|([0-9]+(\.[0-9]+)?[[:space:]]*(USD|usd)\b)|(per[[:space:]]+(US[[:space:]]+)?dollar)'
files=$(ls README.md CLAUDE.md AGENTS.md skills/*/*.md skills/*/references/*.md 2>/dev/null | sort -u)
hits=$(grep -nEi "$pattern" $files || true)
if [ -n "$hits" ]; then
  echo "Possible hardcoded prices. Use the quote endpoint instead:"
  echo "$hits"
  fail=1
fi

[ $fail -eq 0 ] && echo "Checks passed."
exit $fail
