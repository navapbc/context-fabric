# Conventions

The rules a catalog and its views follow. The template's `scripts/check.py` enforces the ones it can; the rest are review. Skills link here and to their own shared rules instead of restating them.

## Layout

A checkout holds a catalog, a view, or both. Settings live in `scripts/check.toml`.

```text
systems/<prefix>-<system>.md      catalog: one page per system
units/<unit>/README.md            view: what the unit is, where to start, its systems
units/<unit>/<prefix>-<system>.md view: the unit's anchors in that system
shared/<prefix>-<system>.md       view: anchors every unit uses
AGENTS.md                         units table, where to look, rules
docs/session-setup.md             how a person connects their own assistant
docs/test-questions.md            an answer key for checking routing
```

`units/` and `shared/` can be renamed in `scripts/check.toml` (for example `products/` and `team/`). A unit is just a folder; whether it is a product, practice, team or engagement is the adopter's choice, and one view can mix kinds.

## System pages

A page says what the system is for, then lists its interfaces, preferred first: connector or MCP, command line, API, then browser. Each interface has `- Base URL:`, `- Auth:` (the sign-in method by name), `- Request access:`, `- Check access:`, and `- Query hints:` when known. `- Other hosts:` lists extra hosts links into the system use. `Also called:` lists other names. A page admitted because the organization directs people to use the system says where that direction comes from.

A token-based interface names its environment variable and says it is kept in the person's environment file named after the page. A check-access command never puts the token in an argument.

## Anchors

```text
## <anchor-id>
- URL: https://...
- Purpose: what it is and when to use it. Caveat: ... (only if needed)
```

- IDs are lowercase and stable.
- Use the web address, even for systems people reach another way.
- Repository anchors start their purpose with a role: primary, supporting or archived.
- Something unverified gets `- Status: unverified: <what is missing>`.
- No "last checked" dates. Version control records changes.
- Roles, not names. Point at the roster anchor if the view has one.

## Sharing

An anchor two or more units use is copied identically into each unit's file, with `- Shared by:` listing every unit in the same order. When most units use it, it moves once to `shared/` with no `Shared by` line. Copies are cheap to read and the check compares them; a reference would need a resolver.

## One checkout or two

Keep a catalog and its views in one checkout unless different people maintain them. Split along ownership: for example, a platform team maintains the catalog and practice leads maintain a view. A view in its own checkout names its catalog in `scripts/check.toml` (`catalog = "<folder>"`) and in `AGENTS.md`, and expects it cloned beside it. Never vendor or submodule a catalog.

A view draws on one catalog. A client's own systems belong in that client's catalog and views, not in the consultancy's.

## Admission

A catalog states one admission rule before anything else in its README, for example "a system goes here only if the organization manages it or directs its people to use it for its work". Nothing outside that rule gets a page, and views can link only to hosts the catalog names.

## What never goes in a checkout

Credentials, secret-manager references, tokens, personal paths, names of people, personal data, real customer data, observed metric values, and anything an assistant produced as output.

## What the check enforces

| Rule | Where |
|---|---|
| Page names are `<prefix>-<system>`, lowercase, with no status word | `systems/` |
| A page has a `Base URL` line, and every interface with one has an `Auth` line | `systems/` |
| Page links go only to catalog or documentation hosts | `systems/`, unit READMEs |
| A unit has a README of at most `readme_words` words (400 by default) | units |
| A view file is named after a catalog page that exists | units, `shared/` |
| An anchor has a `URL: https://` line and a `Purpose` line, and its ID is unique in the file | units, `shared/` |
| Anchors link only to hosts a catalog page names, never documentation hosts | units, `shared/` |
| No `Last checked` lines; no `Shared by` in `shared/` | units, `shared/` |
| Shared anchors list their own unit, list only real units, and are identical in every listed unit | units |
| The units table in `AGENTS.md` matches the unit folders | `AGENTS.md` |
| No secret-manager references, token shapes, personal paths or "Ask First Last"-style names | every Markdown file |
| A named sibling catalog must be found; otherwise exit 2 naming the rules not checked | settings |

The check does not catch leftover `<...>` template placeholders, a wrong admission decision, or a link that has moved. Review and the keep-current skill cover those.
