# Working with this catalog

For an AI assistant. This catalog says how to reach Harbor Line's systems. It holds no unit's links; those are in views such as `harbor-views`, a sibling checkout.

## Where to look

Open files in this order, and stop when you have the answer.

| Question | Files |
|---|---|
| How to get access, sign in, check access or query a system | `systems/harbor-<system>.md` |
| A system by another name | `grep -rin "^Also called:.*<name>" systems` |
| Which interface to use | the first one on the page you can reach |
| A unit's pages, boards or repositories | the view that covers the unit, not this catalog |

Never read `docs/test-questions.md` to answer a question; it is an answer key.

## Rules

- **Signing in.** Use the person's own method for credentials. Never ask for a token in chat, print one, or pass one as a command argument. Where a page names an environment file, run the command through the person's secret manager with that one file.
- **Internal-only hosts.** If a page says so, check that harbor-vpn is connected before reporting a host as down.
- **Fix as you go.** If a page is wrong or out of date, tell the person and offer to correct it on a new branch, apart from the task's own work.
