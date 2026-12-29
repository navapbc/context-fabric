# Working with this repository

For an AI assistant. These notes are the same for everyone. Paths are relative to this repository, wherever your session started.

## Units

| Unit folder | Also called |
|---|---|
| [example-unit](units/example-unit/README.md) | <other names people use> |

If a name could mean more than one unit and the question does not make it clear, say which unit you used. Do not use one unit's anchors to answer for another.

## Where to look

Open files in this order, and stop when you have the answer.

| Question | Files |
|---|---|
| What a unit is, its limits | the unit's README |
| A unit's page, dashboard, repository or job | the unit's README, then the file it links to |
| Something every unit uses | `shared/<prefix>-<system>.md` |
| How to get access, sign in or query | `systems/<prefix>-<system>.md` |
| A system by another name | `grep -rin "^Also called:.*<name>" systems` |
| An exact name, ID or link | search the repository, then open only the match (never `docs/test-questions.md`, an answer key) |

## Rules

- **Outputs.** Nothing goes in this repository except changes to these notes, made by following [CONTRIBUTING.md](CONTRIBUTING.md). For anything else, use the destination in the request, then what the person prefers, then ask.
- **Fix as you go.** If a link or step here is wrong or has moved, tell the person and offer to correct it. If they agree, use a new branch, apart from the task's own work.
- **Signing in.** Use the person's own method for credentials. Never ask for a token in chat, print one, or pass one as a command argument.
- **Reliance.** Check the live page before relying on details, and say what you could not verify. Heed `Status: unverified` and caveats.
- **Code repositories.** Read-only unless the person asks for a code change. Before changing one, read its own instruction files; they may not have loaded.
- **Missing folders.** If a folder named here is missing, ask once where it is, and remember it in the person's own settings or memory, never here.
