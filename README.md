# NeoUGC agent skills

Plan and price AI UGC video ads on [NeoUGC](https://neougc.com) from Claude
Code or Cursor. Describe your product, get a proven ad formula adapted to it,
and see the exact credit cost before anything is spent.

This is an early release. The two skills here are free and need no account or
API key. Skills that generate video from your editor will follow once NeoUGC
issues API keys.

## Install

In Claude Code or Cursor, open an empty folder and paste:

```text
https://github.com/neougc/agent-skills set this up for me
```

The agent clones the repo and runs `./scripts/doctor.sh`, which checks for
`curl` and `jq` and that NeoUGC answers.

Or as a Claude Code plugin:

```text
/plugin marketplace add neougc/agent-skills
/plugin install neougc@neougc
```

You need macOS, Linux, or WSL/Git Bash on Windows, with `curl` and `jq`.

## Skills

| Skill | Ask it | What it does |
| --- | --- | --- |
| [ad-formula-finder](skills/ad-formula-finder/SKILL.md) | "Give me ad ideas for my cold brew" | Searches NeoUGC's ad formulas and director blueprints, then adapts the best match to your product with the hook, beats, camera notes and script |
| [price-check](skills/price-check/SKILL.md) | "What would 3 scenes on Kling cost? And a 480p draft?" | Gets the exact credit and USD price from NeoUGC's servers, side by side when you are comparing options |

## How pricing works

NeoUGC sells credits at 100 per US dollar. There is no price list in this repo.
Every number an agent shows you comes from NeoUGC's quote endpoint, called in
the same session, and the agent asks for your yes before any paid step. Prices
follow the upstream video and image models, so a copied number would go out of
date; CI fails if one is added to a skill file.

## Brand notes

Copy `brand.template.md` to `brand.md` and fill in your product, audience,
provable selling points and words to avoid. Agents read it before asking you
questions. `brand.md` is gitignored.

## Run it on NeoUGC

Take the brief and model the agent gives you to
[neougc.com](https://neougc.com) to render it. NeoUGC has 14 native-audio video
models, 12 ad formats, 18 script languages, and refunds failed or silent clips
automatically.

## Contributing

Each skill is a folder in `skills/` with a `SKILL.md`. Before opening a PR, run:

```bash
./scripts/check-skills.sh
./scripts/check-no-prices.sh
```

## License

MIT. See [LICENSE](LICENSE).

Claude and Claude Code are Anthropic products and Cursor is Anysphere's. This
pack is made by NeoUGC and is not affiliated with either.
