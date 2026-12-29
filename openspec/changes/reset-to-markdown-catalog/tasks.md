# Tasks

## 1. Check and template skeleton

- [ ] 1.1 Write `template/scripts/check.py` (standard library only) and `template/scripts/check.toml` implementing every rule in the catalog-check spec, including derived catalog hosts and the `--catalog <path>` sibling option; verify `python3 template/scripts/check.py --help` exits 0 and no import outside the standard library appears (`python3 -c` import scan in the test).
- [ ] 1.2 Write `template/tests/` unit tests covering each rule's pass and fail case, the cross-checkout case and the "catalog absent" non-zero exit; verify `python3 -m unittest discover -s template/tests` passes.
- [ ] 1.3 Write the skeleton files listed in design.md (README with the admission rule first, AGENTS.md routing table, CONTRIBUTING with review policy, PR template, session setup with the one-line personal instruction per assistant, test questions, pre-commit secret scan) with one starter system page and one unit; verify the check passes on `template/` and the README states the admission rule in its first section.

## 2. Fictional example

- [ ] 2.1 Write `example/harbor-systems/` with at least 20 system pages on `.invalid` hosts spanning the tool types in design.md plus in-house APIs; verify the check passes on it and `rg -n '\.(com|gov|org|net|io)\b' example/` finds only documentation hosts listed in `check.toml`.
- [ ] 2.2 Write `example/harbor-views/` with units `engineering`, `product` and `meridian-claims-intake`, a `shared/` folder, at least one anchor shared by two units, and AGENTS.md naming `harbor-systems` as its sibling catalog; verify `check.py --catalog ../harbor-systems` passes and fails when one shared copy is edited.
- [ ] 2.3 Write test questions with expected answers for both example checkouts, including one ambiguous unit name and one cross-checkout connection question; verify by running them against an assistant and recording the results in the pull request.

## 3. Skills

- [ ] 3.1 Replace `.agents/skills/` product skills with `start-here`, `describe-systems`, `build-view`, `personal-setup`, `handle-corrections`, `keep-current`, each under about 80 lines, and regenerate the `.claude/skills/` mirror; verify `scripts/check-skills.sh` and `scripts/scan-skills.sh` pass and exactly six product skills exist.
- [ ] 3.2 Verify each skill end to end on a scratch copy of `template/` (add a system, build a unit, fix a link on a branch, run keep-current) and record the outcome in the pull request.

## 4. Entry documents and conventions

- [ ] 4.1 Rewrite `README.md`, `START-HERE.md`, `AGENTS.md` and `llms.txt` for the catalog, view and personal setup model, keeping the product-branding header; verify `tests/docs.test.sh` and `tests/public-credit.test.sh` pass.
- [ ] 4.2 Write `docs/conventions.md` (layout, anchors, sharing, when to move an anchor to `shared/`, when to split checkouts by ownership) and `docs/session-setup.md`; verify every link resolves with the existing reference-integrity test.
- [ ] 4.3 Write `docs/migrating-from-0.3.md` mapping every Org, Bounded Context and Individual field to its new home, with one worked conversion from the old Meridian example; verify the converted example passes the check.
- [ ] 4.4 Update `.github/CONTRIBUTING.md`, `docs/maintenance-interface.md` and `openspec/config.yaml`'s context and capability list for the new model; verify `openspec validate --all --strict` passes.

## 5. Gate

- [ ] 5.1 Replace gate stages that call `validate.sh`, `generate.sh` and `render-templates.sh` with the check on `template/` and `example/` and the check's unit tests; update `framework.json` tool pins (drop unused yq and jq stages, add minimum Python); verify `bash tests/gate-container/gate.sh` exits 0 with both old and new content present.
- [ ] 5.2 Update the CI workflow so it no longer regenerates or stages files; verify `tests/ci.test.sh` passes and a pushed branch's CI run is green.

## 6. Retire the document model

- [ ] 6.1 In a separate commit, delete `schemas/`, `templates/`, `documents/`, `views/`, `reader/`, bundle tooling, the retired scripts named in the proposal, and their tests and fixtures; verify `rg -l 'generate\.sh|validate\.sh|bounded.context|individual document' --glob '!openspec/**' --glob '!docs/migrating-from-0.3.md' --glob '!openwiki/**'` returns nothing.
- [ ] 6.2 Adjust `scripts/framework-version.sh` to tolerate `framework.json` without contract integers; verify `tests/framework-version.test.sh` passes.
- [ ] 6.3 Verify the repository (excluding `openspec/` and `openwiki/`) is under 5k lines with `scc`, and the containerized gate exits 0.

## 7. Release

- [ ] 7.1 Add a `BREAKING` changelog entry and run `scripts/framework-version.sh` in a release-preparation pull request; verify its check mode passes. A person tags and creates the release.
- [ ] 7.2 Regenerate `openwiki/` after merge; verify `tests/openwiki-guard.test.sh` passes.
- [ ] 7.3 Archive this change; verify the retired capability specs are gone from `openspec/specs/`, the six new ones exist, and the proposal's rejected-alternatives section survived.
