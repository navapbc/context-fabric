# How to connect to log search

Application and audit logs for internal tools and hosted engagements. Internal-only: connect to harbor-vpn first.

Interfaces, in order of preference:

## Web
- Base URL: https://logs.harbor.invalid/
- Auth: single sign-on through harbor-sign-on
- Request access: request it in harbor-service-desk under Access requests
- Check access: run a search over the last 15 minutes in an index you can read
- Query hints: Set the time range yourself; saved searches open on their own default.

## REST API
- Base URL: https://logs.harbor.invalid/api
- Auth: personal token, kept in the environment file named after this page as HARBOR_LOGS_TOKEN
- Request access: create the token in your profile
- Check access: `GET /api/whoami` returns your account
