# Migration

Inventory source configuration, pages, assets, template overrides, plugin
behavior, redirects and deployment. Establish a successful baseline build when
possible and preserve source files. Compare behavior, not just parsed keys.

`deltadocs migrate existing.toml` converts native Zensical TOML beside its source.
`--output converted.toml` must stay in the source directory to preserve relative
paths. Source replacement is forbidden; existing destinations require interactive
confirmation. Comments/formatting are not retained, and Markdown/assets are not
copied. Converted config retains theme and plugin/list forms and sets
`[project].defaults = false`; conversion does not automatically redesign a site.

`deltadocs setup` also imports MkDocs YAML with safe data-only handling of
INHERIT, !ENV and Python callback names. It does not import Python objects;
unsupported tags and TOML-inexpressible nulls fail explicitly. Never print
resolved environment secrets into docs or an implementation report.

To adopt DeltaDocs appearance explicitly, opt into defaults, set
`[theme].name = "deltadocs"`, and select a bundled scheme together. Preserve
custom fonts, nav, assets and overrides intentionally. See
[configuration](configuration.md) for merge rules.

## Other engines

For another documentation engine there is no universal importer. Reuse plain
Markdown and assets, inventory unsupported directives/MDX, and rewrite only the
necessary constructs using [Markdown](markdown.md). Do not promise compatibility
for unimplemented directives or assume all MkDocs plugins run in Zensical.

Build using `deltadocs build --config-file converted.toml --strict`. Compare
page count, routes, headings, links, search, drafts, code, diagrams and branding
before switching the project's CI or deleting the old configuration.
