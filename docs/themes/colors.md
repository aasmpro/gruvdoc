---
icon: lucide/pipette
---

# Colors

DeltaDocs includes 55 [named schemes](index.md) across 21 families.
Select a palette with `theme.palette.scheme`; for example, `catppuccin-mocha`
or `gruvbox`. Every scheme uses the same hue names, numbered neutral scales,
and explicit neutral colors. There is no separate palette `variant` field.

Set the palette in `deltadocs.toml`. `black` (`#000000`) and `white` (`#ffffff`)
are defined globally, independently of the selected palette. They are available
for all color settings and diagrams, including in the picker.

Hue names use the `dark-` prefix for dark shades, the plain name for base colors,
and the `light-` prefix for light shades:
`dark-red`, `red`, `light-red`, and likewise for green, yellow, blue, purple, aqua,
and orange. Values follow the selected scheme and display mode.
Gruvbox retains its existing values in both modes. Its gray colors follow the
same naming: `dark-gray` is `dark-6`, `gray` is `#928374`, and `light-gray` is `light-6`.
Neutral scales use `dark-0`–`dark-6` and `light-0`–`light-6`.
Use explicit dark/light pairs when neutral colors should change with the display mode.
The former `bg0`–`bg6` and `fg0`–`fg6` aliases and their CSS classes have been
removed. Replace them with explicit neutral names. For example, replace a
mode-relative background with `background = { dark = "dark-0", light = "light-0" }`.
For Markdown, use classes such as `.color-light-1` or `.bg-color-dark-1`.
Dark/light tables select their entry using the display mode. Diagrams using
`"inherit"` follow the resolved primary and accent colors.

## Display modes

The header toggle controls the display mode. `theme.surface_mode` controls translucent
or opaque surfaces.

Set `mode = "auto"` under `[theme]` to follow the system display preference (the default),
or choose `"dark"` or `"light"` for the initial display mode. The header toggle
saves the visitor’s choice, which takes precedence over this default.

The defaults follow the system and let visitors switch modes:

```toml
[theme]
mode = "auto"
switchable = true
surface_mode = "translucent"
```

`mode` accepts `"auto"`, `"dark"`, or `"light"`. With `"auto"`, system preference
changes update the page until the visitor chooses a mode with the toggle.
`switchable` accepts `true` or `false` and defaults to `true`.

To keep the site dark, hide the toggle, and ignore saved visitor choices:

```toml
[theme]
mode = "dark"
switchable = false
```

With `mode = "auto"`, a non-switchable site still follows system preference changes.

Choose separate schemes for each display mode:

```toml
[theme.palette]
scheme = { dark = "catppuccin-mocha", light = "catppuccin-latte" }
```

Both mode keys are required. A single name such as `scheme = "gruvbox"`
uses that scheme in both modes. Each `[[theme.palette]]` entry supports the
same format. The header toggle applies the scheme for the selected mode.

`primary`, `accent`, `background`, and `text` accept a single palette color
name or hex color for both modes, or a table with `dark` and `light` values.
Both keys are required when supplying a mode table. Diagram colors accept a
shared list, `"inherit"`, or a mode table containing lists (or `"inherit"`).

```toml
[theme.palette]
scheme = "gruvbox"
primary = { dark = "light-blue", light = "dark-blue" }
accent = "dark-orange"
# Optional overrides; omit to use the scheme defaults:
# background = { dark = "dark-0", light = "light-0" }
# text = { dark = "light-1", light = "dark-1" }
diagram = { dark = ["light-blue", "light-green"], light = ["dark-blue", "dark-green"] }
diagram_mode = "strict"
```

Omitting `background` and `text` uses the selected scheme’s colors in each
display mode. DeltaDocs does not add background or text overrides by default.
A shared value such as `background = "#ffffff"` applies in both modes. Background
also controls the footer; text supplies the base text color for content, code,
and footer. Syntax highlighting retains its own colors. Mode colors update with
the header toggle; diagrams refresh their SVG colors in place without reloading
the page.
`diagram_mode` remains a shared setting. Per-diagram `palette`
overrides also accept dark/light tables.

