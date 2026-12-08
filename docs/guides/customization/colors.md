# Colors

DeltaDocs includes 55 [named schemes](../../themes/index.md) across 21 families.
Select a palette with `theme.palette.scheme`; for example, `catppuccin-mocha`
or `gruvbox`. Every scheme uses the same hue names, numbered neutral scales,
and display-relative colors. There is no separate palette `variant` field.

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
`bg0`–`bg6` and `fg0`–`fg6` adapt to the display mode.
Dark/light tables select their entry using the display mode. Diagrams using
`"inherit"` follow the resolved primary and accent colors.

The header toggle controls the display mode. `theme.mode` controls translucent
or opaque surfaces.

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
# background = "bg0"
# text = "fg1"
diagram = { dark = ["light-blue", "light-green"], light = ["dark-blue", "dark-green"] }
diagram_mode = "strict"
```

Omitting `background` and `text` uses the selected scheme’s colors in each
display mode. DeltaDocs does not add background or text overrides by default.
A shared value such as `background = "#ffffff"` applies in both modes. Background
also controls the footer; text supplies the base text color for content, code,
and footer. Syntax highlighting retains its own colors. Mode colors update with
the header toggle; pages containing diagrams reload to rebuild their SVG colors.
`scheme` and `diagram_mode` remain shared settings. Per-diagram `palette`
overrides also accept dark/light tables.

```toml
[theme.palette]
scheme = "gruvbox"
primary = "dark-green"
accent = "dark-green"
```

See the [complete Gruvbox palette](../../themes/gruvbox.md#complete-palette) for
color names, exact RGB values, and swatches.

Diagrams use `primary` and `accent` first, skipping duplicates.
When more colors are needed, they continue through the remaining base colors:
dark-red, dark-green, dark-yellow, dark-blue, dark-purple, dark-aqua, dark-orange, then dark-gray. The same order applies
to the base shades, then the light shades. Explicitly configured colors keep their
listed order.

!!! quote "Black theme"
    You can also use `primary = "black"`. This preset uses black for primary text and highlights. Background and text inherit the Gruvbox scheme unless explicitly overridden.

!!! note
    The scheme, primary, and accent CSS files are in `src/deltadocs/overrides/assets/stylesheets/`.

## Background tints

Active primary navigation items, table headers, and palette samples
use the primary color at 15% opacity through
`--md-primary-fg-color--transparent`:

```css
--md-primary-fg-color--transparent: color-mix(in srgb, var(--md-primary-fg-color) 15%, transparent);
```

The header uses the same 15% primary tint mixed with the page background for an opaque color.

Accent tints remain at 10%. Mermaid uses opaque 15% tints for diagram
shapes; the diagram canvas is transparent.

## Palette

The selected scheme provides native dark and light neutral anchors. Their RGB
values are preserved in both display modes. DeltaDocs interpolates only missing
numbered levels and derives `dark-` / `light-` hue shades using our naming patterns. Native hue
base values are also preserved. Contrast adjustments apply to default UI colors,
not to named palette variables. Explicit overrides keep the selected color. Use `--color-blue`
or `--color-light-blue` in CSS; derive transparency where it is needed:

```css
.example {
    background: color-mix(in srgb, var(--color-blue) 15%, transparent);
}
```

There are no separate RGBA color names. Variables follow the selected palette
and display mode. See [themes](../../themes/index.md) for all scheme identifiers and palette tables. Generated neutral cells are
marked individually; [source audit](../../contributing/palette-audit.md) records the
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
  color: var(--color-dark-red);
}
.bg-color-dark-red {
  background-color: var(--color-dark-red);
}
```

## Transparency

Translucent backgrounds are enabled by default. To use opaque backgrounds,
set `mode` to `"opaque"` under `[theme]` in `deltadocs.toml`:

```toml
[theme]
mode = "opaque"
```

This makes the header, search panel, menus, back-to-top button, notifications,
and surfaces using the shared primary/accent tints opaque. Tints are blended
with the page background to preserve their dark appearance. It does not change
icon opacity, hover effects, or animations.

Set `mode = "translucent"` or omit it to keep the default transparency.

## Admonitions

See [admonition configuration](../../components/admonitions.md#configuration) for shared colors, per-type colors, and icons.

## Diagram configuration

See [diagram settings](../../components/diagrams.md#diagram-configuration).

## Per-diagram overrides

See [diagram settings](../../components/diagrams.md#override-a-diagram-type).

## Native Mermaid settings

See [diagram settings](../../components/diagrams.md#native-mermaid-settings).
