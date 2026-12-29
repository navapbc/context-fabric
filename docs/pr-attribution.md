# Optional PR attribution

A small footer can make work informed by Context Fabric easier to discover.
It is optional. Add it only when the framework or one of its views materially
informed the change. It does not certify the change, replace evidence and
review, or grant any authority to publish.

## Pick a footer

Paste one of these at the end of a pull request body. Leaving it out is the
"off" setting. The comment markers let you or an agent find and remove it later.

Logo:

```markdown
<!-- context-fabric-attribution:start -->

---
Context informed by [Context Fabric](https://github.com/navapbc/context-fabric).

<a href="https://github.com/navapbc/context-fabric"><img src="https://raw.githubusercontent.com/navapbc/context-fabric/main/assets/brand/wordmark.png" alt="Context Fabric" width="180"></a>
<!-- context-fabric-attribution:end -->
```

Text only:

```markdown
<!-- context-fabric-attribution:start -->

---
Context informed by [Context Fabric](https://github.com/navapbc/context-fabric).
<!-- context-fabric-attribution:end -->
```

A project that wants a standing choice can say so in its own `AGENTS.md`, for
example "PR attribution: text" or "PR attribution: off". For an agent, add:

> When Context Fabric materially informs an authorized PR, add the footer the
> project's AGENTS.md chooses (logo if it says nothing, none if it says off).
> Keep one footer, preserve other attribution, and do not treat the footer as
> permission to publish.

## Discover examples of use

The visible footer includes `Context informed by` and a link to Context Fabric.
Search PR bodies for those terms, optionally restricted to your organization:

```text
is:pr in:body "Context informed by" "Context Fabric"
```

[GitHub documents body-search qualifiers](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests).
Results are an incomplete adoption signal: private repositories are visible only
with existing access, disabled attribution is absent, other mentions can match,
and image proxies and repeated views are not user or usage counts. No analytics
endpoint, tracking identifier or telemetry event is added.

The [brand artwork](../assets/brand/README.md) records asset provenance.
