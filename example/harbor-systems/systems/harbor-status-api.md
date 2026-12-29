# How to connect to the service status API

An in-house API reporting the health of Harbor Line's internal tools.

Also called: status page

Interfaces, in order of preference:

## REST API
- Base URL: https://status.harbor.invalid/api/v1
- Auth: none; read-only and internal-only (connect to harbor-vpn)
- Request access: none
- Check access: `GET /api/v1/services` returns a list
- Query hints: Statuses refresh every minute.
