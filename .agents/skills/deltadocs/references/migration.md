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

## Update earlier appearance settings

When upgrading an existing DeltaDocs config, inspect these settings separately
from native-engine conversion:

| Earlier setting | Current setting |
| --- | --- |
| `theme.mode = "translucent"` or `"opaque"` | Move the value to `theme.surface_mode`; `theme.mode` now selects auto/dark/light. |
| `background_tint` | `theme.palette.colored_bg_tint` |
| `colors_tint` or `color_tint` | `theme.palette.colored_fg_tint` |
| `diagram_background_tint` | `theme.palette.diagram_colored_bg_tint` |
| `diagram_color_tint` | `theme.palette.diagram_colored_fg_tint` |
| `theme.diagrams.border` | Prefer `theme.style.diagram_border`; the old location remains a fallback. |

Old tint names are not aliases. Move them from theme into the palette table or
into each palette array entry. Foreground tint defaults independently to 100;
it does not inherit background tint. Mode tables require both dark and light.
Remove explicit border `color = "foreground"`; omit color to follow active text.
Border precedence is site border, legacy shared diagram border, canonical
`diagram_border`, then per-type border. Remove migrated legacy fields so they
do not override intended inheritance. See [themes](themes.md) and
[palettes](palettes.md) for code schemes and secondary text colors.

Restart a running serve process after Python upgrades, refresh browser assets,
and rebuild static previews. Compare copied template overrides against current
bundled templates, including the style partial and resolved tint values.

## Other engines

For another documentation engine there is no universal importer. Reuse plain
Markdown and assets, inventory unsupported directives/MDX, and rewrite only the
necessary constructs using [Markdown](markdown.md). Do not promise compatibility
for unimplemented directives or assume all MkDocs plugins run in Zensical.

Build using `deltadocs build --config-file converted.toml --strict`. Compare
page count, routes, headings, links, search, drafts, code, diagrams and branding
before switching the project's CI or deleting the old configuration.
