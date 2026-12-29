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
repository lives. Context Fabric writes that down once, in plain Markdown an
AI agent reads directly, so the next person or session starts from the answer.
There is nothing to generate and nothing to install.

It has three parts:

- A **catalog**: one page per system, saying how to request access, connect,
  sign in, check access and query it.
- A **view**: one folder per unit (a product, practice, team or engagement)
  holding the links that unit needs. A view points at the catalog for
  connection steps instead of repeating them.
- **Personal setup**: one line in your own assistant instructions, and an
  environment file for any system that needs a token. Nothing personal goes in
  a shared repository.

```text
org-systems/                    org-views/
  systems/                        AGENTS.md   (units, where to look, rules)
    org-tracker.md    ◀─────────  units/engineering/org-tracker.md
    org-wiki.md       ◀─────────  units/product/org-wiki.md
                                  shared/org-wiki.md
```

One small check, `scripts/check.py`, catches mistakes before they are
committed: links to hosts the catalog does not name, shared links that have
drifted apart, and secrets, personal paths or names. The
[rules](template/docs/rules.md) list everything it enforces.

## Try the fictional example

[`example/`](example/) holds Harbor Line Consulting, a fictional firm: a
[catalog of 25 systems](example/harbor-systems/systems/) and a
[view](example/harbor-views/AGENTS.md) with two practices and one client
engagement. Every host ends in `.invalid`.

Read it on GitHub, or start an agent session in `example/harbor-views` and ask
"where is the delivery playbook?". The answer key is in its
`docs/test-questions.md`; don't show it to the agent.

## Start one task

Open [Start here](START-HERE.md) and copy its prompt, or start a catalog or
view by copying [`template/`](template/). Reading and drafting need nothing
installed. Running the check needs Python 3.11 or newer; a change you could not
check is a draft, not a checked change.

## Who it helps

- **One person.** Use a view to prepare a briefing, find the systems behind a
  change or get oriented before a handoff. If no view exists, start one from
  the template with only the systems your task needs.
- **A team.** When onboarding, handoffs or incidents keep sending people
  hunting for the same pages, keep those links in one unit. Agree who maintains
  it; anyone who finds a wrong link fixes it on a branch.
- **An organization.** Keep one catalog of systems with many views over it. A
  platform team maintains how to reach each system; products, practices and
  engagements maintain their own views. Existing tools still control access.

## Repository map

| Path | What it holds |
|---|---|
| [`START-HERE.md`](START-HERE.md) | The decision table of skills and the first-use prompt |
| [`template/`](template/) | The skeleton to copy for a new catalog or view, with its [rules](template/docs/rules.md) and check |
| [`example/`](example/) | The fictional Harbor Line catalog and view |
| [`.agents/skills/`](.agents/skills/) | The six skills, mirrored at `.claude/skills/` |
| [`docs/`](docs/) | [Migrating from 0.3](docs/migrating-from-0.3.md), [PR attribution](docs/pr-attribution.md), [experiments](docs/experiments.md), [how it was built](docs/how-it-was-built.md) and the [changelog](docs/CHANGELOG.md) |
| [`AGENTS.md`](AGENTS.md), [`llms.txt`](llms.txt) | Routing and an index for agents |
| [`tests/`](tests/), [`openspec/`](openspec/) | The repository's own tests and specifications; contributors start at [Contributing](.github/CONTRIBUTING.md) |

## Status

Context Fabric is pre-release. Version 0.4 replaced the YAML document model of
0.3 with plain Markdown, after an adopter showed the simpler model kept
everything its people and agents used. Wider outreach waits on a trial run by
someone outside the maintainer team; see [experiments](docs/experiments.md).

## How it was built

Agents wrote large portions of the code, tests and docs under my direction. I
have no training or expertise in writing code and make no claims about its
security; security reviews are welcome. [How it was built](docs/how-it-was-built.md)
has the full account.

## License

Apache-2.0. See `LICENSE` and `NOTICE`.
