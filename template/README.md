# <checkout name>

These notes help AI assistants and people find the right page, dashboard or repository for <organization or team>, and explain how to get access. Each saved link is an "anchor": the link, plus a short note on when to use it.

## What belongs here

**One rule comes first: a system, or a link into it, goes here only if <organization> manages the system or directs its people to use it for <organization> work.**

- **<Organization> manages it:** tools it buys and runs for its people.
- **<Organization> directs people to use it:** say on the system's page where that direction comes from.
- **Neither (keep it out):** someone's personal tools, another organization's own systems, and tools one team tried without the organization adopting them.

In practice:

- **Yes:** links and IDs for pages, projects, dashboards and resources; how to request access and check it; query hints; short descriptions of units and their repositories; roles (for example "the product owner").
- **Roles, not names:** write the role and link the roster page.

Never include credentials or anything that unlocks them (including secret-manager references), personal data or paths, real customer data, observed metric values, or anything an assistant produced as output. Your own setup stays on your machine; see [session setup](docs/session-setup.md).

## What is here

| Folder or file | What it holds |
|---|---|
| [AGENTS.md](AGENTS.md) | What your assistant reads first: units, where to look, rules |
| [systems/](systems/) | One page per system: how to request access, connect, sign in, check access and query |
| [units/](units/) | One folder per unit (a product, practice, team or engagement): a short README and one file of anchors per system |
| [shared/](shared/) | Anchors every unit uses, one file per system |
| [docs/session-setup.md](docs/session-setup.md) | How to use these notes from your assistant |
| [docs/test-questions.md](docs/test-questions.md) | Questions that check an assistant finds and uses these notes |
| [scripts/check.py](scripts/check.py) | The check to run before you commit (settings in `scripts/check.toml`) |

A checkout can hold only `systems/` (a catalog), only `units/` and `shared/` (a view over a catalog in a sibling checkout), or both.

## Starting from this template

1. Set `prefix` in `scripts/check.toml`.
2. Rename the `example-*` files and the `example.invalid` hosts.
3. Replace every `<...>` placeholder, including in `.github/CODEOWNERS`; the check does not catch leftovers.
4. Rename or remove `units/example-unit`, and update the units table in `AGENTS.md`.
5. Run `python3 scripts/check.py`.

Delete this section once done.

## Using it

1. Clone this repository once, next to your other checkouts.
2. Follow [session setup](docs/session-setup.md). There is nothing to install.

Some files say when a link or step is untested. If you find one that is wrong, fix it by following [CONTRIBUTING.md](CONTRIBUTING.md).
