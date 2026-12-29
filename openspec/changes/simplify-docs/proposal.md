# Simplify the human-facing documentation

## Why

After the Markdown catalog reset, the prose people read is about 23,000 words across 36 files, and half of it describes tooling 0.4 removed. The page, anchor and sharing rules are explained in four places (`docs/conventions.md`, `template/CONTRIBUTING.md`, `template/README.md` and the skills' shared rules), and the copy in `docs/` never reaches adopters, who carry only the template. Several files exist because a spec names them rather than because a reader needs them, and three folders under `docs/` hold one file each.

## What Changes

- Add `template/docs/rules.md`, the one reference for page and anchor format, sharing, one or two repositories, what never goes in a repository, and what the check enforces. It travels with the check it describes. `template/CONTRIBUTING.md` becomes how-to steps that link it.
- Delete `docs/conventions.md`, `docs/session-setup.md`, `docs/marketing/use-cases.md` and `docs/solutions/best-practices/guard-passes-when-broken.md`. Use cases move into the README; the "try the example" note moves into the README; the guard lesson becomes one bullet in `.github/CONTRIBUTING.md`.
- Flatten `docs/`: `docs/marketing/development-disclosure.md` becomes `docs/how-it-was-built.md`, and `docs/experiments/README.md` becomes `docs/experiments.md`, cut to the current model with the `v0.3.0` tag holding the earlier record.
- Remove the one-time "Starting from this template" section from the template README; the skills' shared rules already own those steps.
- Trim `llms.txt` to files on an agent's path, shorten the README, START-HERE, NOTICE and `.gitignore` comments, and say "repository" rather than "checkout" in reader-facing prose.
- NOTICE describes the framework's lineage without naming an internal program.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `repository-entry`: use cases live in the README; `docs/` is flat; `llms.txt` lists only files on an agent's path.
- `onboarding-and-maintenance-docs`: the rules reference is `template/docs/rules.md`, and the experiments log is `docs/experiments.md`.
- `catalog-template`: the skeleton includes the rules reference.

## Rejected alternatives

- **Merge the rules into `template/CONTRIBUTING.md`.** It removes a file but turns the adopter's how-to page into a reference manual; people editing a page look up formats, they do not reread the change steps.
- **Keep the rules in the framework and link to them from the template.** A copied repository keeps its own copy of the check, so its rules must match that copy, and a link from a private repository to the public framework may not be followed by an agent working offline or behind access controls.
- **Rename "anchor" to "link" everywhere.** The check, its messages, the skills and the specs all use "anchor". Reader-facing prose says "link" where the format does not matter, and the rules reference keeps the precise term.
- **Keep the 0.3 experiments record in place.** It is 8,000 words about retired tooling, it cites planning identifiers that are not published, and the `v0.3.0` tag keeps it exactly.

## Impact

Documentation only, plus the template, the skills' shared rules and the example READMEs. No change to the check or its rules. Every link the tests resolve is updated.