```toml
[theme.palette]
scheme = "gruvbox"
primary = "dark-green"
accent = "dark-green"
```

See the [complete Gruvbox palette](gruvbox.md) for
color names, exact RGB values, and swatches.

Diagrams use `primary` and `accent` first, skipping duplicates.
When more colors are needed, they continue through the remaining base colors:
dark-red, dark-green, dark-yellow, dark-blue, dark-purple, dark-aqua, dark-orange, then dark-gray. The same order applies
to the base shades, then the light shades. Explicitly configured colors keep their
listed order.

Set `primary = "black"` to use black for primary text and highlights.
Background and text keep the selected scheme’s defaults.

!!! note
    The scheme, primary, and accent CSS files are in `src/deltadocs/overrides/assets/stylesheets/`.

## Code color schemes

Choose code colors independently of the page palette with `code`:

```toml
[theme.palette]
scheme = "gruvbox"
code = { dark = "catppuccin-mocha", light = "catppuccin-latte" }
```

Each value accepts a [bundled scheme name](index.md) or `"inherit"`. Both `dark`
and `light` are required in a mode table. A shared string, such as
`code = "gruvbox"`, selects that scheme for both display modes.

Omit `code` or set `code = "inherit"` to preserve the site's existing code
colors and tint behavior. You can also inherit in just one mode:

```toml
[theme.palette]
code = { dark = "dracula", light = "inherit" }
```

An explicit code scheme sets code background, base text, and syntax token colors
from that scheme's resolved display mode. These colors bypass `colored_bg_tint`
and `colored_fg_tint`; page and diagram colors keep their existing settings.
DeltaDocs maps palette colors to syntax tokens, so the result does not reproduce
an editor's syntax theme. Schemes without a native version of the selected mode
use the same adapted colors as site palettes.

Each `[[theme.palette]]` entry can specify its own `code` value. Add the key to
your existing palette table rather than declaring the table again.

## Background tints

