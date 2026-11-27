# Contributing

Thanks for helping improve this tool. Bug reports, ideas and pull requests are welcome.

## Project layout

The whole tool is one file, `index.html` (HTML, CSS and JavaScript together). Edit it directly.

## Workflow

1. Edit `index.html`.
2. Run `python scripts/check_syntax.py` (needs Node.js) to catch syntax errors.
3. Open `index.html` in Chrome or Edge and test with the files in `examples/`.

## Before you open a pull request

- Keep the change focused; one fix or feature per pull request.
- Add a line to `CHANGELOG.md` under "Unreleased".
- Never commit real or confidential process data. Use the synthetic files in `examples/` or small anonymised samples.

## Releasing (maintainers)

1. Move the "Unreleased" notes in `CHANGELOG.md` under a new version heading and date.
2. Commit, then tag and push: `git tag v1.0.1 && git push origin v1.0.1`.
3. The **Release** workflow creates the GitHub Release with the single-file HTML and a zip attached.
