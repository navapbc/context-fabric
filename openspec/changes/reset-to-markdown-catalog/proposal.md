# Proposal

## Why

An adopter built its context on this framework, then rebuilt it as plain Markdown with one small check script, and kept every behavior its people and agents used: about 3k lines instead of the framework's 52k, with no generation step, no schemas and nothing to install. Agents found answers as well or better, and people could fix a wrong link in minutes. The framework now costs more to maintain, extend and adopt than the context it exists to carry, so it should become the simpler model that adopter proved.

## What Changes

- **BREAKING** The framework becomes a copyable **checkout template**: plain Markdown files whose folder layout is the structure, an `AGENTS.md` routing table, one standard-library Python check, behavioral test questions, and contribution rules. Agents read the checkout directly; nothing is generated.
- **BREAKING** The three document tiers are replaced:
  - The Org document becomes a **systems catalog**: one Markdown page per system saying how to request access, the ways to connect in order of preference, how to sign in, how to check access and how to query. The catalog's hosts are the check's allowlist.
  - The Bounded Context document and generated view become **views**: a folder per unit (a product, a practice, an organization, an engagement) with a short README and one anchor file per system. A view links to the catalog for connection steps and never restates them. A view may live beside the catalog or in its own checkout.
  - The Individual document becomes a **personal setup convention**: one line in the person's own instruction file and, where a system page calls for a token, an environment file named after that page holding secret-manager references. Nothing personal enters any checkout.
- **BREAKING** Retired: YAML contracts and schemas, `generate.sh`, `validate.sh`, the human reader, the no-clone bundle, context estimation, release and migration scripts for documents, `accept-upstream.sh`, `propose.sh`, `reconcile-individual.sh`, `setup-individual.sh`, `bootstrap-solo.sh`, the document templates, and the generated `views/`. `v0.3.0` stays tagged as the last release of that model; a migration guide maps each old tier to its new home.
- A fictional **example** keeps the hard part realistic: one catalog of about 25 systems (issue tracker, wiki, chat, source hosts, cloud console, logs, monitoring, on-call, ticketing, whiteboard, file sharing, sign-on, network access, and in-house APIs) and three views over it on different axes: two practices and one client engagement, with anchors shared between views.
- The six shipped skills are replaced by six for the new model: start here, describe systems, build a view, personal setup, handle corrections, and keep it current.

## Capabilities

### New Capabilities

- `systems-catalog`: what a system page holds, how it is named, and what may and may not be admitted to a catalog.
- `catalog-views`: how a view groups anchors by unit, routes an agent with `AGENTS.md`, shares anchors between units, and refers to a catalog in the same or a sibling checkout.
- `personal-setup`: how a person connects their own machine and credentials without writing anything personal into a checkout.
- `catalog-check`: the single check that enforces structure, admission, sharing and secret rules across a catalog and its views.
- `catalog-template`: the copyable skeleton and the fictional multi-system example that demonstrates it.
- `catalog-skills`: the six skills that create, use and maintain a catalog and its views.

### Modified Capabilities

- `repository-checks`: the shell test harness, container gate, finding-code registry, hook installer and skill scanner are replaced by one standard-library Python test suite, a gitleaks scan and `openspec validate` in CI.
- `test-isolation`: tests copy plain files into a temporary directory instead of copying Git state.
- `framework-versioning`: the version is a changelog heading and a tag; `framework.json` and the version script are removed.
- `product-branding`: PR attribution becomes text to copy; the formatter script is removed.
- `repository-entry`: the README, Start here, agent routing and index describe the catalog model; the runtime-root, bundle and tool-route requirements are removed.
- `onboarding-and-maintenance-docs`: adoption means copying the template; maintenance docs cover the remaining scripts.
- Retired entirely (all requirements removed): `org-contract`, `bounded-context-contract`, `individual-contract`, `view-contract`, `view-generation`, `validation`, `release-mechanics`, `individual-setup`, `setup-individual-skill`, `develop-org-skill`, `develop-bounded-context-skill`, `validate-and-generate-skill`, `skill-bundles`, `no-clone-bundle`, `human-reader`, `context-estimation`, `start-here-skill`, `handle-corrections-skill` (the last two are superseded by `catalog-skills`).

## Rejected alternatives

- **Start a new repository and archive this one.** It loses the history, the public URL adopters already pin, the issue record and the OpenSpec archive, which is the only public record of why earlier choices were made. Nothing about the new model needs a new home.
- **Keep the old model in a `legacy/` folder on `main`.** Everything on `main` stays in the gate, the docs and the reader's path, so the maintenance cost this change removes would stay. The `v0.3.0` tag already preserves it exactly.
- **Keep the shell test harness and trim it.** About 4,300 lines of Bash tested the old validator, the generator and the harness itself. Every check the Markdown model needs fits in one Python file, and Python is already required by the catalog check.
- **Keep YAML as the source and render Markdown from it.** That keeps the generator, the schemas and the edit-render-commit loop, which were the cost. The adopter showed agents read hand-written Markdown directly with no loss.
- **Resolve shared anchors by reference instead of copying them.** References need a resolver or a generator. Identical copies that the check compares are readable in place and cost one line per extra unit.
- **Link separate checkouts with git submodules or vendoring.** Both add commands people get wrong and pin stale copies. Sibling checkouts named in `AGENTS.md`, with the check reading the catalog when it is present, need nothing new.
- **Hard-code the allowed host list in the check.** The adopter did this, and every new system meant editing a script. Deriving the list from catalog pages keeps the admission decision in the page that records it.
- **Write the check in Bash with yq and jq.** It would keep the pinned-tool problem. Python's standard library is already on every supported machine, runs on Windows, and is what the adopter's proven check uses.
- **Keep product, practice or organization as built-in unit kinds.** Fixing the axis in the framework would repeat the tier problem. A unit is just a folder; the example shows two axes so adopters see the choice is theirs.

## Impact

- Removes most of `scripts/`, all of `schemas/`, `templates/`, `documents/`, `views/`, `reader/`, the bundle tooling and their tests; rewrites `README.md`, `START-HERE.md`, `AGENTS.md`, `llms.txt`, `.github/CONTRIBUTING.md`, `openspec/config.yaml`'s context, and the six skills under `.agents/skills/` (mirrored at `.claude/skills/`).
- Adds `template/` (the skeleton, including `scripts/check.py` and its tests) and `example/` (the fictional catalog and views), plus `docs/migrating-from-0.3.md`.
- Removes `scripts/` entirely, the shell tests, the container gate, `framework.json`, `docs/maintenance-interface.md`, `openwiki/` and the unfinished `add-contributor-wiki` change; adds `tests/test_repo.py`.
- Adopters on `v0.3.0` keep working on that tag. The next release is breaking: a minor bump to v0.4.0 under the rule in `.github/CONTRIBUTING.md`.
