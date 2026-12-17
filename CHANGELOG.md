# Changelog

User-visible changes only. Internal decisions belong in `notes/`.

## v0.2.1

- `check-neougc-env.sh` is now an offline format check and makes no network request. The server check is a documented call in the API reference.
- The studio viewer sends the API key only to `https://neougc.com` or to a local test server, and refuses any other `--base`.
- The plugin homepage now points to neougc.com, and the skills link to it.

## v0.2.0

- Added two free skills that need no key: `ad-formula-finder` and `price-check`.
- Added a Claude Code plugin manifest, agent rules, a setup check and brand notes.
- Added the studio viewer: a local live view of gates, shots and charges.
- `clone-video-ad` now renders end to end through the NeoUGC API with a personal API key: create, edit, quote, launch, poll and download, with a transcript check at the end.
- Added `check-neougc-env.sh` and an API reference.
- Every charge needs your approval: the analysis, then the launch at the exact quoted figure.

## v0.1.0

- Initial release: `clone-video-ad`, a nine-step workflow for remaking a video ad for a different product, with blueprint search, a separately approved spoken line, a live cost quote before any spend, and a transcript check of the result.
