---
name: personal-setup
description: Connect one person's machine and assistant to a Context Fabric view or catalog without writing anything personal into it. Use when someone wants a view to work from any session, needs to reach a system whose page calls for a token, or moved their checkouts.
license: Apache-2.0
compatibility: Needs the person's own shell and secret manager for token setup. Nothing is installed.
---

# Personal setup

Everything this skill produces stays on the person's machine. Never write a path, a secret-manager reference or a preference into a checkout.

## 1. Checkouts

Confirm where the view checkout is, and its catalog if `scripts/check.toml` names one. A catalog is cloned beside the view. Ask before cloning anything.

## 2. One line in personal instructions

Show the person the line for their assistant's user-level instruction file and let them add it, or add it with their agreement:

> For <organization> work, read `AGENTS.md` in my `<checkout>` checkout at `<path>` first.

The checkout's `docs/session-setup.md` lists where each assistant keeps that file.

## 3. Tokens, only where a page calls for one

For each system the person uses whose catalog page names a token in its `Auth:` line:

1. The environment file is named after the page and lives outside every checkout, for example `~/.config/<organization>/system-env/<prefix>-<system>.env`.
2. It holds only the variable names the page lists, each set to a reference in the person's secret manager. The person creates the secret and the reference; never ask for, accept or print a value.
3. Commands run through the secret manager with that one file, so the token reaches the command without appearing in chat, a command argument or a log.
4. Add a line to their personal instructions saying where these files live, so an assistant never asks for a token.

Prefer connectors and single sign-on where the page lists them first; most systems need no token.

## 4. Check it works

Start a session outside the checkout and ask one question from `docs/test-questions.md`. The assistant should read `AGENTS.md` first. If the person moves a checkout later, update only their personal instructions.
