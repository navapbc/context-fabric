<div align="center">

<img src="assets/brand/wordmark.png" alt="Context Fabric" width="560">

# Context Fabric

**Connected context that supports work across people, domains, and agents.**

[![CI](https://github.com/navapbc/context-fabric/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/navapbc/context-fabric/actions/workflows/check.yml)
[![License](https://img.shields.io/github/license/navapbc/context-fabric)](LICENSE)

</div>

Maintained by Jose Oyola-Sepulveda.

## Write down how your systems connect, once

Every new teammate, project and agent session starts by working out which
systems are involved, how to get access, and where the right page, board or
repository lives. Context Fabric writes that down once, in plain Markdown that
an AI agent reads directly. There is nothing to generate and nothing to
install.

It has three parts:

- A **catalog**: one page per system, saying how to request access, connect,
  sign in, check access and query it, with the preferred interface first.
- A **view**: one folder per unit (a product, practice, team or engagement)
  holding the links that unit needs, called anchors. A view points at the
  catalog for connection steps instead of repeating them, and can live beside
  the catalog or in its own repository.
- **Personal setup**: one line in your own assistant instructions and, where a
  system page calls for a token, an environment file named after that page.
  Nothing personal goes in a shared repository.

```text
org-systems/                    org-views/
  systems/                        AGENTS.md   (units, where to look, rules)
    org-tracker.md    ◀─────────  units/engineering/org-tracker.md
    org-wiki.md       ◀─────────  units/product/org-wiki.md
                                  shared/org-wiki.md
```

One small check, `scripts/check.py`, keeps it honest: links only to hosts the
catalog names, shared anchors that stay identical, and no secrets, personal
paths or names.

## Inspect the fictional example

[`example/`](example/) holds Harbor Line Consulting, a fictional firm: a
[catalog of 25 systems](example/harbor-systems/systems/) and a
[view](example/harbor-views/AGENTS.md) with two practices and one client
engagement. Read it on GitHub; it needs no installation. Every host ends in
`.invalid`.

## Start one task

Open [Start here](START-HERE.md) and copy its prompt, or start a catalog or
view by copying [`template/`](template/). Reading and drafting need nothing
installed. Running the check needs Python 3.11 or newer; a change you could not
check is a draft, not a checked change.

## Where it helps

- [For individuals](docs/marketing/use-cases.md#for-individuals): get oriented
  for one briefing, handoff or change.
- [For teams](docs/marketing/use-cases.md#for-teams): keep a unit's links and
  access steps current for recurring work.
- [For organizations](docs/marketing/use-cases.md#for-organizations): one
  catalog of systems, many views over it.

These are use cases, not required adoption stages.

## Repository map

| Path | What it holds |
|---|---|
| [`START-HERE.md`](START-HERE.md) | The decision table of skills and the complete first-use prompt |
| [`AGENTS.md`](AGENTS.md) | Thin routing for agents using or changing the repository |
| [`template/`](template/) | The skeleton to copy for a new catalog or view, including the check |
| [`example/`](example/) | The fictional Harbor Line catalog and view |
| [`.agents/skills/`](.agents/skills/) | The six skills, mirrored at `.claude/skills/` |
| [`docs/`](docs/) | Conventions, migration from 0.3 and product guidance |
| [`tests/`](tests/) | The repository's own tests (not needed to use Context Fabric) |
| [`openspec/`](openspec/) | Specification changes for framework development |

For the rules, read [conventions](docs/conventions.md). Upgrading from the YAML
document model? Read [migrating from 0.3](docs/migrating-from-0.3.md).
Framework contributors start with [Contributing](.github/CONTRIBUTING.md).
Tools can use [llms.txt](llms.txt) as a compact index.

## Status

Context Fabric is pre-release. Version 0.4 replaced the YAML document model of
0.3 with plain Markdown, after an adopter showed the simpler model kept
everything its people and agents used. Wider outreach is waiting on a trial run
by someone outside the maintainer team; see the
[experiments log](docs/experiments/README.md).

## How I built this

I developed Context Fabric over months of practical use and testing, with
teammates helping uncover problems outside my own workflow. It was vibe
coded: agents wrote large portions of the code, tests and docs under my
direction. I have no training or expertise in writing code and make no claims
about its security; security reviews are welcome. The
[development disclosure](docs/marketing/development-disclosure.md) has the full
account: my vision, the stack and AI tooling, and how we shared the work.

## Optional PR attribution

When Context Fabric informs a change, a project can add a small logo or text
footer to its PR, or turn attribution off. See
[PR attribution](docs/pr-attribution.md). Searchable attribution helps discover
examples of use; it is not usage analytics.

## License

Apache-2.0. See `LICENSE` and `NOTICE`. Shipped context examples are fictional;
the public maintainer credit identifies the project's steward. The planning and
research documents that produced the framework are not published here.
