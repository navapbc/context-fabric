# Shared rules

Rules more than one skill applies. Skills link here instead of restating them.

## Where new things live

Use an explicit destination first, then an existing checkout that fits. A new catalog or view starts as a copy of the framework's `template/` folder in a repository the person chooses. Creating a repository or a remote is the person's decision, never a skill's. Never overwrite or rename an existing file or folder to make room.

Split a catalog and its views into separate checkouts only when different people maintain them. Otherwise keep `systems/`, `units/` and `shared/` in one checkout.

## Sources and gaps

Draft only from sources the person can open: their documents, wikis, repositories and the live systems. An inaccessible source is a gap, never something to invent. Record it on the anchor or interface it affects as one line, `- Status: unverified: <what is missing>`, and say in the pull request which checks ran and which did not.

## What never goes in a checkout

Credentials, secret-manager references, tokens, personal paths, names of people (write roles), personal data, real customer data, observed metric values, and anything an assistant produced as output; the checkout's `docs/rules.md` is the full reference. Never ask for, accept or print a secret value.

## The check

`python3 scripts/check.py` in the checkout. Exit 0 is clean, 1 lists problems, 2 means it could not run (for example the sibling catalog is missing), which is not a pass. Without local execution, say the change is unchecked.

## Starting from the template

Copy `template/`, then: set `prefix` in `scripts/check.toml`; rename the `example-*` files and `example.invalid` hosts to the new prefix and real hosts; replace every `<...>` placeholder in `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `docs/` and `.github/CODEOWNERS`; and rename or remove `units/example-unit`. The check does not catch leftover placeholders, so search for `<` before the first pull request.

## Changes

Make every change on a new branch from the checkout's default branch, apart from any other task's work, and open a pull request following the checkout's `CONTRIBUTING.md`. The person reviews the diff before merging.

When anchors need a catalog page that is not merged yet: in a checkout that holds both, add the page and the anchors in one change; across checkouts, merge the catalog change first. Never stack one task's branch on another's.
