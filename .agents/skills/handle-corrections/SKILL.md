---
name: handle-corrections
description: Fix a wrong or moved link, step or fact in a Context Fabric catalog or view while working. Use when an anchor is broken, a page moved, an access step changed, or a person says something in a view is wrong.
license: Apache-2.0
compatibility: Needs git access to the checkout to propose a change. Reporting the problem needs no tools.
---

# Handle corrections

Fix as you go, but only with the person's agreement, and never inside the task's own work.

1. **Tell the person** what is wrong, where (file and anchor or section), and what you think is right, with the evidence you saw. If you could not verify the new value, say so.
2. **Ask** whether to correct it now. If they decline, carry on with the task and mention it again at the end.
3. **Correct it on a new branch** from the checkout's default branch, apart from any other work. Change only the anchor or section that is wrong. If you could not verify the new value, add `- Status: unverified: <what is missing>` to it. If the anchor is shared, change every copy listed in its `Shared by` line.
4. **Run the check** and fix what it reports.
5. **Open a pull request** following the checkout's `CONTRIBUTING.md`, saying what was wrong and how you know. A fix in a unit the person does not maintain, or on a catalog page, needs a maintainer's review.

If the person cannot change the checkout, draft the pull request text or an issue for its maintainers instead, and leave the files alone.

See [shared rules](../start-here/references/shared-rules.md).
