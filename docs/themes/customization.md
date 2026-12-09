---
icon: lucide/paintbrush
---

# Customization

Choose an [included theme](index.md), then customize its
[colors](colors.md), [diagrams](../authoring/components/diagrams.md#diagram-configuration), [fonts](fonts.md),
[footer](footer.md), [icon set](../authoring/components/icons-and-emojis.md#default-icon-set),
or [admonitions](../authoring/components/admonitions.md).
These settings do not require copying the theme.

For changes beyond those settings, add assets or override templates below.

## Choose a scheme

Choose from the [included themes](index.md) or try the
[playground](playground.md).

## Set site borders

Configure borders for site surfaces under `theme.style`:

```toml
[theme.style]
border = { size = "1px", color = "primary", radius = "0.3rem" }
diagram_border = { size = "0.5px" }
```

`border` defaults to `{ size = "0", radius = "0.2rem" }`. An omitted
`color` follows the active palette's text color without applying a tint.
Set `color` to a palette name, hex value, `primary`, `accent`, or `background`
to override it. Explicit border colors use the applicable foreground tint.
`color = "foreground"` is invalid; omit the key to follow text.

| Field | Accepted values | Default |
| --- | --- | --- |
| `size` | Non-negative CSS length string, such as `"0"`, `"1px"`, or `"0.025rem"`. | `"0"` |
| `color` | Palette name, `primary`, `accent`, `background`, or a hex color (`#RGB`, `#RGBA`, `#RRGGBB`, `#RRGGBBAA`). | Active text color when omitted. |
| `radius` | Non-negative CSS length string, such as `"0.2rem"`, or a percentage. | `"0.2rem"` |

Use literal length values; numeric sizes and CSS functions such as `calc()`
are not accepted. Border fields use shared values rather than dark/light tables. Palette color
names resolve against the active scheme and display mode. Radius applies to
UI surfaces; visible borders apply to colored fills, with the table and tab
content exceptions below. Keyboard focus outlines keep their own styling.

| Surface | Border and radius behavior |
| --- | --- |
| Header | Bottom border only; square corners. |
| Filled buttons, cards, admonitions, code | Configured border and radius. Outline buttons keep their variant styling. |
| Navigation | Borders on primary active, hovered, or focused links and repository cards. Transparent links and table-of-contents links do not get global borders. |
| Content tabs | Label row has rounded top corners. Content has side and bottom borders, no top border, and rounded bottom corners. |
| Code blocks inside tabs | No border or radius, including filename bars and line-number gutters. Code stays flush with the panel, scrolls inside it, and is clipped at the panel's bottom corners. Other tab content has side spacing. |
| Data tables | Full outer border and single internal row/column separators. Header and bottom cell corners fit inside the table radius. Code line-number tables are excluded. |
| Search | The colored filter panel gets the border; the main page-colored panel does not. Search controls use the shared radius. |
| Notifications and tooltips | Colored notifications receive the border. Page-colored tooltips receive the radius without a global border. |
| Transparent wrappers, page backgrounds, and diagram scroll containers | Shared radius, without an added global border. |

### Override diagram borders

`diagram_border` inherits each omitted field from `border`. The example above
uses `0.5px` diagram borders with the site's primary color and `0.3rem` radius.
Omit `diagram_border` to inherit all three fields, or explicitly set
`size = "0"` to remove diagram borders while keeping site borders.

The order is site `border`, then shared `diagram_border`, then per-type
settings such as `[theme.diagrams.flowchart].border`. Diagram radius applies
to rectangular main shapes; circles and custom path geometry keep their shape.
Axes, connectors, and structural section boundaries retain their own styling.
See [diagram settings](../authoring/components/diagrams.md#diagram-settings).

The older `[theme.diagrams].border` is accepted as a compatibility fallback:
it overrides inherited site fields, while `theme.style.diagram_border` takes
precedence over it. Move shared diagram settings to `theme.style` for new
configurations; see [appearance migration](../setup/migration.md#update-appearance-settings).

## Add CSS and JavaScript

Paths are relative to the documentation directory. Create the files before adding them to the config:

```toml
[project]
extra_css = ["assets/custom.css"]
extra_javascript = ["assets/custom.js"]
```

Use the palette's `--color-*` variables and documented `color-*` / `bg-color-*` classes. Scripts that attach page controls must also handle instant navigation, rather than running only on the first page load.

## Override templates

```toml
[theme]
custom_dir = "overrides"
```

This path is relative to the config. Put only your changed templates there. The installed package continues supplying other templates and assets. Packaged overrides include the header, navigation, search, logo, footer, copyright, admonition styling, and surface mode.

Run `uv run deltadocs export theme overrides` to inspect or maintain a full copy in a new directory. An exported copy does not receive package updates automatically. Compare it with the package after upgrades. Keep icon files under `.icons/` in your override directory and refer to them without the `.svg` suffix.
