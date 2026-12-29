# How to connect to the secrets store

Application secrets for deployed services. People read their own credentials from harbor-password-manager, not here.

Interfaces, in order of preference:

## Command line
- Base URL: https://secrets.cloud.harbor.invalid/
- Auth: your harbor-cloud profile
- Request access: granted per service by its owning team
- Check access: list the secret names for a service you own; never print values
- Query hints: Name the secret, the account label and the region; never copy a value into a ticket or chat.
