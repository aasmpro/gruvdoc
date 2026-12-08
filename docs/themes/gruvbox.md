# Gruvbox

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "gruvbox"
# Optional overrides use DeltaDocs names or hex values:
# primary = "blue"
# accent = { dark = "light-purple", light = "purple" }
# background = "bg0"
# text = "fg0"
# diagram = ["blue", "green", "orange"]
```

## Schemes

| Scheme identifier | Native display modes |
| --- | --- |
| `gruvbox` | dark, light |

There is no palette `variant` setting. Choose a scheme identifier from the table.
Dark and light neutral colors come from the selected palette’s own sources and
are kept unchanged in both display modes. The light/dark toggle selects the UI
appearance; it does not select another palette. Missing intermediate neutral
levels are generated and marked individually in the tables.

Explicit primary, accent, background, and text overrides take precedence over
scheme defaults. Black and white are global colors available with every scheme.
Hue shades use `dark-red`, `red`, and `light-red` (likewise for other hues and
gray). Neutral scales use `dark-0`–`dark-6` and `light-0`–`light-6`;
`bg0`–`bg6` and `fg0`–`fg6` follow the active display mode.

<!-- generated-palette:start -->
## Complete palette

Each scheme appears once. Hue tables use its native display modes;
both dark and light neutral scales use the scheme’s own source colors.
Native anchors are kept exact. Only missing intermediate levels are
interpolated and marked **generated**. These are colors before user overrides.

`black` (`#000000`) and `white` (`#ffffff`) are global colors, available
with every palette. They are omitted from these palette-specific tables.

### gruvbox

Native display modes: **dark, light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#9d0006;color:#ffffff"><code>#9d0006</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#cc241d;color:#ffffff"><code>#cc241d</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#fb4934;color:#000000"><code>#fb4934</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#79740e;color:#ffffff"><code>#79740e</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#98971a;color:#000000"><code>#98971a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b8bb26;color:#000000"><code>#b8bb26</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b57614;color:#000000"><code>#b57614</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#d79921;color:#000000"><code>#d79921</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fabd2f;color:#000000"><code>#fabd2f</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#076678;color:#ffffff"><code>#076678</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#458588;color:#000000"><code>#458588</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#83a598;color:#000000"><code>#83a598</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#8f3f71;color:#ffffff"><code>#8f3f71</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#b16286;color:#000000"><code>#b16286</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d3869b;color:#000000"><code>#d3869b</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#427b58;color:#ffffff"><code>#427b58</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#689d6a;color:#000000"><code>#689d6a</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#8ec07c;color:#000000"><code>#8ec07c</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#af3a03;color:#ffffff"><code>#af3a03</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#d65d0e;color:#000000"><code>#d65d0e</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#fe8019;color:#000000"><code>#fe8019</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#7c6f64;color:#ffffff"><code>#7c6f64</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#928374;color:#000000"><code>#928374</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a89984;color:#000000"><code>#a89984</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1d2021;color:#ffffff"><code>#1d2021</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#282828;color:#ffffff"><code>#282828</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#32302f;color:#ffffff"><code>#32302f</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#3c3836;color:#ffffff"><code>#3c3836</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#504945;color:#ffffff"><code>#504945</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#665c54;color:#ffffff"><code>#665c54</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#7c6f64;color:#ffffff"><code>#7c6f64</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#f9f5d7;color:#000000"><code>#f9f5d7</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#fbf1c7;color:#000000"><code>#fbf1c7</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#f2e5bc;color:#000000"><code>#f2e5bc</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#ebdbb2;color:#000000"><code>#ebdbb2</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#d5c4a1;color:#000000"><code>#d5c4a1</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#bdae93;color:#000000"><code>#bdae93</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#a89984;color:#000000"><code>#a89984</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [gruvbox source](https://raw.githubusercontent.com/morhetz/gruvbox/ef8864bb42bf244f0295d1c5a403b27e3d139695/colors/gruvbox.vim).
