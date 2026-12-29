## MODIFIED Requirements

### Requirement: One immutable local gate
The full runner SHALL discover every tests/*.test.sh, preserve working tree and index bytes, close the registry against observed findings, and then run shellcheck at warning and style severity, the catalog check on the template and the example, the check's own unit tests, check-skills, scan-skills and openspec validate --all --strict. Selected-test runs SHALL remain focused. Failures SHALL take precedence over environment errors, then named skipped stages, then success. Missing optional validation SHALL yield exit 3, never 0.

#### Scenario: Stale generated artifact
- **WHEN** a contributor adds a generated or rendered copy of a template or example file
- **THEN** nothing in the gate regenerates it, and the catalog check judges the committed file as written

#### Scenario: Example breaks a rule
- **WHEN** an example view file links to a host no example catalog page names
- **THEN** the full gate fails on the catalog check without modifying the checkout or index

### Requirement: Narrow CI authority
CI SHALL retain job probe named Baseline probe, read-only contents permission, full history and tags, actions-only action sources, no secret references, telemetry opt-outs, CI=true and elapsed timing. Dependencies SHALL install at manifest values. CI SHALL NOT generate or stage any file. Only REAL_NAMES_NOT_VALIDATED MAY be accepted as an annotated skipped stage.

#### Scenario: Satisfiable stage skipped
- **WHEN** the runner reports any skipped code other than REAL_NAMES_NOT_VALIDATED
- **THEN** CI fails rather than treating exit 3 as success

## REMOVED Requirements

### Requirement: Single schema-tool start
**Reason**: No schemas or schema tool remain; the catalog check reads Markdown with Python's standard library.
**Migration**: None needed.
