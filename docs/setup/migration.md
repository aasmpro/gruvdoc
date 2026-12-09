---
icon: lucide/arrow-right-left
---

# Migration

```sh
uv run deltadocs migrate existing.toml
uv run deltadocs build --strict
```

The migration command writes `deltadocs.toml` beside the source. It preserves the source
file and asks before replacing an existing output. Noninteractive runs refuse
to replace existing files. An alternate filename is available with
`--output converted.toml`; keep it in the source directory so relative paths to
Markdown, assets, overrides, and extension files keep their meaning. Build that
file with `deltadocs build --config-file converted.toml`.

Conversion preserves the original theme, plugin options, and list/table forms.
It changes the configuration layout, not the chosen site design. It does not
copy source Markdown or assets. TOML comments and original formatting are not
retained in the generated file. The migration command accepts native TOML; YAML
configuration should first be migrated to native TOML.

Converted files include:

```toml
[project]
name = "Existing project"
defaults = false
```

This preserves native engine defaults for omitted settings instead of adding
DeltaDocs' plugins, fonts, palette, footer credits, or navigation features.
Remove this flag or set it to `true` to opt into DeltaDocs defaults. Set
`name = "deltadocs"` under `[theme]` when adopting the DeltaDocs theme; adjust
its palette to a supported scheme at the same time.

Use DeltaDocs build/serve for the new layout. Older nested TOML settings are
still accepted by the loader, but the migration command always emits short sections.


For YAML import and configuration discovery, see [setup](setup-wizard.md#existing-configurations).

See [configuration compatibility](compatibility.md) for the complete native-to-DeltaDocs
setting map and accepted older layouts.

## Update appearance settings

Rename earlier `theme.mode = "translucent"` or `"opaque"` settings to
`theme.surface_mode`. `theme.mode` now accepts `"auto"` (the default), `"dark"`,
or `"light"` for the initial display mode. To hide the light/dark toggle and
ignore saved visitor choices, add `theme.switchable = false`.
See [display modes](../themes/colors.md#display-modes).

Use the final tint names under `[theme.palette]` (or each `[[theme.palette]]`
entry). Earlier development configurations may need these renames:

| Earlier name | Current name |
| --- | --- |
| `background_tint` | `colored_bg_tint` |
| `colors_tint` or `color_tint` | `colored_fg_tint` |
| `diagram_background_tint` | `diagram_colored_bg_tint` |
| `diagram_color_tint` | `diagram_colored_fg_tint` |

The old tint names are not aliases. Move tint values from `[theme]` into the
palette table if necessary. Foreground tint now controls foreground accents;
it no longer controls component backgrounds or inherits the background tint.
Its default is `100`. Base text and page background colors remain unchanged.

Move the shared diagram border into `theme.style`:

```toml
[theme.style]
border = { size = "1px", radius = "0.4rem" }
diagram_border = { size = "2px", radius = "0.2rem" }
```

An omitted border color follows active text. Remove `color = "foreground"`
from old border tables; that explicit value is no longer accepted. Use a
palette color or hex value for an override.

The old `[theme.diagrams].border` location is still read as a compatibility
fallback. Field precedence is site border, legacy shared diagram border,
`theme.style.diagram_border`, then a per-type override such as
`theme.diagrams.flowchart.border`. Remove the legacy shared table after moving
it so it cannot override fields you intended to inherit from the site.
Per-type diagram border tables keep their existing location.

Restart an existing `deltadocs serve` process after upgrading Python code, then
refresh the browser to reload the diagram adapter. For a static preview,
rebuild the site files. See [troubleshooting](../usage/troubleshooting.md#appearance-changes-do-not-show).
