# How to connect to the cloud console

Harbor Line's cloud accounts for internal tools and client-hosted environments.

Also called: cloud, accounts

Interfaces, in order of preference:

## Command line
- Base URL: https://cloud.harbor.invalid/
- Auth: a named profile in your own cloud CLI settings that signs in through harbor-sign-on
- Request access: request the account and role in harbor-service-desk; engagement accounts need the engagement lead's approval
- Check access: the CLI's identity command names your role
- Query hints: Always name the account label and region; the same resource name exists in more than one account.

## Web
- Base URL: https://console.cloud.harbor.invalid/
- Auth: single sign-on through harbor-sign-on
- Request access: as above
- Check access: open the Base URL and switch to the account you need
