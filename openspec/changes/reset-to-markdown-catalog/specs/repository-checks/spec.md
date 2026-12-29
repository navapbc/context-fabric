## ADDED Requirements

### Requirement: One Python test suite
The repository SHALL be verified by `python3 -m unittest discover -s tests` together with `template/tests`, using only Python's standard library. The suite SHALL check that the catalog check passes on `template/` and on both example checkouts; that exactly the six product skills exist under `.agents/skills/`, each with a `SKILL.md` whose `name` matches its folder and whose description is present, each mirrored by a resolving `.claude/skills/` link, and each relative link inside it resolving; that every relative Markdown link in the entry documents, `docs/`, `template/` and `example/` resolves; that every host in `example/` ends in `.invalid`; and that no tracked prose matches the fictional-identity screen or, when a maintainer's git-ignored list of real names is present, any name on it. A missing list SHALL be reported as a skipped test, never as a pass. No test SHALL modify the checkout.

#### Scenario: Example breaks a rule
- **WHEN** an example view file links to a host no example catalog page names
- **THEN** the suite fails on the catalog check and the checkout is unchanged

#### Scenario: Broken guide link
- **WHEN** a guide links to a file that does not exist
- **THEN** the suite fails and names the guide and the target

#### Scenario: No names list
- **WHEN** the git-ignored real-name list is absent
- **THEN** the real-name test is reported as skipped and the other tests still run

### Requirement: CI runs the suite, a secret scan and spec validation
CI SHALL run on pull requests and pushes to `main` with read-only contents permission and no secret references, install only the pinned Python, gitleaks and OpenSpec versions named in the workflow, and run the test suite, a gitleaks scan of the tree and `openspec validate --all --strict`. CI SHALL NOT generate, stage or commit any file.

#### Scenario: A secret is committed
- **WHEN** a pull request adds a string gitleaks recognizes as a credential
- **THEN** CI fails on the secret scan

#### Scenario: Generated output
- **WHEN** CI runs
- **THEN** no step writes a file back to the branch

### Requirement: Pre-commit is the only local hook
The repository SHALL provide a `.pre-commit-config.yaml` that runs gitleaks and the test suite. Installing it SHALL be a contributor's choice made with `pre-commit install`; no script installs hooks.

#### Scenario: Contributor opts in
- **WHEN** a contributor runs `pre-commit install` and commits a broken link
- **THEN** the commit stops on the test suite

## REMOVED Requirements

### Requirement: One immutable local gate
**Reason**: The shell harness is retired; the Python suite and CI cover the checks the Markdown model needs.
**Migration**: See "One Python test suite" and "CI runs the suite, a secret scan and spec validation".

### Requirement: Checked maintenance interface
**Reason**: No scripts or finding codes remain to inventory.
**Migration**: None needed.

### Requirement: Narrow CI authority
**Reason**: The shell harness is retired; the Python suite and CI cover the checks the Markdown model needs.
**Migration**: See "CI runs the suite, a secret scan and spec validation".

### Requirement: Explicit local hook installation
**Reason**: The hook installer and container gate are retired.
**Migration**: See "Pre-commit is the only local hook".

### Requirement: Single parallel lint pass
**Reason**: No shell scripts remain to lint.
**Migration**: None needed.

### Requirement: Single schema-tool start
**Reason**: No schemas or schema tool remain; the catalog check reads Markdown with Python's standard library.
**Migration**: None needed.

### Requirement: Containerized local baseline
**Reason**: CI already runs on a clean Linux machine, and the container gate could not run on most maintainers' machines.
**Migration**: Run the Python suite locally; CI is the clean run.

### Requirement: Report-only timing summary
**Reason**: The suite runs in seconds.
**Migration**: None needed.

### Requirement: GNU/Linux development platform
**Reason**: Python's standard library runs the same on Linux, macOS and Windows.
**Migration**: None needed.

### Requirement: Shipped skill content is scanned offline
**Reason**: The pinned scanner could not run locally and matched only known patterns; six short Markdown skills are reviewed by people through CODEOWNERS.
**Migration**: Review skill changes in pull requests.

### Requirement: The skill scan skip is never excused in CI
**Reason**: The skill scan is retired.
**Migration**: None needed.

### Requirement: The skill scan is documented as a tripwire
**Reason**: The skill scan is retired.
**Migration**: The security policy says skills are reviewed by people.

