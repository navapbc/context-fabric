# Contributing

Changes to this framework are **spec-driven**. The specification changes first, the implementation follows, and the change is archived when it lands. That is how the repository stays describable to an agent that has never seen it.

Using Context Fabric needs nothing but Python 3.11 for the check. Developing the framework adds two tools: [OpenSpec](https://github.com/Fission-AI/OpenSpec) for spec changes and, optionally, [gitleaks](https://github.com/gitleaks/gitleaks) for the secret scan CI also runs.

## Contributor skills

The OpenSpec skills and commands are generated tooling, not part of this repository, and Git ignores them. After cloning, run `openspec init --tools claude,codex` once (or the tools you use) to create them locally, and `openspec update` after upgrading the CLI. The product skills under `.agents/skills/` never mention OpenSpec; `tests/test_repo.py` enforces that.

## The loop

1. **Search before you author.** Check `openspec/specs/` for the capability you are about to change and `docs/experiments/README.md` for whether it was already tried and dropped.
2. **Open a change.** `openspec propose` writes a change under `openspec/changes/`. Say what capability changes and why; do not restate facts that already live in the template or the example.
3. **Implement it.** Follow the change's deltas. `openspec apply` keeps the change and the tree in step. Add a line to `docs/CHANGELOG.md` for the change, and start it with **BREAKING:** when it breaks the template layout, a rule of the check, a flag or a skill name.
4. **Verify.** Run the commands under [Before you push](#before-you-push).
5. **Archive.** `openspec archive` merges the deltas into `openspec/specs/` and closes the change.
6. **Prepare a framework release, when there is something to release.** See [Framework versions](#framework-versions).

The specs under `openspec/specs/` are authoritative for behavior.

## Framework versions

The version is a dated heading in `docs/CHANGELOG.md` and a matching `vMAJOR.MINOR.PATCH` git tag; nothing else records it. While the major version is 0, an Unreleased entry marked **BREAKING** or listed under Removed calls for a minor bump (v0.3.0 to v0.4.0) and anything else for a patch bump. From 1.0.0, a breaking change calls for a major bump and a compatible addition for a minor bump.

To release, open a release-preparation pull request that moves the Unreleased entries under a new dated heading. After it merges, a person tags the merge commit and creates the GitHub release. No script or CI step tags or releases.

## What CI runs

The required check keeps the historical name **Baseline probe**. It runs the commands below on Ubuntu with Python 3.11, gitleaks 8.30.1 and OpenSpec 1.13.1, pinned in `.github/workflows/check.yml`. It writes nothing to the branch. The real-name test is skipped there because the list is private (see below).

## When a spec is not required

Set `skip_specs: true` on the change for work that carries no capability delta:

- changes to the fictional example under `example/` that do not change the template or the check
- marketing copy under `docs/marketing/`
- release notes and changelog entries
- tool version bumps

## What never belongs in a change

- A spec that restates a fact from the example or the template. Specs describe capabilities.
- A real organization, system, person, hostname, or credential in context examples or private source notes. Examples are fictional; see `NOTICE`. The single explicitly authorized public maintainer credit in the README header is an exception to identity screening; other occurrences remain screened.
- An absolute machine path or a secret-manager reference anywhere. See [the security policy](SECURITY.md).

## Human-only remote mutations and executor authority

An authorized executor may push feature branches, open pull requests and merge
them after the required local and CI gates are green. `main` is updated only by
a merge, never by a direct push. This authority does not include force-pushing,
changing repository visibility or settings, deleting a fork, tag or release, or
creating, editing, renaming, archiving, transferring or deleting a repository.
Mutating GitHub API calls remain human-only repository administration.

Creating a framework release is a person's step (see
[Framework versions](#framework-versions)).

## The exact real-name list

`tests/local/real-names.txt` holds the exact names the test suite must never find in published prose or the fictional content. It is git-ignored and is never committed, because the names it holds are the private part; that is also why CI can never have it. Create it yourself: one name per line, matched as a fixed string and case-insensitively, with blank lines and lines starting with `#` ignored. Keep the file out of every commit, pull request description and log.

Without it, `test_prose_names_no_real_person` reports itself skipped and every other test still runs. A linked git worktree receives only tracked files, so copy the list in from your primary checkout.

## Before you push

```bash
python3 -m unittest discover -s tests
python3 -m unittest discover -s template/tests
openspec validate --all --strict
gitleaks dir . --no-banner --redact
```

All four must pass. `pre-commit install` runs the first, second and fourth on each commit, using `.pre-commit-config.yaml`; it is opt-in.

## Pull request body

Write the body to the [pull request template](pull_request_template.md): Summary, Spec change and Verification. GitHub prefills it in the web form, but not when you pass `--body` to `gh pr create` or compose the body in a script, so use those three sections there too. Name the OpenSpec change the PR carries, or the `skip_specs` reason, and report the commands you ran with what they returned. The optional [PR attribution footer](../docs/pr-attribution.md) goes after the template sections.

## Code of conduct

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
