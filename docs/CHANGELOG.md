# Changelog

All notable changes to Context Fabric are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html), applied as described in [Framework versions](../.github/CONTRIBUTING.md#framework-versions).

This file tracks the framework. Catalogs and views built from the template keep their history in version control.

## [Unreleased]

### Added
- `template/docs/rules.md`: one reference for page and anchor formats, sharing, what never goes in a repository, and what the check enforces. The template's contributing guide now links it instead of restating it.

### Changed
- Use cases moved into the README, the experiments log moved to `docs/experiments.md` and covers only the current model, and the development disclosure moved to `docs/how-it-was-built.md`. `docs/` has no subfolders.
- The template README no longer carries one-time setup steps; the skills own them.

### Removed
- `docs/conventions.md` (now `template/docs/rules.md`), `docs/session-setup.md` (each catalog and view carries its own), `docs/marketing/use-cases.md` and `docs/solutions/`.

## [0.4.0] - 2026-12-29

### Added
- A copyable `template/` for a systems catalog, a view, or both: Markdown files whose folder layout is the structure, an `AGENTS.md` routing table, contribution rules, session setup, test questions, and `scripts/check.py`, a standard-library Python check (3.11 or newer) with its unit tests.
- A fictional `example/`: the Harbor Line catalog of 25 systems and a view with two practices and one client engagement, in sibling checkouts.
- `docs/conventions.md` and `docs/migrating-from-0.3.md`.

### Changed
- BREAKING: the six product skills are now `start-here`, `describe-systems`, `build-view`, `personal-setup`, `handle-corrections` and `keep-current`. None has wrapper scripts. The migration guide maps the old names.
- The repository is verified by one standard-library Python test suite, `tests/test_repo.py`, plus the check's unit tests, a gitleaks scan and `openspec validate` in CI. CI no longer regenerates, builds or uploads anything.
- PR attribution is a footer to paste from `docs/pr-attribution.md`; a project states its choice in its own `AGENTS.md`.
- The framework version is the changelog heading and the git tag; `.github/CONTRIBUTING.md` states the increment rule.

### Removed
- BREAKING: the Org, Bounded Context, Individual and view contracts, `schemas/`, `templates/`, `documents/`, generated `views/`, the human reader, the no-clone bundle, context estimation, correction proposals, and the scripts that served them (`validate`, `generate`, `render-templates`, `scaffold`, `release`, `migrate`, `accept-upstream`, `propose`, `reconcile-individual`, `setup-individual`, `bootstrap-solo`, `build-bundle`, `bundle`, `estimate-context`, `check-tools`), with their finding codes.
- BREAKING: `scripts/` and `framework.json`. The shell test harness, containerized gate, finding-code registry, hook installer, skill content scanner, version script, PR attribution formatter and contributor-wiki generator (with `openwiki/`) are gone. `.context-fabric/branding.yaml` is no longer read.

### Migration
- `v0.3.0` remains tagged. Move Org systems to catalog pages, Bounded Context anchors to unit folders, and Individual bindings and secret references to personal instructions and environment files, as `docs/migrating-from-0.3.md` describes.

## [0.3.0] - 2026-10-16

### Added
- Repository baseline for the schema-forward framework: community-health files, a thin `AGENTS.md`, `framework.json`, the shared test library, an Actions probe workflow, and the go/no-go repurposing checklist (`docs/repurposing.md`).
- Four portable Agent Skills, validated against the pinned Agent Skills reference implementation, with thin wrappers and per-skill Claude mirrors.
- Instruction installation for bound repository checkouts and output roots, with explicit overwrite consent and stale-copy findings.
- A manual contributor-wiki wrapper with isolated credentials, bounded execution, candidate screening and review before import. Live provider acceptance remains pending.
- A complete local verification gate, checked maintenance inventory and optional pre-push hook; CI accepts only the unavailable private-name screen as a skipped stage.
- Adoption and authoring guides, positioning drafts and an experiment log that separates observed results from pending owner and colleague acceptance.
- A source-built no-clone archive with shared validation and generation, workspace-bound writes, explicit skipped checks and an isolated Linux acceptance recipe.
- Fixed-slot templates for an adopter's workspace root `AGENTS.md`, README and maintenance document, with one table of fill rules and a test that fills them and fails on a dead link, an unknown skill, a hardcoded skill path, a branch-pinned link, a machine path, a secret reference or an undocumented slot.
- `scripts/framework-version.sh` recommends the next framework version from the changelog's Unreleased section and the contract integers, applies it by editing only the top-level version and the changelog heading, and checks that `framework.json`, the changelog and the tags agree. It never creates a tag or a release; the first framework release stays `0.3.0`.
- A rule that the six product skill names and the `.agents/skills/<name>/SKILL.md` layout do not change within a minor version, and that a rename or move is a recorded breaking change with an old-to-new pointer in the shared rules.

### Changed
- The framework version rule is written once, in the maintenance interface: below 1.0 a breaking change is a minor bump, and from 1.0 it is a major bump. The earlier wording that renames and removals require a major version no longer applies below 1.0. The manual version and changelog steps for a release are replaced by `scripts/framework-version.sh`.
- CI checksums the no-clone archive and uploads the pair. The intended permanent channel is a framework release carrying both, published by a maintainer by hand; no package registry is used. The maintainer steps are in the maintenance interface.
- Org and view documents move to contract 3 and Individual documents to contract 3; Bounded Context remains at 1. Each migration only bumps the version, so run `scripts/migrate.sh` on existing documents and regenerate views. Org systems and interfaces may state a one-line `purpose` (at most 160 characters), API interfaces may state a `spec_format`, and an Individual binding may list this machine's `local_resources` and give its path slots a purpose in `path_purposes`. The reader opens view contracts 2 and 3 and shows purpose on system cards, interfaces and the system list.
- The complete local gate runs in a Linux container (`bash tests/gate-container/gate.sh`), which is now the required check before a push and what the optional pre-push hook runs. Framework development is supported and verified on GNU/Linux; user-facing scripts stay best-effort on macOS.
- The gate lints each script once, in parallel, starts the schema validator once per validation, and ends with a report-only timing summary.
- Generated instructions locate their named view through the Individual binding when installed outside the view directory.
- Task-time instructions limit framework context reads to the named view, Individual document and retention sidecar, while permitting CLI help and task-authorized investigation.

### Fixed
- Generation honors bound custom output roots with standalone exports, preserving unrelated files and each destination's retained prior view.
- Regeneration preserves setup-owned instructions at the views root.
- Bounded Context scaffolds with named upstreams start with no selected systems; validation rejects references to undeclared upstream Orgs before they can produce missing facts or provenance.
- CI installs an existing pinned yq release rather than treating its minimum supported version as a release artifact.

### Migration
- Org and Individual documents now use contract 2; Bounded Context remains at 1. Review and migrate existing Org 1 and Individual 1 documents with `scripts/migrate.sh` before validation and generation. Individual 2 replaces the single-store credential shape with named provider sources and environment slots while preserving existing 1Password references through migration. Regenerate View 2 from the updated authored documents because its compact systems index now sits beside document identity, rather than hand-migrating generated views. Reinstall instruction copies after reviewing the proposed diff; existing instruction files are preserved until overwrite consent is given.

### Removed
- **BREAKING: the Agentic Workspace Starter Kit is retired in place.** Every tracked file from v0.2.0 was removed in a single commit on top of the kit's history. The kit remains reachable at tags `v0.1.0` and `v0.2.0`; nothing from it is installed or upgraded by this framework, and there is no migration path from a kit-built workspace.

---

Releases before this line belong to the Agentic Workspace Starter Kit, a different product that shared this repository.

## [0.2.0] - 2026-07-29

Starter kit: the support layer shipped as an installable engine. See tag `v0.2.0`.

## [0.1.0] - 2026-07-22

Starter kit: initial public release. See tag `v0.1.0`.
