#!/usr/bin/env bash
# Checks that NEOUGC_API_KEY is present and accepted. Never prints the key.
# Reads .env from the current directory if the variable is not already set.
set -uo pipefail
BASE="${NEOUGC_BASE_URL:-https://neougc.com}"
if [[ -z "${NEOUGC_API_KEY:-}" && -f .env ]]; then
  NEOUGC_API_KEY="$(grep -E '^NEOUGC_API_KEY=' .env | tail -1 | cut -d= -f2- | tr -d '"' | tr -d "'")"
fi
if [[ -z "${NEOUGC_API_KEY:-}" ]]; then
  echo "NEOUGC_API_KEY is not set. Create a key in neougc.com: Settings > Security & Data > API keys, then add NEOUGC_API_KEY=... to .env"
  exit 2
fi
if [[ ! "$NEOUGC_API_KEY" =~ ^neo_[A-Za-z0-9]{20,}$ ]]; then
  echo "NEOUGC_API_KEY does not look like a NeoUGC key (expected neo_ followed by letters and digits)."
  exit 2
fi
body="$(mktemp)"; trap 'rm -f "$body"' EXIT
code="$(curl -s -o "$body" -w '%{http_code}' -H "Authorization: Bearer $NEOUGC_API_KEY" "$BASE/api/rea/projects?lite=1")"
case "$code" in
  200) echo "ok: key accepted by $BASE (balance: $(grep -o '"credits":[0-9.]*' "$body" | head -1 | cut -d: -f2))";;
  401) echo "401: key is invalid, expired or revoked. Create a new one in the NeoUGC settings."; exit 1;;
  403) echo "403: this key may not use that endpoint."; exit 1;;
  429) echo "429: rate limited. Wait and retry."; exit 1;;
  *)   echo "unexpected HTTP $code from $BASE"; exit 1;;
esac
