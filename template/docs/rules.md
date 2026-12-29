# Rules

The formats and rules for this repository's files. `scripts/check.py` enforces the ones it can; review covers the rest. What may go here at all is the rule at the top of the [README](../README.md#what-belongs-here).

## Layout

```text
systems/<prefix>-<system>.md      a system page: how to reach one system
units/<unit>/README.md            a unit: what it is, where to start, its systems
units/<unit>/<prefix>-<system>.md the unit's anchors in that system
shared/<prefix>-<system>.md       anchors every unit uses
AGENTS.md                         units table, where to look, rules for assistants
```

A repository can hold only `systems/` (a catalog), only `units/` and `shared/` (a view), or both. The folder names and the prefix are set in `scripts/check.toml`. A unit is any group the view serves: a product, practice, team or engagement.

## System pages

Start with what the system is for. Then list its interfaces, preferred first: connector or MCP, command line, API, then browser.

```markdown
## <Interface name>
- Base URL: https://...
- Auth: the sign-in method, by name
- Request access: how
- Check access: a command or page that proves it works
- Query hints: what people get wrong
```

- Add `- Other hosts: a.example, b.example` when links into the system use more than one host.
- Add an `Also called:` line for other names people use.
- A system admitted because the organization directs people to use it says where that direction comes from.
- A token-based interface names its environment variable and says it is kept in the person's environment file named after the page. A check-access command never puts the token in an argument.

## Anchors

An anchor is a saved link plus a note on when to use it:

```markdown
## <anchor-id>
- URL: https://...
- Purpose: what it is and when to use it. Caveat: ... (only if needed)
```

- IDs are lowercase and stable.
- Use the web address, even for systems people reach another way. It usually contains the ID they need.
- Repository anchors start their purpose with a role: primary, supporting or archived.
- Something not yet verified gets `- Status: unverified: <what is missing>`.
- No "last checked" dates. Version control records changes.
- Roles, not names. Link the roster anchor if there is one.

## Sharing

An anchor two or more units use is copied, identically, into each unit's file, with `- Shared by:` listing every unit in the same order. When most units use it, it moves once to `shared/`, without a `Shared by` line. The check compares the copies.

## One repository or two

Keep a catalog and its views together unless different people maintain them. When they are split, the view names its catalog in `scripts/check.toml` (`catalog = "<folder>"`) and in `AGENTS.md`, and expects the catalog cloned beside it. Never vendor or submodule a catalog. A view draws on one catalog; a client's own systems belong in that client's catalog.

## What never goes here

Credentials, secret-manager references, tokens, personal paths, names of people, personal data, real customer data, observed metric values, and anything an assistant produced as output.

## What the check enforces

| Rule | Where |
|---|---|
| Page names are `<prefix>-<system>`, lowercase, with no status word | `systems/` |
| A page has a `Base URL` line, and every interface with one has an `Auth` line | `systems/` |
| Page links go only to catalog or documentation hosts | `systems/`, unit READMEs |
| A unit README is at most `readme_words` words (400 by default) | units |
| A view file is named after a catalog page that exists | units, `shared/` |
| An anchor has a `URL: https://` line and a `Purpose` line, and its ID is unique in the file | units, `shared/` |
| Anchors link only to hosts a catalog page names | units, `shared/` |
| No `Last checked` lines; no `Shared by` in `shared/` | units, `shared/` |
| Shared anchors list their own unit, list only real units, and are identical in every listed unit | units |
| The units table in `AGENTS.md` matches the unit folders | `AGENTS.md` |
| No secret-manager references, token shapes, personal paths or "ask" followed by a first and last name | every Markdown file |
| A named catalog must be found beside the view; otherwise exit 2, naming the rules not checked | settings |

The check does not catch leftover `<...>` placeholders, a wrong decision about what belongs, or a link that has moved. Review catches those.
