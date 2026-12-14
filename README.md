<p align="center">
  <a href="https://neougc.com"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/neougc-logo-dark-bg.svg">
    <img src="assets/neougc-logo-light-bg.svg" width="460" alt="NeoUGC Agent Skills">
  </picture></a>
</p>

<h3 align="center">Plan, price and clone AI UGC video ads, with an agent that asks before it spends.</h3>

<p align="center">
  <a href="#a-sample-ad"><strong>Sample</strong></a> &nbsp;&bull;&nbsp;
  <a href="#quickstart"><strong>Quickstart</strong></a> &nbsp;&bull;&nbsp;
  <a href="#how-it-works"><strong>How it works</strong></a>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-black.svg"></a>
  <img alt="Works with Claude Code and Cursor" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Cursor-black.svg">
</p>

| Skill | Ask it | Needs a key |
|---|---|---|
| [clone-video-ad](skills/clone-video-ad/SKILL.md) | "Clone this ad for my product" | yes, to render |
| [ad-formula-finder](skills/ad-formula-finder/SKILL.md) | "Give me ad ideas for my cold brew" | no |
| [price-check](skills/price-check/SKILL.md) | "What would 3 scenes on Kling cost?" | no |

## A sample ad

<p align="center">
  <a href="assets/sample-ad.mp4"><img src="assets/sample-ad.webp" width="900" alt="A scrolling storyboard of the eight shots on the left with the spoken words highlighted, the finished serum ad on the right with captions, and a timeline below"></a>
  <br><em>The storyboard on the left, the ad on the right. Click for the full 29 seconds with sound.</em>
</p>

## Quickstart

In Claude Code or Cursor, open an empty folder and paste:

```text
https://github.com/neougc/agent-skills set this up for me
```

Or install it as a Claude Code plugin:

```text
/plugin marketplace add neougc/agent-skills
/plugin install neougc@neougc
```

The two free skills need only `curl` and `jq`. To clone ads you also need `ffmpeg`, a speech recognizer such as `faster-whisper`, and an API key from [neougc.com](https://neougc.com) (Settings, Security & Data, API keys). Put the key in `.env` yourself, not in the chat:

```bash
echo 'NEOUGC_API_KEY=neo_...' >> .env
./skills/clone-video-ad/scripts/check-neougc-env.sh
```

Then ask your agent:

```text
Clone this ad for my product: https://example.com/winning-ad.mp4
Product: a vitamin C serum, fragrance free, travel size. Spoken language: English.
```

To skip the usual questions, copy `brand.template.md` to `brand.md` and fill it in.

## How it works

**Read the source** → **you approve the script** → **you approve each charge** → **render** → **transcript check**

- **Nothing is spent without a yes.** Analysis and launch are approved separately, and the launch carries the exact figure you saw.
- **The result is checked.** The finished video is transcribed and compared with your script, shot by shot.
- **Your key stays yours.** It lives in `.env`, is never printed, and only works on the clone routes.

Only adapt ads you own or have permission to use. Sources must be 90 seconds and 50 MB or less. Full procedure: [SKILL.md](skills/clone-video-ad/SKILL.md) · [API reference](skills/clone-video-ad/references/api.md) · [Security](.github/SECURITY.md)

## Watch it live

A local viewer shows the approval gates, every shot's status and what has been charged.

![NeoUGC Studio viewer replaying a sample run: approval gates on the left, shot list and charge bars on the right](assets/studio-demo.gif)

*A replay of sample data, not real prices.*

```bash
python3 skills/clone-video-ad/scripts/studio.py <projectId> --frames frames --open   # a real project
python3 skills/clone-video-ad/scripts/studio.py --demo --open                        # the sample above
```

---

MIT [License](LICENSE). Claude and Claude Code are products of Anthropic; this independent skill pack is not affiliated with or endorsed by Anthropic.
