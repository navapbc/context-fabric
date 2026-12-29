# harbor-systems

The Harbor Line Consulting systems catalog: one page per system that says how to request access, connect, sign in, check access and query. Views such as [harbor-views](../harbor-views/README.md) link here instead of repeating connection steps. Harbor Line is fictional, and every host ends in `.invalid`.

## What belongs here

**One rule comes first: a system goes here only if Harbor Line manages it or directs its people to use it for Harbor Line work.**

- **Harbor Line manages it:** the tools it buys and runs for its people, and the in-house APIs it runs for clients.
- **Harbor Line directs people to use it:** the page says where that direction comes from.
- **Neither (keep it out):** a client's own systems, which belong in that client's catalog; personal accounts; tools one team tried without Harbor Line adopting them.

Pages never hold credentials, secret-manager references, personal paths or names. Where a page calls for a token, people keep it in their own environment file named after the page.

## What is here

| Folder or file | What it holds |
|---|---|
| [AGENTS.md](AGENTS.md) | What an assistant reads first |
| [systems/](systems/) | 25 system pages, `harbor-<system>.md` |
| [docs/test-questions.md](docs/test-questions.md) | Questions that check an assistant uses the pages |
| `scripts/check.toml` | Settings for the check |

Run the check from the framework checkout: `python3 template/scripts/check.py --root example/harbor-systems`.
