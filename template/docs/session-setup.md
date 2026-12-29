# Session setup

How to use these notes from your AI assistant, together with the other folders you work in. Do this once on your own machine. Your setup (paths, settings, credentials) stays on your machine and never goes in this repository.

1. Clone this repository next to your other repositories. If this is a view whose catalog lives in another repository, clone that one beside it too.
2. [Add one line to your personal instructions](#add-one-line-to-your-personal-instructions).
3. If a system page you use calls for a token, [set up its environment file](#tokens).
4. Start a session and [check that it works](#check-that-it-works).

## The folders

The **primary** folder is the one you start your session in. You can add others to the same session.

| Folder | Role | Needed? |
|---|---|---|
| This repository | **Primary** for work across units. Its `AGENTS.md` tells the assistant how to use everything else. | Yes |
| Its catalog repository, if separate | System pages this view links to | When `scripts/check.toml` names one |
| A folder of your own | Drafts and working files. Outputs never go in this repository. | Optional |
| Your code repositories | Code and docs evidence, read-only unless you ask for a change | Optional |

For code work inside one repository, make that repository primary and add this one as an extra folder, so the code repository's own instructions apply.

## Add one line to your personal instructions

An assistant loads this repository's `AGENTS.md` by itself only when the session starts here. To make it work from anywhere, add this to your personal instruction file, with your own path:

> For <organization> work, read `AGENTS.md` in my `<repository name>` clone at `<path>` first.

| Assistant | Personal file |
|---|---|
| Claude Code | `~/.claude/CLAUDE.md` |
| Codex | `~/.codex/AGENTS.md` |
| GitHub Copilot in VS Code | a user-level instructions file in VS Code settings |
| Other | that assistant's user-level instruction file |

## Tokens

Most systems need only single sign-on in a browser or a connector you approve. When a system page's `Auth:` line calls for a token:

- Keep one environment file per system, outside every repository, named after the page: for example `~/.config/<organization>/system-env/<prefix>-<system>.env`.
- Put only your secret manager's references in it, never a token value.
- Run commands through your secret manager with that one file, so the token reaches the command without appearing in chat, a command argument or a log.
- Tell your assistant this convention in your personal instructions, so it never asks you for a token.

## Check that it works

Start a session somewhere other than this repository and ask one question from [test questions](test-questions.md). The assistant should read `AGENTS.md` first and answer from the right file.
