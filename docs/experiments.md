# Experiments

What was tried with the current model, what was observed, and what has not run yet. Keep each entry short: what was tried, what happened, and what the repository does now. Records from version 0.3 and earlier are in the [`v0.3.0` tag](https://github.com/navapbc/context-fabric/tree/v0.3.0/docs/experiments).

## Reset to a Markdown catalog (2026-12-29)

An adopter rebuilt its context from YAML documents into plain Markdown: one page per system, one folder per product with an anchor file per system, a 400-word README limit, identical copies for shared anchors, and one standard-library check. It kept every behavior its people and agents used in about 3,000 lines, against the framework's 52,000. Version 0.4 adopted that model. The reasoning and the rejected alternatives are in the archived OpenSpec change `reset-to-markdown-catalog`.

Fresh agent sessions with no prior context then tested the new model:

- **Routing (observed).** Ten test questions over the fictional example, six in the view and four in the catalog, all reached the right file, including an ambiguous unit name and a refusal to look up a secret. One gap: the logs page did not say it was internal-only, so the network step was found only by search. The page was fixed.
- **Skills (observed).** describe-systems, build-view, handle-corrections and keep-current were followed end to end on a copy of the template, each reaching a clean check. The walkthrough found missing instructions for anchors that need an unmerged catalog page, the form of `Status: unverified`, tokens in check-access commands, and renaming the template's example files. All were added. The check still does not flag leftover `<...>` placeholders.

## Repository tests replaced the shell harness (2026-12-29)

About 4,300 lines of shell tests, a container gate and a finding-code registry were replaced by one Python test file, the check's own tests, a gitleaks scan and OpenSpec validation. Each planted problem (a broken link, an email address, a personal path) failed the new tests before they were trusted.

## Colleague rehearsal (not run)

No colleague result, elapsed time or adoption is claimed. Outreach waits on this rehearsal and on owner approval.

Protocol: a colleague outside the maintainer team, with only this repository's URL, copies `template/`, adds three system pages and one unit for their own work, runs the check, and asks the test questions in a fresh session. Record what they needed help with and how long it took.

## Open question

**Skills tied to a unit.** Could a unit name the skills that fit its workflows without Context Fabric becoming a skills catalog? The standing rule is that skills are not anchors. Record findings here.
