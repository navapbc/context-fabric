# catalog-check Specification

## Purpose
One check, runnable with no installation beyond a standard Python, enforces the structure, admission, sharing and privacy rules of a catalog and its views before any change is committed.

## Requirements

### Requirement: One dependency-free check
The check SHALL run with only a supported Python and its standard library, on macOS, Linux and Windows, read only the checkout or checkouts it is given, and exit 0 when clean and 1 with one line per problem (file, line, message, fix) otherwise. It SHALL never modify a file.

#### Scenario: Clean checkout
- **WHEN** the check runs on a catalog and view with no problems
- **THEN** it exits 0 and prints nothing but a success line

### Requirement: Rules enforced
The check SHALL enforce page naming, anchor shape, unit README length, links only to catalog and documentation hosts, a catalog page for every view system file, identical shared-anchor copies with complete `Shared by:` lines, a units table in `AGENTS.md` matching the unit folders, and the absence of secrets, secret references, personal paths and named people.

#### Scenario: Unknown host
- **WHEN** an anchor links to a host no catalog page names
- **THEN** the check fails, names the host, and says to add a catalog page if the link belongs

### Requirement: Cross-checkout catalog
Given a path to a sibling catalog, the check SHALL apply catalog-dependent rules across checkouts. Without one, when the view names a catalog it cannot find, the check SHALL report that those rules did not run instead of passing silently.

#### Scenario: Catalog absent
- **WHEN** the check runs on a view whose named catalog is not given or found
- **THEN** it exits non-zero with a message naming the skipped rules

### Requirement: Behavioral test questions
A catalog and each view SHALL ship test questions with expected answers that a person asks an assistant after changing `AGENTS.md`, the folder structure or a lot of wording. `AGENTS.md` SHALL tell agents never to read the test-questions file to answer a question.

#### Scenario: Routing change
- **WHEN** a contributor reorders the "where to look" table
- **THEN** the contribution guide asks them to run the test questions and report the result in the pull request
