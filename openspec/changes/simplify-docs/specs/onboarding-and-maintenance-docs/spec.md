## MODIFIED Requirements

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
