## ADDED Requirements

### Requirement: Adoption explains copying the template and its limits
The entry guide SHALL state that the framework is public and can be cloned without organization membership before any clone instruction, SHALL explain that starting means copying `template/` with nothing to install, SHALL name the Python version the check needs, and SHALL keep adopter catalogs and views outside the framework checkout. A change made without running the check SHALL be described as unchecked.

#### Scenario: A reader without Python
- **WHEN** a reader drafts pages or anchors without running the check
- **THEN** the guide calls the result unchecked, not validated

### Requirement: The index resolves and evidence is honest
The repository SHALL provide an agent index whose local links resolve, a conventions guide grounded in the rules the check enforces, and an experiments log that distinguishes observed results, paper evaluations, unrun walkthroughs and the colleague rehearsal. Owner approval and a successful colleague rehearsal SHALL precede outreach.

#### Scenario: An agent follows the index
- **WHEN** an agent follows any local Markdown link in llms.txt
- **THEN** it reaches an existing repository file

#### Scenario: A required rehearsal has not run
- **WHEN** the colleague or a fresh-session walkthrough is unavailable
- **THEN** the log records not run and the required protocol rather than a pass

### Requirement: Maintainers can find the remaining maintenance commands
`.github/CONTRIBUTING.md` SHALL give the commands to run the test suite, the catalog check and OpenSpec validation, say that the template's check is copied into adopters' checkouts and owned there, and describe framework releases, OpenSpec upgrades and what CI runs. There SHALL be no separate maintenance-interface document.

#### Scenario: A maintainer looks up how to verify a change
- **WHEN** the maintainer reads the contributing guide
- **THEN** it names the exact commands CI runs, and running them locally gives the same result

## REMOVED Requirements

### Requirement: Adoption choices explain their prerequisites and limits
**Reason**: It describes templates, the no-clone bundle, Individual lookup and document validation, all retired.
**Migration**: Replaced by "Adoption explains copying the template and its limits".

### Requirement: Documentation is navigable and evidence is honest
**Reason**: It requires authoring guidance grounded in field contracts, which are retired.
**Migration**: Replaced by "The index resolves and evidence is honest".

### Requirement: Maintainers can find the checked operational interface
**Reason**: It requires explaining contract and generated-content ownership, which no longer exist.
**Migration**: Replaced by "Maintainers can find the remaining maintenance commands".
