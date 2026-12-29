# Security Policy

This repository is Markdown, one small Python check, and its Python tests. It has no runtime, no network service, and no data store. The security posture is about what the framework teaches and what must never reach a shared catalog or view.

## Where a secret reference may appear

**Only in a person's own environment file, outside every checkout.** When a system page calls for a token, the person keeps an environment file named after that page, on their own machine, holding only references into their secret manager. Commands run through the secret manager with that one file.

- Catalogs, views, the template, the example and this repository must contain no secret reference, no credential value, no absolute machine path and no person's name. The template's `scripts/check.py` fails on the shapes it knows.
- A secret *value* is never allowed anywhere, including an environment file. A reference points at a secret; a value is the secret.
- Everything shipped here is fictional, and every example host ends in `.invalid`.

## What the screens do and do not catch

The check in each checkout and this repository's tests match known-dangerous shapes: secret-manager references, home and volume paths, email addresses and common token prefixes. CI also runs gitleaks over the tree.

They are a net for known shapes, not a proof of absence:

- They cannot recognize a novel credential format, an encoded or split secret, or a secret that looks like ordinary prose.
- A passing check means "nothing known-dangerous was found", never "this is safe to publish".

Treat a clean check as one control among several. Read the diff before it leaves a private tree, and keep secret-scanning push protection on where the organization offers it. The template ships a pre-commit secret scan for the same reason.

## How skill changes are reviewed

The shipped skills are loaded into other people's agents. No scanner reliably catches an unsafe instruction written as ordinary prose, so the control is human review: `.github/CODEOWNERS` routes changes to the skills, the workflow and the tests to the maintainer. That routing blocks a merge only while "Require review from Code Owners" is turned on for `main`, a repository setting. A pull request runs its own copy of the tests, so a change can weaken them in the same diff; review the tests along with the skills.

## Handling secrets while working

- Resolve references through the secret manager for the one bounded command that needs them; never export a resolved value into a shell you keep.
- Never print, log, echo, or paste a resolved secret, and never enable shell tracing inside a command that carries one.
- Never put a token in a command argument. Pass credentials to `curl` on standard input with `--config -`, keep TLS verification on, and do not follow credential-bearing redirects.

## Reporting a concern

If you find a secret, a credential, or other sensitive content committed here -- or a template, skill or check that could lead someone to leak one -- report it privately rather than opening an issue:

> Open a **private security advisory** on this repository (Security -> Advisories -> Report a vulnerability). Nava staff can also reach the maintainer through internal channels.

Include the file path and a short description. Reports are acknowledged and remediated promptly. Please do not open a public issue for a suspected disclosure -- this repository is public.

## Scope

There is no executable service here, so the traditional vulnerability classes (RCE, injection, auth bypass) do not apply. The relevant risks are accidental disclosure -- a secret, a personal identifier, an internal system name, or a machine path committed to a shared repository -- and a template, skill or check that could mislead someone into unsafe handling. Reports in those categories are in scope.
