# onboarding-and-maintenance-docs Specification

## Purpose
Explain how to adopt the framework by copying the template, with its prerequisites and limits stated honestly; keep the documentation navigable and its evidence labeled as observed or not run; and give maintainers the exact commands that verify a change.

## Requirements

### Requirement: Adoption explains copying the template and its limits
The entry guide SHALL state that the framework is public and can be cloned without organization membership before any clone instruction, SHALL explain that starting means copying `template/` with nothing to install, SHALL name the Python version the check needs, and SHALL keep adopter catalogs and views outside the framework checkout. A change made without running the check SHALL be described as unchecked.

#### Scenario: A reader without Python
- **WHEN** a reader drafts pages or anchors without running the check
- **THEN** the guide calls the result unchecked, not validated

### Requirement: The index resolves and evidence is honest
The repository SHALL provide an agent index whose local links resolve, a single rules reference at `template/docs/rules.md` grounded in the rules the check enforces, and an experiments log at `docs/experiments.md` that distinguishes observed results, unrun walkthroughs and the colleague rehearsal for the current model and points to the `v0.3.0` tag for earlier records. Owner approval and a successful colleague rehearsal SHALL precede outreach.

#### Scenario: An agent follows the index
- **WHEN** an agent follows any local Markdown link in llms.txt
- **THEN** it reaches an existing repository file

#### Scenario: A required rehearsal has not run
- **WHEN** the colleague or a fresh-session walkthrough is unavailable
- **THEN** the log records not run and the required protocol rather than a pass

#### Scenario: A rule is explained once
- **WHEN** a reader looks up the anchor format or what the check enforces
- **THEN** `template/docs/rules.md` has it, and other framework and template pages link there instead of restating it

### Requirement: Maintainers can find the remaining maintenance commands
`.github/CONTRIBUTING.md` SHALL give the commands to run the test suite, the catalog check and OpenSpec validation, say that the template's check is copied into adopters' checkouts and owned there, and describe framework releases, OpenSpec upgrades and what CI runs. There SHALL be no separate maintenance-interface document.

#### Scenario: A maintainer looks up how to verify a change
- **WHEN** the maintainer reads the contributing guide
- **THEN** it names the exact commands CI runs, and running them locally gives the same result
