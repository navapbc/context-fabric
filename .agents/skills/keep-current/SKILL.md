---
name: keep-current
description: Check, review and keep a Context Fabric catalog or view current. Use before merging a change, when reviewing someone else's pull request, on a periodic sweep for stale links, or when copying improvements from a newer framework template.
license: Apache-2.0
compatibility: Needs Python 3.11 or newer in the checkout. Link sweeps need the person's own access to the systems.
---

# Keep it current

## Before merging any change

1. Run `python3 scripts/check.py`. For a view with a separate catalog, the catalog checkout must be beside it, or pass `--catalog <path>`. Exit 2 is not a pass: say which checks did not run.
2. If `scripts/check.py` changed, run `python3 -m unittest discover -s tests`.
3. If `AGENTS.md`, the folder structure or a lot of wording changed, ask the questions in `docs/test-questions.md` in a fresh session and report how it did.
4. Read the whole diff for anything [shared rules](../start-here/references/shared-rules.md) keeps out of a checkout, which the check cannot always catch.

## Reviewing a pull request

Apply the checkout's `CONTRIBUTING.md` review policy. Ask for a maintainer when a system page, `AGENTS.md`, `README.md` or the check changes.

## Periodic sweep

With the person's access, open each anchor in a unit they maintain. Fix moved links with [handle-corrections](../handle-corrections/SKILL.md); mark what you cannot open `Status: unverified` rather than deleting it. Never record what a page contained.

## Newer template

The checkout owns its copy of `scripts/check.py`. To take a newer version, compare it with the framework's `template/scripts/check.py`, copy the changes the person wants, keep `scripts/check.toml` settings, and run the tests and the check.
