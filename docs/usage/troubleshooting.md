---
icon: lucide/wrench
---

# Troubleshooting

If setup refuses input, run it in an interactive terminal or use `setup --non-interactive`. If a config is preserved, inspect the existing file instead of expecting a forced overwrite. If fonts fail on a fresh build, check access to Google Fonts. If diagrams stay empty, inspect browser errors and access to unpkg. Missing custom icons fail the build; check the override path and icon name. For broken links, run the strict build and fix the reported source path or heading.

## Appearance changes do not show

Use the current tint names under `[theme.palette]`: `colored_bg_tint`,
`colored_fg_tint`, `diagram_colored_bg_tint`, and `diagram_colored_fg_tint`.
Earlier `background_tint`, `colors_tint`, and `color_tint` names are not aliases.
Both `dark` and `light` are required for a mode table. Check the active display
mode and reset any playground color override before comparing a configured color.

After upgrading DeltaDocs or editing its Python source, restart your existing
`deltadocs serve` process so it reloads the resolver. Refresh the browser to
reload CSS and the Mermaid adapter. A static preview needs newly built files:

```sh
uv run deltadocs build --strict
```

If a custom template directory contains copied `main.html` or palette templates,
compare them with the current bundled templates. They must include the style
partial and resolved palette tint values. See [template overrides](../themes/customization.md#override-templates).

## Borders are missing or look doubled

Site borders default to size `"0"`. Set a CSS length string under
`[theme.style]`, for example `border = { size = "1px", radius = "0.4rem" }`.
Omit `color` to follow active text. The literal `color = "foreground"` is invalid
in configuration and is not a CSS color. Rebuild stale output if it contains
`--deltadocs-border-base-color: foreground`.

Global borders apply to colored surfaces, plus tab content panels and data-table
grids. Transparent wrappers and page-colored areas do not gain a border.
Headers have only a bottom separator. Tab content has no top border and nested
code has neither border nor radius. Data tables use one outer border and
single-width internal separators.

For diagrams, check `theme.style.diagram_border`, any legacy
`theme.diagrams.border`, and per-type overrides such as
`theme.diagrams.flowchart.border`. An explicit diagram size `"0"` overrides a
nonzero site border. Borders apply to main shapes; axes and connectors keep
their styling. See [border inheritance](../themes/customization.md#override-diagram-borders).
