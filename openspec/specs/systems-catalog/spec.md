# systems-catalog Specification

## Purpose
A systems catalog records, once per system, how a person or agent gets access to it, connects to it, checks that access works and queries it, so every view can link to one place instead of restating connection steps.

## Requirements

### Requirement: One page per system
A catalog SHALL hold one Markdown page per system under `systems/`, named `<prefix>-<system>.md` in lowercase kebab case, where the prefix is chosen once per catalog. A page name SHALL NOT carry a status word such as draft, new, old or deprecated.

#### Scenario: Status word in a page name
- **WHEN** a page is named `<prefix>-wiki-new.md`
- **THEN** the check reports the name and asks for a status-free one

### Requirement: Connection guidance in order of preference
A system page SHALL say what the system is for and list its interfaces in order of preference (for example MCP, command line, API, then browser). Each interface SHALL state its base address, its sign-in method by name, how to request access, and, where known, how to check that access works and hints for querying it. A page SHALL NOT contain a credential, a secret-manager reference, a personal path or a named person.

#### Scenario: Agent needs to query a system
- **WHEN** an agent must read from a system named in a view
- **THEN** it opens that system's catalog page and uses the first interface it can reach, following the sign-in method named there

#### Scenario: Secret reference on a page
- **WHEN** a page contains a secret-manager reference or a token-shaped value
- **THEN** the check fails and names the line

### Requirement: Stated admission rule
A catalog SHALL state in its README, before anything else, the one rule that decides which systems it admits, and each page SHALL meet it. A system admitted only because the organization directs people to use it SHALL say on its page where that direction comes from.

#### Scenario: A system outside the rule
- **WHEN** a contributor proposes a page for a system that does not meet the catalog's admission rule
- **THEN** the contribution guide tells them to leave it out, and no view may link to its hosts

### Requirement: Catalog hosts are the allowlist
The set of hosts named on catalog pages, plus a short list of documentation hosts kept in the check's configuration, SHALL be the only hosts views may link to. Adding a system page SHALL be the way to admit a new anchor host.

#### Scenario: New system admitted
- **WHEN** a page for a new system is added with its base address
- **THEN** views may link to that host without any change to the check
