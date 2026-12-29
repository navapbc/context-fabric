---
name: describe-systems
description: Add or update system pages in a Context Fabric catalog, or start a catalog. Use when recording how to request access to, connect to, sign in to, check and query a system, or when a system is retired. For a unit's links use build-view; for a wrong fact found while working use handle-corrections.
license: Apache-2.0
compatibility: Reading and drafting need no tools. Checking needs Python 3.11 or newer in a catalog checkout.
---

# Describe systems

A catalog page says how anyone reaches one system. It holds no unit's links.

## Before writing

1. Find the catalog checkout. If there is none, offer to start one by copying the framework's `template/` folder; follow [shared rules](../start-here/references/shared-rules.md) on where it lives. Finish the template steps in the [shared rules](../start-here/references/shared-rules.md#starting-from-the-template) before the first page.
2. Read the catalog's `README.md` and apply its admission rule. A system outside the rule stays out, and so do its links.
3. Collect sources the person can open: access-request pages, vendor documentation, internal runbooks.

## Writing a page

Create `systems/<prefix>-<system>.md`, lowercase, with no status word in the name. In order:

1. A heading, then one sentence on what the system is for. Add `Also called:` with other names people use.
2. If the system is admitted because the organization directs people to use it, say where that direction comes from.
3. One `## <interface>` section per interface, preferred first (connector or MCP, command line, API, then browser), each with:
   - `- Base URL:` the address
   - `- Auth:` the sign-in method by name. For a token, name the environment variable and say it is kept in the person's environment file named after this page.
   - `- Request access:` how to ask
   - `- Check access:` a command or page that proves access works. A command never puts a token in an argument; it reads it from the environment file through the secret manager, for example as a config passed on standard input.
   - `- Query hints:` what people get wrong (only if known)
4. `- Other hosts:` on the first interface when links into the system use more hosts than the base URLs.

Steps you could not test get a `- Status: unverified: <what is missing>` line in that interface's section.

## Retiring a system

Remove its page only after no view links to it: search the views you know of, and ask the person about views in other checkouts. Otherwise mark it `Status: deprecated` with the replacement.

## Finish

Run the check, fix what it reports, and open a pull request as [shared rules](../start-here/references/shared-rules.md) say. A new system page needs a maintainer's review.
