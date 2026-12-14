# Agent instructions

Same rules as [CLAUDE.md](CLAUDE.md); read it first. This file exists so
Cursor, Codex and other agents that look for `AGENTS.md` find them.

## Setting up

If the user pastes this repo's URL and asks you to set it up:

1. Clone it into the current folder.
2. Run `./scripts/doctor.sh`. It checks for `curl` and `jq` and that NeoUGC
   answers. It needs no key.
3. Tell the user, in a sentence or two, that it works and what they can ask
   for now:
   - "Give me ad ideas for my product" (ad-formula-finder)
   - "How much would a 3-scene video on Seedance cost?" (price-check)
   - "Clone this ad for my product" (clone-video-ad; needs an API key and `ffmpeg`)

If `doctor.sh` fails, report which check failed and the fix it printed.
