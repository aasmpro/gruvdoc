# Solarized

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "solarized-dark"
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
| `solarized-dark` | dark |
| `solarized-light` | light |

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

### solarized-dark

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#b42927;color:#ffffff"><code>#b42927</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#dc322f;color:#ffffff"><code>#dc322f</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#e25754;color:#000000"><code>#e25754</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#6d7d00;color:#000000"><code>#6d7d00</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#859900;color:#000000"><code>#859900</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#9bab2e;color:#000000"><code>#9bab2e</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#947000;color:#ffffff"><code>#947000</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#b58900;color:#000000"><code>#b58900</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#c29e2e;color:#000000"><code>#c29e2e</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#1f72ac;color:#ffffff"><code>#1f72ac</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#268bd2;color:#000000"><code>#268bd2</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#4da0da;color:#000000"><code>#4da0da</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#595da1;color:#ffffff"><code>#595da1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#6c71c4;color:#000000"><code>#6c71c4</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#868bcf;color:#000000"><code>#868bcf</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#22847d;color:#000000"><code>#22847d</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#2aa198;color:#000000"><code>#2aa198</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#50b2ab;color:#000000"><code>#50b2ab</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#a63e12;color:#ffffff"><code>#a63e12</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#cb4b16;color:#ffffff"><code>#cb4b16</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#d46b40;color:#000000"><code>#d46b40</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#53656b;color:#ffffff"><code>#53656b</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#657b83;color:#000000"><code>#657b83</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#819399;color:#000000"><code>#819399</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#002b36;color:#ffffff"><code>#002b36</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#04303c;color:#ffffff"><code>#04303c</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#073642;color:#ffffff"><code>#073642</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#30525c;color:#ffffff"><code>#30525c</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#586e75;color:#ffffff"><code>#586e75</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#5e747c;color:#ffffff"><code>#5e747c</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#657b83;color:#000000"><code>#657b83</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fdf6e3;color:#000000"><code>#fdf6e3</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f6efdc;color:#000000"><code>#f6efdc</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#eee8d5;color:#000000"><code>#eee8d5</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#c0c4bb;color:#000000"><code>#c0c4bb</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#93a1a1;color:#000000"><code>#93a1a1</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#8b9a9c;color:#000000"><code>#8b9a9c</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#839496;color:#000000"><code>#839496</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### solarized-light

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#b42927;color:#ffffff"><code>#b42927</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#dc322f;color:#ffffff"><code>#dc322f</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#e25754;color:#000000"><code>#e25754</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#6d7d00;color:#000000"><code>#6d7d00</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#859900;color:#000000"><code>#859900</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#9bab2e;color:#000000"><code>#9bab2e</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#947000;color:#ffffff"><code>#947000</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#b58900;color:#000000"><code>#b58900</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#c29e2e;color:#000000"><code>#c29e2e</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#1f72ac;color:#ffffff"><code>#1f72ac</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#268bd2;color:#000000"><code>#268bd2</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#4da0da;color:#000000"><code>#4da0da</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#595da1;color:#ffffff"><code>#595da1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#6c71c4;color:#000000"><code>#6c71c4</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#868bcf;color:#000000"><code>#868bcf</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#22847d;color:#000000"><code>#22847d</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#2aa198;color:#000000"><code>#2aa198</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#50b2ab;color:#000000"><code>#50b2ab</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#a63e12;color:#ffffff"><code>#a63e12</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#cb4b16;color:#ffffff"><code>#cb4b16</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#d46b40;color:#000000"><code>#d46b40</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#6b797b;color:#000000"><code>#6b797b</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#839496;color:#000000"><code>#839496</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#99a7a9;color:#000000"><code>#99a7a9</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#002b36;color:#ffffff"><code>#002b36</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#04303c;color:#ffffff"><code>#04303c</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#073642;color:#ffffff"><code>#073642</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#30525c;color:#ffffff"><code>#30525c</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#586e75;color:#ffffff"><code>#586e75</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#5e747c;color:#ffffff"><code>#5e747c</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#657b83;color:#000000"><code>#657b83</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fdf6e3;color:#000000"><code>#fdf6e3</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f6efdc;color:#000000"><code>#f6efdc</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#eee8d5;color:#000000"><code>#eee8d5</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#c0c4bb;color:#000000"><code>#c0c4bb</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#93a1a1;color:#000000"><code>#93a1a1</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#8b9a9c;color:#000000"><code>#8b9a9c</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#839496;color:#000000"><code>#839496</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [solarized-dark source](https://raw.githubusercontent.com/altercation/solarized/62f656a02f93c5190a8753159e34b385588d5ff3/vim-colors-solarized/colors/solarized.vim).
