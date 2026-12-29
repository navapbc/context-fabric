# How to connect to the claims intake API

An in-house API Harbor Line runs for the Meridian claims intake engagement, in test and production environments.

Also called: intake API

Interfaces, in order of preference:

## REST API
- Base URL: https://intake-api.harbor.invalid/
- Auth: client credentials, kept in the environment file named after this page as HARBOR_INTAKE_CLIENT_ID and HARBOR_INTAKE_CLIENT_SECRET
- Request access: the engagement lead approves access in harbor-service-desk
- Check access: `GET /health` in test returns ok
- Query hints: Use the test environment unless the task says production; production holds real claims and is read-only to most people.
- Other hosts: test.intake-api.harbor.invalid
