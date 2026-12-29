# Working with this view

For an AI assistant. These notes are the same for everyone. Paths are relative to this repository. Connection steps live in the **harbor-systems** catalog, a sibling checkout; if it is missing, ask once where it is and remember the answer in the person's own settings, never here.

## Units

| Unit folder | Also called |
|---|---|
| [engineering](units/engineering/README.md) | Engineering practice, eng |
| [meridian-claims-intake](units/meridian-claims-intake/README.md) | claims intake, MCI, the Meridian engagement, intake API |
| [product](units/product/README.md) | Product practice, PM, design and research |

"Intake" alone can mean the Meridian claims intake engagement or the Product practice's intake board. If the question does not make it clear, say which you used. Do not use one unit's anchors to answer for another.

## Where to look

Open files in this order, and stop when you have the answer.

| Question | Files |
|---|---|
| What a unit is, its limits | the unit's README |
| A unit's page, board, repository or dashboard | the unit's README, then the file it links to |
| Something every unit uses (onboarding, roster, timesheets, announcements) | `shared/harbor-<system>.md` |
| Something two units share | either unit's file; `Shared by:` entries are the same in each |
| How to get access, sign in or query | `systems/harbor-<system>.md` in harbor-systems |
| An exact name, ID or link | search this repository, then open only the match (never `docs/test-questions.md`, an answer key) |

Repository anchors start with a role: primary (part of the unit's work), supporting (something it uses) or archived.

## Rules

- **Outputs.** Nothing goes in this repository except changes to these notes. For anything else, use the destination in the request, then what the person prefers, then ask.
- **Fix as you go.** If a link here is wrong or has moved, tell the person and offer to correct it. If they agree, use a new branch, apart from the task's own work, and run the check.
- **Signing in.** Use the person's own method for credentials. Never ask for a token in chat, print one, or pass one as a command argument.
- **Reliance.** Check the live page before relying on details, and say what you could not verify.
- **Production.** The intake API's production environment holds real claims. Use test unless the task says production, and never copy claim data into a reply, ticket or file.
