# catalog-views Specification

## Purpose
A view packages the anchors one unit of work needs (a product, a practice, an organization or an engagement) over a systems catalog, and routes an agent to the smallest set of files that answers a question.

## Requirements

### Requirement: A view is a folder of units
A view SHALL hold one folder per unit, each with a README of at most 400 words saying what the unit is, any guidance on where to start, and one line per system it uses, plus one anchor file per system named after that system's catalog page. The framework SHALL NOT fix what kind of thing a unit is.

#### Scenario: Unit README grows too long
- **WHEN** a unit README exceeds 400 words
- **THEN** the check reports it and asks for detail to move into the unit's system files

### Requirement: Anchors are three lines
An anchor SHALL be a level-two heading with a stable lowercase id, a `URL:` line and a `Purpose:` line saying what it is and when to use it, with a caveat only when something is untested, limited or about to change. An anchor SHALL NOT carry a "last checked" date; version control records when it changed.

#### Scenario: Anchor without a purpose
- **WHEN** an anchor has a URL but no `Purpose:` line
- **THEN** the check reports the anchor id and file

### Requirement: Views link to the catalog, never restate it
A unit's system file SHALL link to that system's catalog page for connection steps and SHALL hold only anchors and tips specific to the unit. Every system file in a view SHALL have a matching catalog page.

#### Scenario: System file with no catalog page
- **WHEN** a unit has `<prefix>-dashboards.md` but the catalog has no page of that name
- **THEN** the check fails and names both

### Requirement: Shared anchors are identical copies
An anchor that applies to several units SHALL appear in each unit's file with a `Shared by:` line listing all of them, and every copy SHALL be identical. An anchor that applies to every unit SHALL live once in the view's shared folder instead.

#### Scenario: Copies drift
- **WHEN** one copy of a shared anchor changes and another does not
- **THEN** the check fails and names both files

### Requirement: Routing in AGENTS.md
A view's `AGENTS.md` SHALL list its units and their other names, and SHALL give a "where to look" table that orders files from most to least specific and tells the agent to stop once it has the answer. It SHALL say how to resolve a name shared by more than one unit.

#### Scenario: Ambiguous unit name
- **WHEN** a question uses a name two units share
- **THEN** the agent says which unit it used, as `AGENTS.md` instructs

### Requirement: Catalog in the same or a sibling checkout
A view SHALL either sit beside its catalog in one checkout or name its catalog checkout in `AGENTS.md` and expect it as a sibling folder. A view SHALL NOT vendor or submodule its catalog. When the catalog checkout is missing, the agent SHALL ask once where it is and keep the answer in the person's own settings.

#### Scenario: Catalog checkout not found
- **WHEN** an agent working in a view cannot find the named catalog
- **THEN** it asks the person once for the path and does not write that path into the view
