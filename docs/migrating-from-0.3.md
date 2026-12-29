# Migrating from 0.3

Version 0.4 replaced the YAML document model with plain Markdown. Version 0.3.0 stays tagged as the last release of that model and gets no further changes; check it out with `git checkout v0.3.0` if you need it.

There is no converter. Most catalogs are small enough to move by hand with an agent in an hour, and a converter would be the kind of generator 0.4 removed.

## Where each part goes

| 0.3 | 0.4 |
|---|---|
| Org document | A catalog: `systems/<prefix>-<system>.md`, one page per system |
| Org `systems[].name`, `purpose` | The page heading and its first sentence |
| Org `systems[].interfaces[]` | One `## <interface>` section per interface, preferred first |
| interface `locators[].url` | `- Base URL:` (extra hosts in `- Other hosts:`) |
| interface `auth.method` | `- Auth:` naming the sign-in method |
| interface `auth.env` variable names | Named in `- Auth:`; the person keeps them in an environment file named after the page |
| `maintainer.alias` | A role in prose, or the roster anchor; never a name |
| `secret_storage` | Dropped. The person's own secret manager is not a shared fact |
| Bounded Context document | A unit folder in a view: `units/<unit>/` |
| `identity.name`, `purpose`, `audience` | The unit README's heading and opening sentences |
| top-level `anchors[]` | `## <id>` anchors in the unit's file for that system, `label` becoming `Purpose` and `note` a caveat |
| `systems[].ref` | The file name: `<prefix>-<system>.md` in the unit |
| `systems[].limitations`, top-level `limitations` | Guidance in the unit README, or a caveat on the anchor it affects |
| `scope: not-established` | `- Status: unverified: <what is missing>` on the anchor, or a line in the README |
| `repositories[]` | Anchors in the unit's source-host file, purpose starting with a role (primary, supporting, archived) |
| `source_selection[]` | Guidance in the unit README: which source to prefer and why |
| `declared` systems | A catalog page, if the catalog's admission rule allows it; otherwise leave it out |
| `extends` across two organizations | One view per catalog. A client's systems belong in the client's catalog and views |
| `access_failures[]` | The pull request or issue that tracks the request, not the view |
| Individual document | Personal setup: one line in your own assistant instructions, and an environment file per token-based system page |
| `bindings[].documents_root`, `framework_root` | Your personal instructions say where your checkouts are |
| secret references | Your environment files, outside every checkout |
| Generated `views/`, reader, retention sidecars | Nothing. Agents read the checkout directly |
| Document `release`, per-document changelogs | Version control history |
| Correction proposals | A pull request on a new branch (the handle-corrections skill) |

## A worked conversion

The 0.3 example's Org document described the agency's issue tracker like this:

```yaml
systems:
  - id: issue-tracker
    name: Meridian Issue Tracker
    purpose: Where the agency files, triages and tracks work, including intake defects.
    interfaces:
      - id: web
        type: web
        auth: { method: sso }
        locators: [{ role: endpoint, url: "https://tracker.meridian.invalid/" }]
      - id: rest
        type: rest
        auth: { method: api-key, env: { MERIDIAN_TRACKER_TOKEN: A personal token } }
        locators: [{ role: endpoint, url: "https://tracker.meridian.invalid/api/v2" }]
```

It becomes `systems/meridian-tracker.md` in a catalog whose prefix is `meridian`:

```markdown
# How to connect to the issue tracker

Where the agency files, triages and tracks work, including intake defects.

## REST API
- Base URL: https://tracker.meridian.invalid/api/v2
- Auth: personal token, kept in the environment file named after this page as MERIDIAN_TRACKER_TOKEN
- Request access: <how people ask>

## Web
- Base URL: https://tracker.meridian.invalid/
- Auth: single sign-on
```

The Bounded Context's anchor

```yaml
anchors:
  - id: intake-board
    label: The tracker filter holding this context's open intake work
    location: url:https://tracker.meridian.invalid/projects/intake/board
```

becomes `units/claims-intake/meridian-tracker.md` in a view over that catalog:

```markdown
# Claims intake links in the tracker

## intake-board
- URL: https://tracker.meridian.invalid/projects/intake/board
- Purpose: The tracker filter holding open intake work.
```

The Individual document's binding and its secret reference for `MERIDIAN_TRACKER_TOKEN` become one line in the person's instructions and an environment file, `meridian-tracker.env`, on their machine.

The fictional Harbor Line example in [`example/`](../example/) shows a complete catalog and view in the new shape.

## Skills

| 0.3 skill | 0.4 skill |
|---|---|
| `start-here` | `start-here` |
| `develop-org` | `describe-systems` |
| `develop-bounded-context` | `build-view` |
| `setup-individual` | `personal-setup` |
| `handle-corrections` | `handle-corrections` (now a pull request, not a proposal file) |
| `validate-and-generate` | `keep-current` |
