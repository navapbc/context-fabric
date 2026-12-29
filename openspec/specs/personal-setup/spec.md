# personal-setup Specification

## Purpose
A person connects their own machine and credentials to a catalog and its views through a convention kept entirely outside every checkout, so shared context never carries anything personal.

## Requirements

### Requirement: One line in personal instructions
A person SHALL be able to use a view from any session by adding one line to their own assistant instruction file that names the view's `AGENTS.md` at their local path. The setup guide SHALL show that line for each supported assistant and a check question that proves it works.

#### Scenario: Session started elsewhere
- **WHEN** a session starts in a code checkout and the person has added the line
- **THEN** the agent reads the view's `AGENTS.md` before answering a question it covers

### Requirement: Environment file named after the system page
Where a system page calls for a token, the person SHALL keep a private environment file named after that page, outside every checkout, holding only secret-manager references, and SHALL run commands through their secret manager with that one file. The setup guide SHALL describe this convention without naming any real store, item or path.

#### Scenario: Token-based query
- **WHEN** an agent follows a system page whose sign-in method needs a token
- **THEN** it runs the command through the person's secret manager with the environment file of the same name, and never prints the token or passes it as a command argument

### Requirement: Nothing personal in a checkout
Local paths, secret references, preferences and outputs SHALL NOT be written into a catalog or view. The check SHALL fail on personal paths and secret references.

#### Scenario: Personal path committed
- **WHEN** a contributor's home-directory path appears in a view file
- **THEN** the check fails and names the line
