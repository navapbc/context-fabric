## ADDED Requirements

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

## MODIFIED Requirements

### Requirement: Entry surfaces keep distinct jobs
The repository SHALL keep separate entry surfaces for repository discovery in `README.md`, guided task startup in `START-HERE.md`, agent routing in `AGENTS.md`, and the machine-readable index in `llms.txt`. `START-HERE.md` SHALL own the complete copyable first-use prompt and SHALL lead with a decision table mapping each situation to the skill that starts it, named by path. No other entry surface SHALL repeat the prompt. `llms.txt` SHALL list only files an agent opens to use, start or change a catalog or view, or to contribute to the framework.

#### Scenario: Guided first use
- **WHEN** a reader follows the README's first-task link
- **THEN** `START-HERE.md` supplies the decision table, the complete prompt and links to the skills and the template

#### Scenario: An agent reads the index
- **WHEN** an agent reads `llms.txt`
- **THEN** every entry is a file on one of those paths, and the build history and disclosure are not listed

## REMOVED Requirements

### Requirement: One use-case guide
**Reason**: The guide repeated the model and the first-task link; its three short sections fit in the README.
**Migration**: See "Use cases live in the README".