Primary surfaces use a 15% color contribution by default; admonitions use 10%.
Configure their strength with [background and foreground tints](#background-and-foreground-tints).
The background mix uses the original primary color, independently of its
foreground tint:

```css
--md-primary-fg-color--transparent: color-mix(
  in srgb,
  var(--deltadocs-primary-color) var(--deltadocs-colored-bg-tint, 15%),
  transparent
);
```

Opaque mode blends supported surfaces against the page color instead of
transparency. Diagram fills blend against the original page color, while the
diagram canvas remains transparent.

## Palette

The selected scheme provides native dark and light neutral anchors. Their RGB
values are preserved in both display modes. DeltaDocs interpolates only missing
numbered levels and derives `dark-` / `light-` hue shades using our naming patterns. Native hue
base values are also preserved. Contrast adjustments apply to default UI colors,
not to named palette variables. Explicit overrides keep the selected color. Use `--color-blue`
or `--color-light-blue` in CSS; derive transparency where it is needed:

```css
.example {
    background: color-mix(in srgb, var(--color-blue) var(--deltadocs-colored-bg-tint, 15%), transparent);
}
```

There are no separate RGBA color names. Variables follow the selected palette
and display mode. See [themes](index.md) for all scheme identifiers and palette tables. Generated neutral cells are
marked individually; [source audit](../contributing/palette-sources.md) records the
checked native anchors.

## Using colors in content

Use `.color-<name>` for text or `.bg-color-<name>` for backgrounds, with
the exact palette name. Paragraph attributes go on the next line, using the
enabled Attribute List extension:

=== "Preview"

    This text uses dark blue.
    { .color-dark-blue }

    This text uses neutral blue.
    { .color-blue }

    This text uses light blue.
    { .color-light-blue }

    This text has a light aqua background.
    { .bg-color-light-aqua }

=== "Code"

    ``` markdown
    This text uses dark blue.
    { .color-dark-blue }

    This text uses neutral blue.
    { .color-blue }

    This text uses light blue.
    { .color-light-blue }

    This text has a light aqua background.
    { .bg-color-light-aqua }
    ```

These classes are defined in `src/deltadocs/overrides/assets/stylesheets/styles.css`. For example:

```css
.color-dark-red {
  color: color-mix(in srgb, var(--color-dark-red) var(--deltadocs-colored-fg-tint, 100%), transparent);
}
.bg-color-dark-red {
  background-color: color-mix(in srgb, var(--color-dark-red) var(--deltadocs-colored-bg-tint, 100%), transparent);
}
```

## Transparency

Translucent backgrounds are enabled by default. To use opaque backgrounds,
set `surface_mode` to `"opaque"` under `[theme]` in `deltadocs.toml`:

```toml
[theme]
surface_mode = "opaque"
```

This makes the header, search panel, menus, back-to-top button, notifications,
and surfaces using the shared primary/accent tints opaque. Tints are blended
with the active page background. Surface mode is independent of
`colored_fg_tint`, hover behavior, and animations.

Set `surface_mode = "translucent"` or omit it to keep the default transparency.

## Admonitions

See [admonition configuration](../authoring/components/admonitions.md#configuration) for shared colors, per-type colors, and icons.

## Diagram configuration

See [diagram settings](../authoring/components/diagrams.md#diagram-configuration).

## Per-diagram overrides

See [diagram settings](../authoring/components/diagrams.md#override-a-diagram-type).

## Native Mermaid settings

See [diagram settings](../authoring/components/diagrams.md#native-mermaid-settings).

## Background and foreground tints

Set independent background and foreground strengths under `[theme.palette]`:

```toml
[theme]
surface_mode = "opaque"

[theme.palette]
colored_bg_tint = { dark = 20, light = 10 }
colored_fg_tint = 100
```

| Setting in `theme.palette` | Applies to | When omitted |
| --- | --- | --- |
| `colored_bg_tint` | Colored surfaces: header, code, buttons, primary navigation highlights, cards, admonitions, selections, and diagram fills/legends. | `100`. |
| `colored_fg_tint` | Palette-colored foreground accents: links, syntax colors, icons, explicit border colors, and diagram strokes. | `100`; does not inherit the background tint. |
| `diagram_colored_bg_tint` | Diagram fills and legend swatches only. | Inherits `colored_bg_tint`, whose default is `100`. |
| `diagram_colored_fg_tint` | Diagram foreground accents, icons, explicit border colors, and strokes only. | Inherits `colored_fg_tint`, whose default is `100`. |

Each setting accepts a finite number from `0` to `100`, including decimals,
or a table containing both `dark` and `light`. Strings such as `"15%"`,
booleans, incomplete tables, and extra table keys are invalid. The percentage
is the amount of original color: `15` means 15% color, `100` keeps the full
color, and an explicit `0` removes the color contribution rather than inheriting.
For an opaque surface or diagram fill, `0` leaves the page-color blend base.

The base `text` and page `background` retain their palette values. Ordinary
text and diagram labels use that unchanged text color. Admonition icons follow
their title text. A border with no explicit color also follows text unchanged.
Foreground and background accents use independent copies of the original
palette color, so the two tint percentages are not multiplied together.

Override just diagram tints in the same palette table:

```toml
[theme.palette]
colored_bg_tint = 15
colored_fg_tint = 100
diagram_colored_bg_tint = { dark = 25, light = 10 }
diagram_colored_fg_tint = 80
```

Foreground accents mix with transparency. Surface backgrounds mix with
transparency or the page color according to their existing surface mode;
admonitions keep their translucent fills. Diagram backgrounds always blend
against the original page color. Comments and notes keep the active text
color and use italic text.

Each `[[theme.palette]]` entry can set its own tint values. Switching palettes
selects that entry's values, and the documentation playground inherits the
configured palette's tints when previewing another theme. User CSS that reads
raw `--color-*` values chooses its own mixing; the built-in `color-*` and
`bg-color-*` utility classes apply the foreground and background settings.

Selected text keeps its original foreground color; its selection background
uses the primary background tint. Diagram overrides leave site UI tints alone.
See [site borders](customization.md#set-site-borders) for border color inheritance
and [appearance migration](../setup/migration.md#update-appearance-settings)
for the final setting names.

Explicit diagram `themeVariables` retain their precedence over generated tints.
