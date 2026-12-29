---
name: build-view
description: Create or update a Context Fabric view, the per-unit links (pages, boards, repositories, dashboards) a product, practice, team or engagement needs, over a systems catalog. Use when adding a unit, adding or changing anchors, or sharing an anchor between units. For how to reach a system use describe-systems.
license: Apache-2.0
compatibility: Reading and drafting need no tools. Checking needs Python 3.11 or newer, the view checkout and its catalog.
---

# Build a view

A view is one folder per unit under `units/` (the folder name is set in `scripts/check.toml`), plus `shared/` for links every unit uses. It links to a catalog for connection steps and never repeats them.

## Before writing

1. Find the view checkout, or offer to start one from the framework's `template/` folder and finish the template steps in the [shared rules](../start-here/references/shared-rules.md#starting-from-the-template). If its catalog is a separate checkout, set `catalog` in `scripts/check.toml` to that folder's name and make sure it is cloned beside the view.
2. Every system a unit uses needs a catalog page. If one is missing, use [describe-systems](../describe-systems/SKILL.md) first, and follow the shared rules on unmerged catalog pages.

## Adding a unit

1. Create `units/<unit>/README.md`, at most 400 words: what the unit is and is not, where to start, and one line per system file. Name owners by role, and point at the roster anchor if the view has one.
2. Add a row for it in the units table in `AGENTS.md`, with the other names people use. If a name could mean two units, say so under the table.
3. Add one file per system, named after its catalog page: `units/<unit>/<prefix>-<system>.md`, starting with a line that says where its catalog page is.

## Adding an anchor

```
## <anchor-id>
- URL: https://...
- Purpose: what it is and when to use it. Caveat: ... (only if needed)
```

- The ID is lowercase and stable; never reuse one for something else.
- Use the web address, even for systems people reach another way.
- Start repository purposes with a role: primary, supporting or archived.
- No "last checked" dates; version control records changes.

## Sharing an anchor

When two or more units use the same anchor, put an identical copy in each unit's file with `- Shared by: <unit>, <unit>` listing all of them, in the same order in every copy (the check compares copies character for character). When most units use it, move it once to `shared/<prefix>-<system>.md` with no `Shared by` line.

## Finish

Run the check (it compares shared copies and refuses hosts no catalog page names). If `AGENTS.md` or the folder structure changed, ask the questions in `docs/test-questions.md` in a fresh session and report how it did. Then open a pull request as [shared rules](../start-here/references/shared-rules.md) say.
