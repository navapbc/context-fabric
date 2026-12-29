# catalog-template Specification

## Purpose
The framework ships a copyable skeleton for a new catalog or view and a fictional example large enough to show how a catalog of many systems supports views on different axes.

## Requirements

### Requirement: Copyable skeleton
The framework SHALL ship a skeleton that a person copies into a new repository to start a catalog, a view, or both in one checkout. It SHALL include `README.md` with the admission rule first, `AGENTS.md`, a contributing guide with a review policy, a rules reference (`docs/rules.md`) for the page and anchor formats and what the check enforces, a pull request template, a session setup guide, test questions, the check and its tests, and secret-scanning pre-commit configuration. Copying it SHALL need no script, and the skeleton SHALL NOT carry one-time setup steps the person must delete.

#### Scenario: New catalog from the skeleton
- **WHEN** a person copies the skeleton, fills in the placeholders and adds one system page
- **THEN** the check passes on the copy

### Requirement: Fictional multi-system example
The framework SHALL ship a fully fictional example with one catalog of at least 20 systems spanning commercial tools and in-house APIs, using only reserved `.invalid` hosts, and at least three units on at least two axes (for example practices and a client engagement), with at least one shared anchor. The example SHALL pass the check and its test questions.

#### Scenario: Example kept honest
- **WHEN** the repository test suite runs
- **THEN** the check passes on the example and any real host or identity in it fails the suite

### Requirement: Migration from the document model
The framework SHALL document how each part of a `v0.3.0` Org, Bounded Context and Individual document maps to the new catalog pages, views and personal setup, and SHALL keep `v0.3.0` tagged as the last release of the document model.

#### Scenario: Adopter on the old model
- **WHEN** an adopter with Org and Bounded Context documents reads the migration guide
- **THEN** they can place every system, interface, anchor and machine binding in the new layout
