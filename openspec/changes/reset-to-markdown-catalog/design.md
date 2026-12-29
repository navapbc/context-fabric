# Design

## Context

See proposal.md for why. Today the repository is about 52k lines: YAML contracts under `schemas/`, about 8.6k lines of Bash under `scripts/` (with `validate.sh` and `generate.sh` the largest), generated `views/`, a reader, a bundle, and a containerized gate pinned to yq and jq versions in `framework.json`. The adopter that simplified kept four ideas that were already here (a systems record, a per-unit record, private machine bindings, and agent routing) and dropped the machinery around them. This design keeps those four ideas and the repository's working practices (OpenSpec, the containerized gate, framework versioning, the public-repo identity screening) while removing what they no longer need to guard.

The repository is public. Nothing from the adopter's private catalog is copied; only its patterns are.

## Goals / Non-Goals

**Goals:**
- A person can start a catalog or view by copying a folder, and the check passes on the copy.
- The example makes the many-systems problem visible: a catalog large enough that routing and shared anchors matter.
- The repository after the change is small enough that one maintainer can read all of it (target: under 5k lines excluding `openspec/`).

**Non-Goals:**
- Automated conversion from `v0.3.0` documents. The guide is enough for the number of adopters, and a converter would be a new generator.
- Hosting, publishing or a rendered reader.
- Any real organization's catalog in this repository. The first real catalog is a follow-on in its own private repository (see Follow-on).

## Decisions

### Layout after the change

```
README.md  START-HERE.md  AGENTS.md  llms.txt
docs/        conventions.md, session-setup.md, migrating-from-0.3.md, pr-attribution.md, CHANGELOG.md
template/    the copyable skeleton (a catalog and a view in one checkout)
  README.md  AGENTS.md  CONTRIBUTING.md  .github/  .pre-commit-config.yaml
  systems/<prefix>-<system>.md      one starter page
  units/<unit>/README.md, <prefix>-<system>.md
  shared/<prefix>-<system>.md       anchors for every unit
  docs/session-setup.md  docs/test-questions.md
  scripts/check.py  scripts/check.toml  tests/
example/     fictional, two checkouts side by side
  harbor-systems/                   the catalog (about 25 pages)
  harbor-views/                     the view: units/engineering, units/product, units/meridian-claims-intake, shared/
.agents/skills/ (mirrored at .claude/skills/)  six skills
openspec/  tests/test_repo.py  .github/
```

`units/` is the neutral folder name in the template; an adopter may rename it (`products/`, `practices/`) by setting `units_dir` in `check.toml`. The adopter's own checkout used `products/` and `team/`, which the template's `units/` and `shared/` generalize.

### The example: two checkouts, three units, two axes

The example uses the existing fictional names. **Harbor Line Consulting** maintains the catalog (`harbor-systems`) and a view (`harbor-views`) with two practice units, Engineering and Product, and one engagement unit for **Meridian Health Agency**'s claims intake. That shows a practice axis and an engagement axis over the same catalog, anchors shared between the two practices, and the sibling-checkout rule. The catalog covers commercial tool types (issue tracker, wiki, chat, two source hosts, cloud console, secrets store, logs, monitoring, on-call, IT ticketing, whiteboard, file sharing, sign-on, VPN, CI, artifact registry, code quality) plus in-house APIs, all on `.invalid` hosts. Real product names are used only as types in prose ("a hosted issue tracker"), so the identity screen stays meaningful. Alternative considered: one checkout holding both. Rejected because the cross-checkout rule is the part adopters are most likely to get wrong, and the example is where it gets tested.

### Check configuration

`scripts/check.py` reads `scripts/check.toml` (standard-library `tomllib`, Python 3.11 or newer) for: page prefix, units folder name, shared folder name, documentation hosts, README word limit, sibling catalog name. Anchor hosts come from catalog pages' `Base URL:` lines. Alternative: constants at the top of the script, as the adopter did. Rejected because copying the template would then mean editing code.

The check is a single file with no imports outside the standard library, so a copied checkout owns it outright and can change it. The framework's copy is the reference; there is no update channel. Alternative: install the check as a package. Rejected because installation is what adopters avoided.

### Gate

The shell harness is replaced, not trimmed. `tests/test_repo.py` (standard library only) runs the catalog check on `template/` and both example checkouts, checks the six skills and their mirrors, resolves relative links, screens identities and confirms example hosts end in `.invalid`. `template/tests` stays as the check's own unit tests. CI runs both, a pinned gitleaks scan and `openspec validate --all --strict`; `.pre-commit-config.yaml` offers the same locally. Removed with it: the container gate, the finding-code registry, the hook installer, the skill content scanner, the version script, the attribution formatter and the contributor-wiki generator.

Alternative: keep `tests/run.sh` with fewer stages. Rejected because the runner, its helpers and their own tests were most of the code, and Python is already required.

### Skills

The six skills are rewritten, not adapted, each under about 80 lines. Names: `start-here`, `describe-systems`, `build-view`, `personal-setup`, `handle-corrections`, `keep-current`. The OpenSpec contributor skills are untouched.

### Retirement order

New things land first and pass the gate while the old model is still present; removal is a separate commit in the same pull request, so a reviewer can read the additions without the noise of deletions. Removal deletes `schemas/`, `templates/`, `documents/`, `views/`, `reader/`, the bundle tooling, retired scripts and their tests and fixtures, and the retired capability specs (by archiving this change).

### Versioning

The release is breaking: v0.4.0, a minor bump while the major version is 0. The version lives only in the changelog heading and the tag; `framework.json` goes because its contracts, lookup and tool pins are gone.

## Follow-on: first organization catalog

After this change is released, the maintainers will build the first real catalog from `template/` in a separate private repository owned by that organization, as a catalog plus one view checkout. It follows the same check and skills, records any friction as an issue here, and feeds fixes back through OpenSpec changes. Its contents never enter this repository. The plan for it is kept with that repository, not here.

## Risks / Trade-offs

- [Adopters pinned to `v0.3.0` lose upgrades] → The tag stays; the migration guide maps every field; the release notes say the old model receives no further changes.
- [Copies of `check.py` drift across adopters] → Each copy is small and owned locally; the framework's changelog lists check changes so adopters can pull them by hand.
- [Shared-anchor copies grow with units] → The check keeps them identical; anchors shared by most units move to `shared/`, and the conventions doc says when.
- [Less machine-readable structure] → Nothing consumes the YAML today. If a consumer appears, a parser over the fixed Markdown shapes is small and can come later.
- [`tomllib` needs Python 3.11+] → Stated in the template README and checked at start with a clear message; macOS users without it install via their package manager. Alternative was hand-parsed `key = value` config, kept as a fallback only if this proves a real barrier.
- [Identity screening weakens when real product names appear] → The example uses tool types, not product names, and `.invalid` hosts; the test suite's identity screen runs on `example/` and `template/`.

## Migration Plan

1. Land the change on `main` through one pull request with the commit order above; CI passes.
2. In a release-preparation pull request, move the Unreleased entries under a v0.4.0 heading; a person tags and creates the release.
3. Rollback: revert the merge commit; `v0.3.0` remains tagged regardless.

## Open Questions

- Whether `README_WORDS` should be configurable per view or fixed at 400. Either fits the specs; default to configurable with 400.
- Whether the human reader's role is worth a short "browse on your source host" doc section or nothing. Either fits the specs.
