# product-branding Specification

## Purpose
Give the repository a recognizable product identity and an optional pull-request footer, pasted by hand, that helps discover examples of use without telemetry.

## Requirements

### Requirement: Product identity on repository entry points
The framework SHALL place selected supplied logo artwork above the settled tagline in the README, show live CI and license badges, and identify the explicitly authorized project maintainer. Governed views and runtime instruction text SHALL remain unbranded.

#### Scenario: Read the repository header
- **WHEN** a reader opens the README
- **THEN** the product logo, tagline, CI and license links, and public maintainer credit appear before the existing task-first entry path

### Requirement: Narrow public-maintainer exception
Published prose SHALL retain identity, private-path and credential screening. Only the first exact user-authorized maintainer-credit line within the README header SHALL be exempt from identity matching. No other line or file SHALL be exempt.

#### Scenario: Credit versus private prose
- **WHEN** the authorized header credit is present and the same identity appears elsewhere
- **THEN** the header credit is allowed and the other occurrence fails the screen

### Requirement: Honest adoption signals
Attribution guidance SHALL explain that searchable PR attribution is an incomplete signal rather than usage analytics. Private repositories, disabled attribution and image proxies SHALL not be described as observable usage. Turning branding off SHALL disable both image and visible attribution text.

#### Scenario: Interpret a search result
- **WHEN** a maintainer searches for attributed PRs
- **THEN** the guidance identifies the result as discoverable examples of use and makes no claim about total users, reads or private adoption

### Requirement: PR attribution is text to copy
`docs/pr-attribution.md` SHALL give the logo footer and the text footer as Markdown to paste at the end of a pull request body, SHALL say that omitting it is the off setting, and SHALL say that adding it grants no authority to publish. No script formats attribution.

#### Scenario: A contributor wants attribution
- **WHEN** a contributor reads the attribution guide
- **THEN** they can copy either footer, or leave it out, without running anything
