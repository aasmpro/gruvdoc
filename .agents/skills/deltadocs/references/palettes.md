# Palettes and diagrams

DeltaDocs 2.0.0 bundles 55 named schemes across 21 families. Discover exact names
and metadata from `deltadocs.schemes.registry()` or config.PALETTES; use
`schemes.resolve(name)` to inspect resolved light/dark colors. Do not invent a
palette variant: select `scheme = "catppuccin-mocha"` or another complete name.
The header display toggle keeps the selected scheme. Missing upstream modes
may be adapted; do not describe an adapted palette as native upstream colors.

`primary`, `accent`, `background`, `text` accept DeltaDocs names or hex
(#RGB/#RGBA/#RRGGBB/#RRGGBBAA), shared or `{ dark = "...", light = "..." }`.
Both mode keys are mandatory. Background/text inherit the scheme when omitted;
primary/accent use registry defaults. Explicit colors are not automatically
corrected for accessibility. Gruvbox defaults use dark-green for both roles.

Names include dark-/plain/light- hues (red, green, yellow, blue, purple, aqua,
orange, gray), dark-0 through dark-6, light-0 through light-6, bg0 through bg6,
fg0 through fg6, black and white. bg/fg names follow display mode. There are no
RGBA color names or faded-/neutral-/bright- aliases. Use CSS color-mix when needed.

```toml
[theme.palette]
scheme = "gruvbox"
primary = { dark = "light-blue", light = "dark-blue" }
accent = { dark = "light-orange", light = "dark-orange" }
diagram = { dark = ["light-blue", "light-green"], light = ["dark-blue", "dark-green"] }
diagram_mode = "strict"
```

`diagram` defaults to "inherit" (primary/accent); explicit lists must be nonempty
and accept named colors or #RGB/#RRGGBB. `diagram_mode` is palette (default,
selected colors first then remaining colors), strict (selected colors only), or
shades (selected colors plus lighter/darker variants). Duplicate colors collapse.

Alternative palette arrays can select separate schemes with media queries and
toggles. Replace the single palette table with entries such as:

```toml
[[theme.palette]]
media = "(prefers-color-scheme: light)"
scheme = "catppuccin-latte"
toggle = { icon = "lucide/moon", name = "Switch to dark mode" }

[[theme.palette]]
media = "(prefers-color-scheme: dark)"
scheme = "catppuccin-mocha"
toggle = { icon = "lucide/sun", name = "Switch to light mode" }
```

Under theme.diagrams, configure shared border (size/color/radius), themeVariables
or options; per-keyword tables such as flowchart or sequenceDiagram override
palette, palette_mode, font and border. Keywords match exactly: graph and
flowchart are distinct. Native Mermaid color variables need hex values.
The diagram font defaults to theme.font.diagram; explicit diagram font overrides
may trigger downloads. Inspect source for native Mermaid option names.

## Contribute a built-in palette

Only inside the DeltaDocs source repository: inspect resources/palettes/schemes.json,
schemes.py, palette.py, source licenses and palette audit fixtures. Reuse the
resolver, semantic roles and naming conventions. Preserve native neutral anchors
and upstream base colors; derive only missing levels. Record source URLs, licenses
and adapted modes. Update family docs, catalog, navigation, attribution and tests.
Validate both display modes, syntax highlighting and representative components.
Project-specific custom colors belong in config/CSS, not this registry.
