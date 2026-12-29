## ADDED Requirements

### Requirement: Tests leave the checkout unchanged
A test that needs to change files SHALL copy what it needs into a temporary directory and change only the copy. After the suite runs, the working tree, index and Git metadata SHALL be byte-identical to before.

#### Scenario: A test plants a broken page
- **WHEN** a test breaks an example page to prove the check fails
- **THEN** it breaks a temporary copy and the checkout's example is unchanged

## REMOVED Requirements

### Requirement: Temporary repository copies own their Git state
**Reason**: No test copies Git state; tests copy plain files into a temporary directory.
**Migration**: See "Tests leave the checkout unchanged".

