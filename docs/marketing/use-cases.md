# Use cases

Start with a real task and the context already available for it: a view to
use, systems to describe, or a unit's links to collect. Context Fabric can
support one person's work, a team's recurring questions or coordination across
an organization. These are useful scopes, not required adoption stages.

The [Start here guide](../../START-HERE.md) has the full first-use prompt. A
*catalog* is one page per system saying how to reach it; a *view* is one folder
per unit holding the links it needs. Reading and drafting need nothing
installed; running the check needs Python 3.11 or newer.

## For Individuals

Use a view to prepare a briefing, find the systems involved in a change, or get
oriented before a handoff. Your agent reads the view's `AGENTS.md`, opens the
unit that matches your task, and stops when it has the answer.

If no view exists yet, start one for yourself from the template with the
systems your task needs. Your paths and tokens stay in your own instructions and
environment files, never in the view. You do not need a team-wide rollout to
start. Look at the fictional [Harbor Line view](../../example/harbor-views/AGENTS.md)
for an example.

**[Start with your task](../../START-HERE.md).**

## For Teams

Use a view when onboarding, handoffs or incident work keep sending people hunting
for the same pages, boards and repositories. One folder per unit holds those
links; shared links are copied with a `Shared by` line so each unit reads in
one place.

Choose one recurring task and the links the team already trusts. Agree who
maintains each unit and how changes are reviewed. The check catches structure,
unknown hosts, drifted copies and leaked secrets; people judge whether a link is
still the right one. Anyone who finds a wrong link fixes it on a branch.

**[Start with your team's task](../../START-HERE.md).**

## For Organizations

Use one catalog of systems with many views over it. A platform or operations
team maintains how to reach each system; practices, products and engagements
maintain their own views. The catalog's admission rule decides which systems
belong, and the check stops a view linking anywhere else.

Start with the systems most people need in their first week. Split the catalog
and views into separate repositories only where different people maintain them.
Existing tools continue to provide permissions and access controls; Context
Fabric does not provide a hosted console or identity service.

**[Start with the shared task](../../START-HERE.md).**
