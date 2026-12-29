# How to connect to the artifact registry

Container images and packages that pipelines publish.

Also called: packages, images

Interfaces, in order of preference:

## Command line
- Base URL: https://registry.harbor.invalid/
- Auth: a short-lived token from harbor-sign-on, fetched by the registry's login command
- Request access: follows your harbor-code team membership
- Check access: the login command reports success
- Query hints: Images are tagged with the commit they were built from.

## Web
- Base URL: https://registry.harbor.invalid/
- Auth: single sign-on through harbor-sign-on
- Request access: follows your harbor-code team membership
- Check access: open the Base URL
