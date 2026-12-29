# Start here

Tell your agent what you want to accomplish. Share this guide and any relevant
catalog, view, documents or source links, then copy this prompt:

> Help me use Context Fabric for [task]. Start with the context I already have
> and recommend the simplest useful next step. Reuse an existing catalog or view
> where it fits. If something new is needed, start from the template and guide
> me through only what this task needs. Use supported facts, name gaps, and tell
> me what the check did and did not verify.

For example: "Help me write down how our team gets access to the systems our
new hires need." Begin with the systems relevant to that work; you do not need
to describe the whole organization.

## Where to start

A **catalog** is one page per system saying how to reach it. A **view** is one
folder per unit holding the links that unit needs. A **skill** is a short
instruction file your agent follows.

Find your situation, then point your agent at the skill in the last column. If
nothing fits, take the first row; it needs nothing. Still unsure? Use
[`.agents/skills/start-here/SKILL.md`](.agents/skills/start-here/SKILL.md); it
asks a few questions and names the next skill.

| I want to… | I bring | I get | Start at |
|---|---|---|---|
| See an example | nothing | a read of the fictional example | the [Harbor Line view](example/harbor-views/AGENTS.md) and its [catalog](example/harbor-systems/AGENTS.md) |
| Use a view someone gave me | a view | answers from it, no setup | the view's own `AGENTS.md` |
| Make a view work from any session | a view | one line in my own instructions, and token files only where needed | [`.agents/skills/personal-setup/SKILL.md`](.agents/skills/personal-setup/SKILL.md) |
| Write down how to reach our systems | sources (access pages, runbooks, docs) | catalog pages | [`.agents/skills/describe-systems/SKILL.md`](.agents/skills/describe-systems/SKILL.md) |
| Collect the links a product, practice or team needs | a catalog | a view | [`.agents/skills/build-view/SKILL.md`](.agents/skills/build-view/SKILL.md) |
| Fix a wrong or moved link | a view | a small pull request | [`.agents/skills/handle-corrections/SKILL.md`](.agents/skills/handle-corrections/SKILL.md) |
| Keep it current | a catalog or view | a checked change, review and periodic sweep | [`.agents/skills/keep-current/SKILL.md`](.agents/skills/keep-current/SKILL.md) |

## Skills need no installation

A skill is a folder with a `SKILL.md`. Point your agent at it in a copy of this
repository and follow it; nothing is installed. A new catalog or view starts as
a copy of [`template/`](template/), which carries its own check. This
repository is public: anyone can clone or download it without an organization
account.

The check, `python3 scripts/check.py` in your checkout, needs Python 3.11 or
newer. Without it your agent can still read and draft, but the result is
unchecked and must be called that.

Private sources keep their existing access rules. An inaccessible source is a
gap, not permission to invent its contents. Credentials, secret-manager
references and personal paths never go in a catalog or view; see
[conventions](docs/conventions.md).

## For the assisting agent

Using an existing catalog or view: follow its own `AGENTS.md`. Starting or
changing one: read the skill for the task and the shared rules it links. Keep
new checkouts outside this framework repository, in a location the person
chooses.
