# Contributing

Thanks for helping. Issues and pull requests are welcome.

## Before you open an issue

- Run `skills/clone-video-ad/scripts/check-neougc-env.sh` if the problem involves the key. It checks the format offline; the "Check the key" call in `references/api.md` asks the server.
- Say which agent you use (Claude Code or Cursor), the version (top of `CHANGELOG.md`), and the step
  of `SKILL.md` where it went wrong.
- Never paste an API key. Replace it with `neo_...`.

## Pull requests

- Keep skill files free of prices, credit amounts and rate tables. Every figure must come from a
  live response at run time.
- Keep each approval in the workflow: the spoken line, the analysis charge, the launch.
- Keep `SKILL.md` short enough to read in one pass. Put long reference material under
  the skill's `references/` folder.
- Run `./.github/check.sh`.
- Describe what you changed and how you checked it.
