# harbor-views

Harbor Line Consulting's view: the pages, boards and repositories each unit needs, packaged over the [harbor-systems](../harbor-systems/README.md) catalog. Harbor Line and Meridian Health Agency are fictional, and every host ends in `.invalid`.

The units sit on two axes on purpose. Two are **practices** (Engineering and Product) and one is a client **engagement** (Meridian claims intake). A unit is just a folder; the framework does not decide what kind of thing it is.

## What belongs here

**One rule comes first: a link goes here only if it points into a system the harbor-systems catalog admits.** The check refuses any other host. Meridian's own systems belong in Meridian's catalog and views.

Roles, not names. Never include credentials, secret-manager references, personal paths, real claims data, observed metric values, or anything an assistant produced as output.

## What is here

| Folder or file | What it holds |
|---|---|
| [AGENTS.md](AGENTS.md) | What an assistant reads first: units, where to look, rules |
| [units/](units/) | One folder per unit: a README and one file of anchors per system |
| [shared/](shared/) | Anchors every unit uses |
| [docs/test-questions.md](docs/test-questions.md) | Questions that check an assistant finds the right anchor |
| `scripts/check.toml` | Settings for the check, including the sibling catalog's name |

## Using it

Clone `harbor-systems` and `harbor-views` side by side. In your personal instructions, add one line pointing at this repository's `AGENTS.md`; see the template's [session setup](../../template/docs/session-setup.md).

Run the check from the framework checkout: `python3 template/scripts/check.py --root example/harbor-views`. It finds `harbor-systems` beside this folder.
