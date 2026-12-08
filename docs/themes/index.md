# Themes

Choose a color scheme with `theme.palette.scheme`. Gruvbox is the default.

## Configuration

```toml
[theme.palette]
scheme = "catppuccin-mocha"
primary = "blue"
accent = { dark = "light-purple", light = "purple" }
diagram = ["blue", "green", "orange"]
```

Set `theme.name = "deltadocs"` when using these palettes. Overrides are optional
and accept color names or hex values; omit them to use scheme defaults.
All schemes use our color naming patterns: `dark-blue`, `blue`, `light-blue`,
numbered neutral scales (`dark-0`–`dark-6`, `light-0`–`light-6`), and display-relative
`bg0`–`bg6` and `fg0`–`fg6` names that follow the display mode.
`black` (`#000000`) and `white` (`#ffffff`) are available with every scheme
and omitted from the family tables. See [color settings](../guides/customization/colors.md)
for background, text, and transparency options.

Use **Apply** beside a scheme below or on its family page to preview it across these
docs. Your browser remembers the preview; **Reset** in the activation toast restores the
configured site palette. The light/dark toggle still works. This does not
change your `deltadocs.toml`.

Try the [theme playground](playground.md) to preview colors, typography, and icons.

## Available schemes

| Family | Scheme identifier | Native display modes |
| --- | --- | --- |
| [Gruvbox](gruvbox.md) | `gruvbox` | dark, light |
| [Catppuccin](catppuccin.md) | `catppuccin-mocha` | dark |
| [Catppuccin](catppuccin.md) | `catppuccin-macchiato` | dark |
| [Catppuccin](catppuccin.md) | `catppuccin-frappe` | dark |
| [Catppuccin](catppuccin.md) | `catppuccin-latte` | light |
| [Tokyo Night](tokyo-night.md) | `tokyo-night` | dark |
| [Tokyo Night](tokyo-night.md) | `tokyo-night-storm` | dark |
| [Tokyo Night](tokyo-night.md) | `tokyo-night-moon` | dark |
| [Tokyo Night](tokyo-night.md) | `tokyo-night-day` | light |
| [Dracula](dracula.md) | `dracula` | dark |
| [Nord](nord.md) | `nord-dark` | dark |
| [Nord](nord.md) | `nord-light` | light |
| [One Dark](one-dark.md) | `one-dark` | dark |
| [One Dark](one-dark.md) | `one-light` | light |
| [Monokai](monokai.md) | `monokai` | dark |
| [Solarized](solarized.md) | `solarized-dark` | dark |
| [Solarized](solarized.md) | `solarized-light` | light |
| [Rosé Pine](rose-pine.md) | `rose-pine-main` | dark |
| [Rosé Pine](rose-pine.md) | `rose-pine-moon` | dark |
| [Rosé Pine](rose-pine.md) | `rose-pine-dawn` | light |
| [Everforest](everforest.md) | `everforest-medium` | dark, light |
| [Everforest](everforest.md) | `everforest-hard` | dark, light |
| [Everforest](everforest.md) | `everforest-soft` | dark, light |
| [Ayu](ayu.md) | `ayu-dark` | dark |
| [Ayu](ayu.md) | `ayu-mirage` | dark |
| [Ayu](ayu.md) | `ayu-light` | light |
| [Kanagawa](kanagawa.md) | `kanagawa-wave` | dark |
| [Kanagawa](kanagawa.md) | `kanagawa-dragon` | dark |
| [Kanagawa](kanagawa.md) | `kanagawa-lotus` | light |
| [GitHub](github.md) | `github-dark` | dark |
| [GitHub](github.md) | `github-light` | light |
| [GitHub](github.md) | `github-dimmed` | dark |
| [Material Theme](material.md) | `material` | dark |
| [Material Theme](material.md) | `material-darker` | dark |
| [Material Theme](material.md) | `material-palenight` | dark |
| [Material Theme](material.md) | `material-lighter` | light |
| [Material Theme](material.md) | `material-ocean` | dark |
| [Palenight](palenight.md) | `palenight` | dark |
| [Horizon](horizon.md) | `horizon-dark` | dark |
| [Horizon](horizon.md) | `horizon-light` | light |
| [Tomorrow](tomorrow.md) | `tomorrow-night` | dark |
| [Tomorrow](tomorrow.md) | `tomorrow-night-eighties` | dark |
| [Tomorrow](tomorrow.md) | `tomorrow-light` | light |
| [Tomorrow](tomorrow.md) | `tomorrow-night-blue` | dark |
| [Tomorrow](tomorrow.md) | `tomorrow-night-bright` | dark |
| [Nightfox](nightfox.md) | `nightfox` | dark |
| [Nightfox](nightfox.md) | `duskfox` | dark |
| [Nightfox](nightfox.md) | `nordfox` | dark |
| [Nightfox](nightfox.md) | `terafox` | dark |
| [Nightfox](nightfox.md) | `carbonfox` | dark |
| [Nightfox](nightfox.md) | `dayfox` | light |
| [Nightfox](nightfox.md) | `dawnfox` | light |
| [Doom One](doom-one.md) | `doom-one` | dark, light |
| [SynthWave ’84](synthwave-84.md) | `synthwave-84` | dark |
| [Night Owl](night-owl.md) | `night-owl` | dark, light |

## Display modes

The light/dark control changes the display mode while keeping the selected
scheme. Each scheme provides both dark and light neutral scales. Source colors
stay exact; missing neutral levels are interpolated and marked **generated**
in the palette tables.

“Native display modes” lists the source theme’s UI styles. A dark-only source
can still supply light neutral colors. See the [source audit](../contributing/palette-audit.md)
for mappings and generated levels.

## Palette arrays

Each entry selects its own scheme. Media queries and native toggle settings
are preserved:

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

The native palette selector chooses the scheme; the DeltaDocs light/dark control
chooses its display mode. Pages containing Mermaid diagrams reload when either
setting changes so diagram colors are regenerated.

## Updating existing configs

Replace `scheme = "catppuccin"` plus `variant = "mocha"` with
`scheme = "catppuccin-mocha"` and remove `variant`. Gruvbox keeps
`scheme = "gruvbox"` without a contrast-variant setting. Old palette `variant`
fields produce a config error rather than being ignored.

Pinned source and license metadata ship under `resources/palettes`; builds do not
download color data. See [customization](../guides/customization/index.md) and
[color settings](../guides/customization/colors.md) for surface modes and overrides.
