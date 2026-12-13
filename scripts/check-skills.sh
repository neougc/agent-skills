#!/usr/bin/env bash
# Each skill needs a SKILL.md with name and description in its front matter,
# and the name must match the folder.
set -u
cd "$(dirname "$0")/.."
fail=0
for dir in skills/*/; do
  name=$(basename "$dir")
  f="$dir/SKILL.md"
  if [ ! -f "$f" ]; then echo "$name: missing SKILL.md"; fail=1; continue; fi
  head -1 "$f" | grep -q '^---$' || { echo "$name: no front matter"; fail=1; continue; }
  fm=$(awk 'NR==1{next} /^---$/{exit} {print}' "$f")
  printf '%s\n' "$fm" | grep -q "^name: $name\$" || { echo "$name: front matter name does not match folder"; fail=1; }
  printf '%s\n' "$fm" | grep -q '^description:' || { echo "$name: no description"; fail=1; }
done
[ $fail -eq 0 ] && echo "Skills look fine."
exit $fail
