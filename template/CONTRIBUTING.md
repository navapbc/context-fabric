# Contributing

Most changes are a few lines: a new link, a corrected one or an updated caveat. Formats and rules are in [docs/rules.md](docs/rules.md).

## How to make a change

1. Make a branch off `main`.
2. Edit the Markdown file. See [Adding a link](#adding-a-link) or [Adding a system](#adding-a-system).
3. Run `python3 scripts/check.py` (Python 3.11 or newer). See [Running the checks](#running-the-checks).
4. Open a pull request and fill in the template.
5. Get a review if the change needs one. See [Who reviews a change](#who-reviews-a-change).
6. Merge once the checks pass and any review is done.

An AI assistant can do these steps for you, except the review decision. You stay accountable: read the diff before you merge.

## Adding a link

1. Check it belongs here: see [What belongs here](README.md#what-belongs-here). The check refuses hosts no system page names.
2. Add an anchor to the unit's file for that system, or to `shared/` if every unit uses it. The format is in [Anchors](docs/rules.md#anchors).
3. If another unit already has the same anchor, copy it exactly and add `- Shared by:` to both. See [Sharing](docs/rules.md#sharing).
4. Add a caveat only when something is untested, limited or about to change.

## Adding a system

1. Check it belongs here: see [What belongs here](README.md#what-belongs-here).
2. Add `systems/<prefix>-<system>.md` in the [system page format](docs/rules.md#system-pages), interfaces in order of preference.
3. If a unit needs links into it, add them in the same pull request.

## Running the checks

- **Always:** `python3 scripts/check.py`. For a view whose catalog is another repository, it finds the one named in `scripts/check.toml` beside this one, or pass `--catalog <path>`.
- **Only if you changed `scripts/check.py`:** `python3 -m unittest discover -s tests`.
- **Only if you changed `AGENTS.md`, the folder structure or a lot of wording:** ask an assistant the questions in [docs/test-questions.md](docs/test-questions.md) and say in the pull request how it did.

To run the check and a secret scan on every commit, install [pre-commit](https://pre-commit.com) and run `pre-commit install` once in this folder.

## Who reviews a change

You may merge your own change without review when it only adds or corrects anchors in a unit you maintain, the checks pass, and you read the full diff.

Ask a maintainer (see `.github/CODEOWNERS`) to review when the change adds a system page, changes `AGENTS.md`, `README.md`, `docs/rules.md` or the check, moves files, or touches a unit you don't maintain.
