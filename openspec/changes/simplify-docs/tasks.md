## 1. Template

- [x] 1.1 Add `template/docs/rules.md` from `docs/conventions.md`, and make `template/CONTRIBUTING.md` how-to steps that link it; verify the template check passes.
- [x] 1.2 Remove "Starting from this template" from `template/README.md`, point its never-include line at the rules, and use "repository" in reader prose; verify `python3 template/scripts/check.py --root template` prints `check: ok`.

## 2. Framework documents

- [x] 2.1 Delete `docs/conventions.md`, `docs/session-setup.md`, `docs/marketing/use-cases.md` and the guard-passes write-up; verify no tracked link targets them.
- [x] 2.2 Move the disclosure to `docs/how-it-was-built.md` and the experiments log to `docs/experiments.md`, shortened; verify `docs/` has no tracked subfolder.
- [x] 2.3 Rewrite README (value first, use cases, try the example), START-HERE, NOTICE, `llms.txt` and `.gitignore` comments; verify `python3 -m unittest discover -s tests` passes.
- [x] 2.4 Update `.github/CONTRIBUTING.md`, the skills' shared rules, the example READMEs and the changelog; verify every relative link resolves.

## 3. Writing pass

- [x] 3.1 Run a structural edit and a plain-language pass on each restructured page; verify the tests and `openspec validate --all --strict` pass.
