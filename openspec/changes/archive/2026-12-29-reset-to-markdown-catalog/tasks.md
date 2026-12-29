# Tasks

## 1. Check and template skeleton

- [x] 1.1 Write `template/scripts/check.py` (standard library only) and `template/scripts/check.toml` implementing every rule in the catalog-check spec, including derived catalog hosts and the `--catalog <path>` sibling option; verify `python3 template/scripts/check.py --help` exits 0 and no import outside the standard library appears (`python3 -c` import scan in the test).
- [x] 1.2 Write `template/tests/` unit tests covering each rule's pass and fail case, the cross-checkout case and the "catalog absent" non-zero exit; verify `python3 -m unittest discover -s template/tests` passes.
- [x] 1.3 Write the skeleton files listed in design.md (README with the admission rule first, AGENTS.md routing table, CONTRIBUTING with review policy, PR template, session setup with the one-line personal instruction per assistant, test questions, pre-commit secret scan) with one starter system page and one unit; verify the check passes on `template/` and the README states the admission rule in its first section.

## 2. Fictional example

- [x] 2.1 Write `example/harbor-systems/` with at least 20 system pages on `.invalid` hosts spanning the tool types in design.md plus in-house APIs; verify the check passes on it and `rg -n '\.(com|gov|org|net|io)\b' example/` finds only documentation hosts listed in `check.toml`.
- [x] 2.2 Write `example/harbor-views/` with units `engineering`, `product` and `meridian-claims-intake`, a `shared/` folder, at least one anchor shared by two units, and AGENTS.md naming `harbor-systems` as its sibling catalog; verify `check.py --catalog ../harbor-systems` passes and fails when one shared copy is edited.
- [x] 2.3 Write test questions with expected answers for both example checkouts, including one ambiguous unit name and one cross-checkout connection question; verify by running them against an assistant and recording the results in the pull request.

## 3. Skills

- [x] 3.1 Replace `.agents/skills/` product skills with `start-here`, `describe-systems`, `build-view`, `personal-setup`, `handle-corrections`, `keep-current`, each under about 80 lines, and regenerate the `.claude/skills/` mirror; verify `scripts/check-skills.sh` and `scripts/scan-skills.sh` pass and exactly six product skills exist.
- [x] 3.2 Verify each skill end to end on a scratch copy of `template/` (add a system, build a unit, fix a link on a branch, run keep-current) and record the outcome in the pull request.

## 4. Entry documents and conventions

- [x] 4.1 Rewrite `README.md`, `START-HERE.md`, `AGENTS.md` and `llms.txt` for the catalog, view and personal setup model, keeping the product-branding header; verify `tests/docs.test.sh` and `tests/public-credit.test.sh` pass.
- [x] 4.2 Write `docs/conventions.md` (layout, anchors, sharing, when to move an anchor to `shared/`, when to split checkouts by ownership) and `docs/session-setup.md`; verify every link resolves with the existing reference-integrity test.
- [x] 4.3 Write `docs/migrating-from-0.3.md` mapping every Org, Bounded Context and Individual field to its new home, with one worked conversion from the old Meridian example; verify the converted example passes the check.
- [x] 4.4 Update `.github/CONTRIBUTING.md`, `docs/maintenance-interface.md` and `openspec/config.yaml`'s context and capability list for the new model; verify `openspec validate --all --strict` passes.

## 5. Gate

- [x] 5.1 Replace gate stages that call `validate.sh`, `generate.sh` and `render-templates.sh` with the check on `template/` and `example/` and the check's unit tests; update `framework.json` tool pins (drop unused yq and jq stages, add minimum Python); verified with the native gate (the container gate was retired in 6.3 before it could run).
- [x] 5.2 Update the CI workflow so it no longer regenerates or stages files; verify a pushed branch's CI run is green.

## 6. Retire the document model

- [x] 6.1 In a separate commit, delete `schemas/`, `templates/`, `documents/`, `views/`, `reader/`, bundle tooling, the retired scripts named in the proposal, and their tests and fixtures; verify `rg -l 'generate\.sh|validate\.sh|bounded.context|individual document' --glob '!openspec/**' --glob '!docs/migrating-from-0.3.md' --glob '!openwiki/**'` returns nothing.
- [x] 6.2 Adjust `scripts/framework-version.sh` to tolerate `framework.json` without contract integers; verify `tests/framework-version.test.sh` passes.
- [x] 6.3 Replace the shell harness with `tests/test_repo.py`: delete `scripts/`, the shell tests, `tests/gate-container/`, `framework.json`, `docs/maintenance-interface.md`, `openwiki/` and the unfinished `add-contributor-wiki` change; rewrite CI to run the suite, gitleaks and OpenSpec validation; verify the suite passes and the repository (excluding `openspec/`) is under 5k lines with `scc`.

## 7. Release

- [x] 7.1 In a release-preparation pull request, move the Unreleased entries under a v0.4.0 heading in `docs/CHANGELOG.md`. A person tags and creates the release.
- [x] 7.2 Archive this change and replace the capability sentence in `openspec/config.yaml` with the new list (it must match `openspec/specs/`, so it changes at archive, not before); verify the retired capability specs are gone from `openspec/specs/`, the six new ones exist, and the proposal's rejected-alternatives section survived.
