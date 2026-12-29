## Purpose
Six short skills let an agent create, use and maintain a catalog and its views without installing anything, each owning one job.

## ADDED Requirements

### Requirement: Six skills, one job each
The framework SHALL ship exactly six skills: start here (route a person by situation), describe systems (add or update catalog pages), build a view (create units and anchors over a catalog), personal setup (the one instruction line and environment files), handle corrections (fix as you go on a separate branch), and keep it current (run the check, test questions and release steps). Each SHALL be a folder with a `SKILL.md` that works when read from a checkout, with no installation.

#### Scenario: Unknown starting point
- **WHEN** a person does not know which skill to use
- **THEN** start here asks at most three questions and names one skill

### Requirement: Inaccessible sources are gaps
A skill that drafts pages or anchors from sources SHALL record an inaccessible source as a gap and SHALL NOT invent its contents. It SHALL report which checks ran and which did not.

#### Scenario: Private wiki unreachable
- **WHEN** describe systems cannot open a linked wiki page
- **THEN** the draft names the page as unverified and the agent says so

### Requirement: Fix as you go
When an agent finds a wrong or moved link while using a view, it SHALL tell the person and, only with their agreement, correct it on a new branch apart from the task's own work, following the contribution rules.

#### Scenario: Moved dashboard
- **WHEN** an anchor's dashboard has moved and the person agrees to fix it
- **THEN** the agent edits the anchor on its own branch, runs the check and opens a pull request
