# repository-entry Specification

## Purpose
Keep repository discovery concise and dependable: each entry document has one job and routes readers to the skills, the template and the example.

## Requirements

### Requirement: Shared local planning ignores
The tracked ignore rules SHALL ignore root-local `.ce/` and `.compound-engineering/` directories without depending on a contributor's private Git excludes.

#### Scenario: Fresh checkout local state
- **WHEN** both local planning directories are created in a checkout with no repository-specific local exclude file
- **THEN** Git reports both directories as ignored by the tracked `.gitignore`

### Requirement: Pull request template
The repository SHALL provide a pull request template at `.github/pull_request_template.md` that asks for a summary, the OpenSpec change or the reason it is exempt, and verification evidence, and SHALL NOT require a tracker ticket. `.github/CONTRIBUTING.md` SHALL direct contributors to write pull request bodies to that template, including when the body is composed outside the GitHub web form. `AGENTS.md` SHALL route an agent that opens a pull request to the template without exceeding its hand-written line limit.

#### Scenario: Template lookup
- **WHEN** a contributor or GitHub looks for the pull request template
- **THEN** it exists at `.github/pull_request_template.md` and no other tracked copy exists

#### Scenario: Body composed outside the web form
- **WHEN** an agent or contributor opens a pull request from the command line with a body they write
- **THEN** `.github/CONTRIBUTING.md` and `AGENTS.md` have told them to use the template's sections for that body

#### Scenario: Optional attribution
- **WHEN** a pull request body that follows the template also carries the optional Context Fabric attribution footer
- **THEN** the template does not conflict with or duplicate the footer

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
The repository SHALL keep separate entry surfaces for repository discovery in `README.md`, guided task startup in `START-HERE.md`, agent routing in `AGENTS.md`, and the machine-readable index in `llms.txt`. `START-HERE.md` SHALL own the complete copyable first-use prompt and SHALL lead with a decision table mapping each situation to the skill that starts it, named by path. No other entry surface SHALL repeat the prompt. `llms.txt` SHALL list only files an agent opens to use, start or change a catalog or view, or to contribute to the framework.

#### Scenario: Guided first use
- **WHEN** a reader follows the README's first-task link
- **THEN** `START-HERE.md` supplies the decision table, the complete prompt and links to the skills and the template

#### Scenario: An agent reads the index
- **WHEN** an agent reads `llms.txt`
- **THEN** every entry is a file on one of those paths, and the build history and disclosure are not listed

### Requirement: Users are pointed at skills and the template
User-facing entry documents SHALL direct users to skills and to the copyable template, and SHALL NOT link a framework maintenance script under `scripts/` by path.

#### Scenario: A user looks for how to start
- **WHEN** a user reads `START-HERE.md`
- **THEN** every route names a skill or the template, and no route names a framework maintenance script

### Requirement: Use cases live in the README
The README SHALL describe how individuals, teams and organizations can use Context Fabric in one section, after the model, the example and the first task. The repository SHALL NOT keep a separate use-case or audience page.

#### Scenario: A reader looks for team guidance
- **WHEN** a reader wants to know how a team would use Context Fabric
- **THEN** the README answers it, and no other page repeats it

### Requirement: Framework documents sit directly in docs
Tracked framework documents under `docs/` SHALL sit directly in `docs/`, with no tracked subfolders. Git-ignored local folders such as `docs/plans/` are exempt.

#### Scenario: A contributor adds a document
- **WHEN** a contributor adds a framework document
- **THEN** it goes in `docs/` itself, not in a new subfolder
