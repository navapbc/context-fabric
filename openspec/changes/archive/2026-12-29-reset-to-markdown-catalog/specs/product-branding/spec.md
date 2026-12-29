## ADDED Requirements

### Requirement: PR attribution is text to copy
`docs/pr-attribution.md` SHALL give the logo footer and the text footer as Markdown to paste at the end of a pull request body, SHALL say that omitting it is the off setting, and SHALL say that adding it grants no authority to publish. No script formats attribution.

#### Scenario: A contributor wants attribution
- **WHEN** a contributor reads the attribution guide
- **THEN** they can copy either footer, or leave it out, without running anything

## REMOVED Requirements

### Requirement: Optional configurable PR attribution
**Reason**: The formatter script is retired.
**Migration**: See "PR attribution is text to copy".

### Requirement: Preserve existing PR text
**Reason**: No script edits pull request bodies, so there is no managed footer to preserve.
**Migration**: Paste or delete the footer by hand.

