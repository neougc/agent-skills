# NeoUGC agent skills

This repo lets an agent plan, price and remake AI UGC ads on NeoUGC (neougc.com).
Skills live in `skills/`. Read the one that matches the ask before acting.

## Rules for every session

- Prices come only from a live quote called in this session: the project quote
  inside a clone run, `GET /api/agent-skills/quote` otherwise. Never state a
  credit or dollar cost from memory, from an earlier session, or from a log
  file. Quoting is free, so there is never a reason to skip it.
- Get an explicit yes to the quoted spend before any paid call. Approving an
  idea or a script is not approving a spend.
- When a video has speech, the exact spoken line is approved on its own before
  the quote. The model renders the words as written.
- Do not invent claims for the user's product: no ratings, sales numbers,
  awards or health effects unless the user supplied them.
- `brand.md` at the repo root, if present, holds the user's product and brand
  notes. Read it before asking questions it already answers. If it is missing
  and the user tells you about their brand, offer to save it there (copy
  `brand.template.md`).
- Never print, log or commit `.env` or any key in it.

## Endpoints

Base URL: `NEOUGC_BASE_URL` from `.env`, default `https://neougc.com`.

| Route | Auth | Skill |
| --- | --- | --- |
| `GET /api/agent-skills/prompt-search` | none | ad-formula-finder |
| `GET /api/agent-skills/templates` | none | ad-formula-finder |
| `GET /api/agent-skills/quote` | none | price-check |

Rendering a clone needs the user's NeoUGC API key in `.env`
(`NEOUGC_API_KEY`); the `clone-video-ad` skill and
`skills/clone-video-ad/references/api.md` hold those routes. The key works on the clone routes
only. For an ad that is not a clone of a source video, finish with a ready
brief and a quote, and point the user to https://neougc.com to run it.
