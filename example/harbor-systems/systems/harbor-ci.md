# How to connect to continuous integration

Builds, tests and deployment pipelines for repositories on harbor-code.

Also called: pipelines, builds

Interfaces, in order of preference:

## Web
- Base URL: https://ci.harbor.invalid/
- Auth: single sign-on through harbor-sign-on
- Request access: follows your harbor-code team membership
- Check access: open a pipeline for a repository you can read
- Query hints: A pipeline's page links to the commit and the deployment it produced.
- Other hosts: artifacts.ci.harbor.invalid
