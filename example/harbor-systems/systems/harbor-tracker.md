# How to connect to the issue tracker

Where Harbor Line files, triages and tracks work for every practice and engagement.

Also called: tickets, boards

Interfaces, in order of preference:

## MCP
- Base URL: https://mcp.tracker.harbor.invalid/
- Auth: connector you approve in your assistant, using your own sign-in
- Request access: request it in harbor-service-desk under Access requests
- Check access: ask your assistant to list the projects you can see
- Query hints: Search by project key first; free-text search ignores closed items unless you ask for them.

## REST API
- Base URL: https://tracker.harbor.invalid/api/v2
- Auth: personal token, kept in the environment file named after this page as HARBOR_TRACKER_TOKEN
- Request access: create the token in your tracker profile once you have web access
- Check access: `GET /api/v2/myself` returns your profile
- Query hints: The API pages at 50 items; follow the next link.

## Web
- Base URL: https://tracker.harbor.invalid/
- Auth: single sign-on through harbor-sign-on
- Request access: request it in harbor-service-desk under Access requests
- Check access: open the Base URL and see your boards
