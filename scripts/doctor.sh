#!/usr/bin/env bash
# Checks that this machine can run the NeoUGC skills. Needs no API key.
set -u

fail=0
ok()  { printf '  ok    %s\n' "$1"; }
bad() { printf '  FAIL  %s\n        fix: %s\n' "$1" "$2"; fail=1; }

cd "$(dirname "$0")/.."
[ -f .env ] && set -a && . ./.env && set +a
BASE="${NEOUGC_BASE_URL:-https://neougc.com}"

echo "NeoUGC agent skills: doctor"

command -v curl >/dev/null 2>&1 && ok "curl found" \
  || bad "curl missing" "install curl with your package manager"
command -v jq >/dev/null 2>&1 && ok "jq found" \
  || bad "jq missing" "macOS: brew install jq; Debian/Ubuntu: sudo apt install jq; Windows: use WSL or Git Bash and install jq"

if command -v curl >/dev/null 2>&1 && command -v jq >/dev/null 2>&1; then
  body=$(curl -sS -m 20 "$BASE/api/agent-skills/quote?type=video&scenes=1" 2>&1)
  if printf '%s' "$body" | jq -e '.success == true and (.credits | type == "number")' >/dev/null 2>&1; then
    ok "quote endpoint answers at $BASE"
  else
    bad "quote endpoint did not answer at $BASE" "check your connection, or NEOUGC_BASE_URL in .env (host only, no trailing slash)"
  fi
  body=$(curl -sS -m 20 "$BASE/api/agent-skills/prompt-search?q=ugc&limit=1" 2>&1)
  if printf '%s' "$body" | jq -e '.success == true' >/dev/null 2>&1; then
    ok "formula search answers"
  else
    bad "formula search did not answer" "try again later; if it persists, open an issue"
  fi
fi

command -v ffmpeg >/dev/null 2>&1 && ok "ffmpeg found" \
  || printf '  note  ffmpeg missing: needed only by clone-video-ad\n'

exit $fail
