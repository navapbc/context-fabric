## MODIFIED Requirements

### Requirement: Copyable skeleton
The framework SHALL ship a skeleton that a person copies into a new repository to start a catalog, a view, or both in one checkout. It SHALL include `README.md` with the admission rule first, `AGENTS.md`, a contributing guide with a review policy, a rules reference (`docs/rules.md`) for the page and anchor formats and what the check enforces, a pull request template, a session setup guide, test questions, the check and its tests, and secret-scanning pre-commit configuration. Copying it SHALL need no script, and the skeleton SHALL NOT carry one-time setup steps the person must delete.

#### Scenario: New catalog from the skeleton
- **WHEN** a person copies the skeleton, fills in the placeholders and adds one system page
- **THEN** the check passes on the copy
