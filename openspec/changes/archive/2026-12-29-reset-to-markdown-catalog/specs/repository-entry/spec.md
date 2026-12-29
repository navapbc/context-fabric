## ADDED Requirements

### Requirement: Community and lifecycle documents have one home
The repository SHALL keep community files in GitHub-supported `.github/` locations and lifecycle guidance (the framework changelog and the migration guide) under `docs/`, each in one canonical tracked location that repository links and agent routing resolve to.

#### Scenario: Lifecycle document lookup
- **WHEN** a reader follows a repository link to the framework changelog or the migration guide
- **THEN** the link resolves under `docs/` and no root duplicate exists

### Requirement: Reader-first opening for the catalog model
The repository README SHALL explain the catalog, view and personal setup model, link the fictional example, and offer one task through `START-HERE.md` before extended positioning or the repository map. It SHALL identify the framework as pre-release and SHALL NOT present a change the check has not passed as checked.

#### Scenario: First repository visit
- **WHEN** a first-time visitor reads the README opening in order
- **THEN** they meet the model, the fictional example and a link to start one task before positioning and the repository map

### Requirement: Entry surfaces keep distinct jobs
The repository SHALL keep separate entry surfaces for repository discovery in `README.md`, guided task startup in `START-HERE.md`, agent routing in `AGENTS.md`, and the machine-readable index in `llms.txt`. `START-HERE.md` SHALL own the complete copyable first-use prompt and SHALL lead with a decision table mapping each situation to the skill that starts it, named by path. No other entry surface SHALL repeat the prompt.

#### Scenario: Guided first use
- **WHEN** a reader follows the README's first-task link
- **THEN** `START-HERE.md` supplies the decision table, the complete prompt and links to the skills and the template

### Requirement: Users are pointed at skills and the template
User-facing entry documents SHALL direct users to skills and to the copyable template, and SHALL NOT link a framework maintenance script under `scripts/` by path.

#### Scenario: A user looks for how to start
- **WHEN** a user reads `START-HERE.md`
- **THEN** every route names a skill or the template, and no route names a framework maintenance script

## REMOVED Requirements

### Requirement: Supported repository document discovery
**Reason**: The correction-proposal guide it names is retired with the proposal script.
**Migration**: Replaced by "Community and lifecycle documents have one home".

### Requirement: Stable runtime roots
**Reason**: Schemas, templates, source documents, generated views and correction-proposal records no longer exist.
**Migration**: The template lives under `template/` and the example under `example/`; corrections are pull requests.

### Requirement: Reader-first repository opening
**Reason**: It describes the documents-to-views mechanism, which is retired.
**Migration**: Replaced by "Reader-first opening for the catalog model".

### Requirement: Distinct entry surfaces
**Reason**: It requires a tool-route document and bundle route that are retired.
**Migration**: Replaced by "Entry surfaces keep distinct jobs".

### Requirement: Distinct distribution guidance
**Reason**: The no-clone bundle is retired; a checkout of plain Markdown is the only route.
**Migration**: Clone or download the repository and copy `template/`.

### Requirement: Canonical operational guidance
**Reason**: The tool-route, context-maintenance and rehearsal documents it assigns are retired.
**Migration**: Conventions live in `docs/conventions.md`, maintenance commands and contributor checks in `.github/CONTRIBUTING.md`.

### Requirement: Users are pointed at skills, not scripts
**Reason**: It names the retired tool-route document as the home for setup guidance.
**Migration**: Replaced by "Users are pointed at skills and the template".
