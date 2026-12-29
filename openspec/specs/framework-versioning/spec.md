# framework-versioning Specification

## Purpose
The framework version is a promise to adopters about what a change asks of them. It lives in two places only, a dated changelog heading and a matching git tag, under one increment rule stated in the contributing guide. A person creates the tag and the release.

## Requirements

### Requirement: The version is a changelog heading and a tag
The framework version SHALL be recorded only as a dated `vMAJOR.MINOR.PATCH` heading in `docs/CHANGELOG.md` and a matching git tag. `.github/CONTRIBUTING.md` SHALL state the rule once: while the major version is 0, an entry marked BREAKING or under Removed calls for a minor bump and anything else for a patch bump; from 1.0.0, a breaking change calls for a major bump and a compatible addition for a minor bump.

#### Scenario: A breaking entry in version 0
- **WHEN** an Unreleased entry is marked BREAKING and the last tag is v0.3.0
- **THEN** the release-preparation pull request moves the entries under a v0.4.0 heading

### Requirement: A person tags each release
No script or CI step SHALL create a tag, push a tag or create a release. After a release-preparation pull request merges, a person tags the merge commit and creates the release.

#### Scenario: Release preparation merges
- **WHEN** the release-preparation pull request is merged
- **THEN** nothing is tagged until a person tags it
