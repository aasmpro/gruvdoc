# Dracula

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "dracula"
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
| `dracula` | dark |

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

### dracula

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#d14646;color:#000000"><code>#d14646</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#ff5555;color:#000000"><code>#ff5555</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ff7474;color:#000000"><code>#ff7474</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#42cd65;color:#000000"><code>#42cd65</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#50fa7b;color:#000000"><code>#50fa7b</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#70fb93;color:#000000"><code>#70fb93</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c6cd73;color:#000000"><code>#c6cd73</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f1fa8c;color:#000000"><code>#f1fa8c</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f4fba1;color:#000000"><code>#f4fba1</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#9b79cc;color:#000000"><code>#9b79cc</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#bd93f9;color:#000000"><code>#bd93f9</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#c9a6fa;color:#000000"><code>#c9a6fa</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#d163a2;color:#000000"><code>#d163a2</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#ff79c6;color:#000000"><code>#ff79c6</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#ff91d0;color:#000000"><code>#ff91d0</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#72bfcf;color:#000000"><code>#72bfcf</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#8be9fd;color:#000000"><code>#8be9fd</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#a0edfd;color:#000000"><code>#a0edfd</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d19759;color:#000000"><code>#d19759</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffb86c;color:#000000"><code>#ffb86c</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffc586;color:#000000"><code>#ffc586</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#505d86;color:#ffffff"><code>#505d86</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#6272a4;color:#ffffff"><code>#6272a4</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#7e8bb4;color:#000000"><code>#7e8bb4</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#191a21;color:#ffffff"><code>#191a21</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#21222c;color:#ffffff"><code>#21222c</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#282a36;color:#ffffff"><code>#282a36</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#343746;color:#ffffff"><code>#343746</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#424450;color:#ffffff"><code>#424450</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#44475a;color:#ffffff"><code>#44475a</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#6272a4;color:#ffffff"><code>#6272a4</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#ffffff;color:#000000"><code>#ffffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#fefefd;color:#000000"><code>#fefefd</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#fdfdfb;color:#000000"><code>#fdfdfb</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#fcfcf8;color:#000000"><code>#fcfcf8</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#fafaf6;color:#000000"><code>#fafaf6</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f9f9f4;color:#000000"><code>#f9f9f4</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f8f8f2;color:#000000"><code>#f8f8f2</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [dracula source](https://raw.githubusercontent.com/dracula/vim/c689958744a93851b870e17ede7e9cbd28bc7cf8/autoload/dracula.vim); bundled license: `dracula-vim-license.txt`.
