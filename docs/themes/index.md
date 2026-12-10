---
icon: lucide/palette
---

```toml
[theme.palette]
scheme = "gruvbox"
primary = "blue"
accent = { dark = "light-purple", light = "purple" }
diagram = ["blue", "green", "orange"]
```

Set `theme.name = "deltadocs"` when using these palettes. Overrides are optional
and accept color names or hex values; omit them to use scheme defaults.
All schemes use our color naming patterns: `dark-blue`, `blue`, `light-blue`,
numbered neutral scales (`dark-0`–`dark-6`, `light-0`–`light-6`).
Use dark/light configuration pairs to select colors per display mode.
`black` (`#000000`) and `white` (`#ffffff`) are available with every scheme
and omitted from the family tables. See [color settings](colors.md)
for background, text, and transparency options.

Use **Apply** beside a scheme on its family page to preview it across these
docs. Your browser remembers the preview; **Reset** in the activation toast restores the
configured site palette. The light/dark toggle still works. This does not
change your `deltadocs.toml`.

Try the [theme playground](playground.md) to preview colors, typography, and icons.

## Customize with AI

[Install the DeltaDocs agent skill](../setup/agent-skill.md), then give your coding
assistant one of these prompts. Replace the bracketed details with your own.

=== "Match a design system"

    ```text
    Use the DeltaDocs skill to style this documentation site from my design system
    at [file, folder, or URL]. Match its colors, fonts, borders, and logo in light
    and dark modes. Use DeltaDocs settings first and add CSS only where needed.
    Check the result on mobile and desktop, then run a strict build. Summarize
    the changes and any design details that could not be matched.
    ```

=== "Create a look"

    ```text
    Use the DeltaDocs skill to create a theme for this documentation site.
    I want [a calm, minimal look], with [blue accents], [readable sans-serif text],
    and [subtle borders]. Support light and dark modes. Choose a bundled scheme
    as a starting point and use DeltaDocs settings first. Check readability on
    mobile and desktop, then run a strict build.
    ```

=== "Adjust the current theme"

    ```text
    Use the DeltaDocs skill to adjust this site's current theme: [make the
    backgrounds opaque, soften the accent colors, and use rounded borders].
    Keep the rest of the design. Check light and dark modes on mobile and
    desktop, then run a strict build and summarize what changed.
    ```

Include brand assets or a reference screenshot when available. Use the
[playground](playground.md) to explore preferences before asking for changes.

## Display modes

Use a dark/light table to choose a scheme for each display mode:

```toml
[theme.palette]
scheme = { dark = "catppuccin-mocha", light = "catppuccin-latte" }
```

Both keys are required. The header light/dark control applies the corresponding
scheme. A single name such as `scheme = "gruvbox"` uses the same scheme in both
modes. `theme.surface_mode` controls opaque or translucent surfaces separately.

Set `mode = "auto"` under `[theme]` to follow the system display preference (the default),
or choose `"dark"` or `"light"` for the initial display mode. The header toggle
saves the visitor’s choice, which takes precedence over this default.
Set `switchable = false` under `[theme]` to hide the button and ignore saved
choices. With `mode = "auto"`, the site still follows system preference changes.
See [display mode settings](colors.md#display-modes) for complete examples.

Diagrams refresh in place when the mode or palette changes. The page stays
loaded and keeps its scroll position; the existing diagram remains visible
until its replacement is ready.

Each scheme provides both dark and light neutral scales. Source colors
stay exact.

On family pages, “Good for” lists the source theme’s UI styles. A dark-only source
can still supply light neutral colors. See the [source audit](../contributing/palette-sources.md)
for mappings and generated levels.

## Palette arrays

Use palette arrays when each palette needs its own colors, media query, or
native toggle label and icon. For different light and dark schemes alone, use
the simpler [display mode configuration](#display-modes).

Each `[[theme.palette]]` starts a separate palette entry. This example selects
an entry using the system preference and adds a native toggle between them:

```toml
[[theme.palette]]
scheme = "catppuccin-mocha"
media = "(prefers-color-scheme: dark)"
toggle = { icon = "material/weather-sunny", name = "Switch to Latte" }

[[theme.palette]]
scheme = "catppuccin-latte"
media = "(prefers-color-scheme: light)"
toggle = { icon = "material/weather-night", name = "Switch to Mocha" }
```

Each entry accepts the same color and tint settings as a single palette, including
`scheme = { dark = "catppuccin-mocha", light = "catppuccin-latte" }`.

The native palette toggle selects an entry. The DeltaDocs light/dark control
selects the display mode within that entry. Mermaid diagrams refresh when either
changes without reloading the page.

Pinned source and license metadata ship under `resources/palettes`; builds do not
download color data. See [customization](customization.md) and
[color settings](colors.md) for surface modes and overrides.
