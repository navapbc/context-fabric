---
name: start-here
description: Find where to begin with Context Fabric. Use when someone wants to use, start or maintain a systems catalog or a view but does not know which skill applies. Asks at most three questions, then names one skill.
license: Apache-2.0
compatibility: Needs no tools; every step is conversation and reading.
---

# Start here

Context Fabric is plain Markdown in checkouts people copy from the framework's `template/` folder:

- a **catalog**: one page per system, saying how to request access, connect, sign in, check access and query;
- a **view**: one folder per unit (a product, practice, team or engagement) holding the links that unit needs, over a catalog in the same or a sibling checkout;
- **personal setup**: one line in the person's own instructions and, where a page calls for a token, an environment file named after that page. Nothing personal goes in a checkout.

Ask only what you need, at most three questions:

1. Do they already have a view or catalog checkout? If yes and they only want answers, read its `AGENTS.md` and follow it. No skill is needed.
2. Are they reading, or changing something?
3. If changing: systems (how to reach them), links for a unit, their own machine, or a wrong fact?

| Situation | Skill |
|---|---|
| Wants to see an example | none: read `example/harbor-views/AGENTS.md` in the framework checkout |
| Has a view and wants it to work from any session | [personal-setup](../personal-setup/SKILL.md) |
| Needs to record how to reach systems, or start a catalog | [describe-systems](../describe-systems/SKILL.md) |
| Needs a unit's links, or to start a view | [build-view](../build-view/SKILL.md) |
| Found a wrong or moved link or step | [handle-corrections](../handle-corrections/SKILL.md) |
| Wants to check, review or release changes | [keep-current](../keep-current/SKILL.md) |

Rules every skill follows are in [shared rules](references/shared-rules.md).
