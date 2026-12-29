# Contributing

Changes should be small and quick. Most are a few lines: a new link, a corrected one or an updated caveat.

## How to make a change

1. Make a branch off `main`.
2. Edit the Markdown file. To add something new, see [Adding a link](#adding-a-link) or [Adding a system](#adding-a-system).
3. Run the checks. See [Running the checks](#running-the-checks).
4. Open a pull request and fill in the template.
5. Get a review if the change needs one. See [Who reviews a change](#who-reviews-a-change).
6. Merge it once the checks pass and any review is done.

An AI assistant can do these steps for you, except the review decision. You stay accountable: read the diff before you merge.

## Adding a link

An anchor is three lines in a unit's (or `shared/`) file for that system:

```
## <anchor-id>
- URL: https://...
- Purpose: what it is and when to use it. Caveat: ... (only if needed)
```

- **Check that it belongs here.** See [What belongs here](README.md#what-belongs-here). The check refuses hosts no system page names.
- **Put it in the right file.** Use `shared/` only when it applies to every unit. Otherwise add it to that system's file in each unit it applies to.
- **Mark shared anchors.** When the same anchor is in more than one unit, add `- Shared by: <unit>, <unit>` listing them all, and keep the copies identical; the check compares them. When most units share it, move it to `shared/`.
- **Use the web address,** even when people reach the system another way. It usually contains the ID they need.
- **Add a caveat only when something is untested, limited or about to change.** Don't add "last checked" dates; version control records when each line changed.

## Adding a system

Add `systems/<prefix>-<system>.md`. Say what the system is for, then list its interfaces, preferred first (for example MCP, command line, API, then browser). For each, give:

```
## <Interface name>
- Base URL: https://...
- Auth: the sign-in method, by name
- Request access: how
- Check access: a command or page that proves it works
- Query hints: what people get wrong
```

Add `- Other hosts: a.example, b.example` when links into the system use more than one host. A system admitted because the organization directs people to use it says where that direction comes from.

## Running the checks

- **Always:** `python3 scripts/check.py` (Python 3.11 or newer). For a view whose catalog is another checkout, it finds the sibling named in `scripts/check.toml`, or pass `--catalog <path>`.
- **Only if you changed `scripts/check.py`:** `python3 -m unittest discover -s tests`.
- **Only if you changed `AGENTS.md`, the folder structure or a lot of wording:** ask an assistant the questions in [docs/test-questions.md](docs/test-questions.md) and say in the pull request how it did.

To run the check and a secret scan on every commit, install [pre-commit](https://pre-commit.com) and run `pre-commit install` once in this folder.

## Who reviews a change

You may merge your own change without review when it only adds or corrects anchors in a unit you maintain, the checks pass, and you read the full diff.

Ask a maintainer (see `.github/CODEOWNERS`) to review when the change adds a system page, changes `AGENTS.md`, `README.md` or the check, moves files, or touches a unit you don't maintain.
