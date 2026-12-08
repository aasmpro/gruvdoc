# Themes

Set `theme.name = "deltadocs"` and choose a palette directly with
`theme.palette.scheme`. Named palettes are standalone schemes; no separate
palette `variant` setting is used. Gruvbox is a single `gruvbox` scheme.

## Configuration

```toml
[theme.palette]
scheme = "catppuccin-mocha"
primary = "blue"
accent = { dark = "light-purple", light = "purple" }
diagram = ["blue", "green", "orange"]
```

Only `scheme` is required. Omit primary and accent to use the scheme defaults.
All schemes use our color naming patterns: `dark-blue`, `blue`, `light-blue`,
numbered neutral scales (`dark-0`–`dark-6`, `light-0`–`light-6`), and display-relative
`bg*` and `fg*` names. Black and white are defined globally. Native neutral
anchors are preserved, with only missing levels generated. Hue shades are derived.
Transparency uses `color-mix()`.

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

The light/dark control keeps the selected scheme. A native dark UI theme can
still provide native light neutral colors for text and highlights. Those colors
are used for its light scale; absence of a light UI theme does not mean absence
of light colors. Dark and light neutral scales remain the same when switching
UI mode. Only missing intermediate levels are generated.

The native-display-mode column describes the source theme’s UI styles, not which
neutral colors it contains. See the [source audit](../reference/palette-audit.md)
for the checked mappings and generated-level counts.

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

Family pages list exact identifiers and show each scheme's native colors once.
Pinned source and license metadata ship under `resources/palettes`; builds do not
download color data. See [customization](../customization/index.md) and
[color settings](../docs/colors.md) for surface modes and overrides.
