# Rosé Pine

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "rose-pine-main"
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
| `rose-pine-main` | dark |
| `rose-pine-moon` | dark |
| `rose-pine-dawn` | light |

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

### rose-pine-main

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c15b78;color:#000000"><code>#c15b78</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#eb6f92;color:#000000"><code>#eb6f92</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ef89a6;color:#000000"><code>#ef89a6</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#7a918d;color:#000000"><code>#7a918d</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#95b1ac;color:#000000"><code>#95b1ac</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#a8bfbb;color:#000000"><code>#a8bfbb</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#ca9e62;color:#000000"><code>#ca9e62</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f6c177;color:#000000"><code>#f6c177</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f8cc8f;color:#000000"><code>#f8cc8f</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#285f75;color:#ffffff"><code>#285f75</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#31748f;color:#ffffff"><code>#31748f</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#568da3;color:#000000"><code>#568da3</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a189bd;color:#000000"><code>#a189bd</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c4a7e7;color:#000000"><code>#c4a7e7</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#cfb7eb;color:#000000"><code>#cfb7eb</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#80aab1;color:#000000"><code>#80aab1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9ccfd8;color:#000000"><code>#9ccfd8</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#aed8df;color:#000000"><code>#aed8df</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c19a99;color:#000000"><code>#c19a99</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ebbcba;color:#000000"><code>#ebbcba</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#efc8c6;color:#000000"><code>#efc8c6</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#5a576e;color:#ffffff"><code>#5a576e</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#6e6a86;color:#ffffff"><code>#6e6a86</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#88859c;color:#000000"><code>#88859c</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#16141f;color:#ffffff"><code>#16141f</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#191724;color:#ffffff"><code>#191724</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#1f1d2e;color:#ffffff"><code>#1f1d2e</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#21202e;color:#ffffff"><code>#21202e</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#26233a;color:#ffffff"><code>#26233a</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#403d52;color:#ffffff"><code>#403d52</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#524f67;color:#ffffff"><code>#524f67</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#e0def4;color:#000000"><code>#e0def4</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#c5c3db;color:#000000"><code>#c5c3db</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#aba7c3;color:#000000"><code>#aba7c3</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#908caa;color:#000000"><code>#908caa</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#85819e;color:#000000"><code>#85819e</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#797592;color:#000000"><code>#797592</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#6e6a86;color:#ffffff"><code>#6e6a86</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### rose-pine-moon

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c15b78;color:#000000"><code>#c15b78</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#eb6f92;color:#000000"><code>#eb6f92</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ef89a6;color:#000000"><code>#ef89a6</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#7a918d;color:#000000"><code>#7a918d</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#95b1ac;color:#000000"><code>#95b1ac</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#a8bfbb;color:#000000"><code>#a8bfbb</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#ca9e62;color:#000000"><code>#ca9e62</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f6c177;color:#000000"><code>#f6c177</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f8cc8f;color:#000000"><code>#f8cc8f</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#337590;color:#ffffff"><code>#337590</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#3e8fb0;color:#000000"><code>#3e8fb0</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#61a3be;color:#000000"><code>#61a3be</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a189bd;color:#000000"><code>#a189bd</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c4a7e7;color:#000000"><code>#c4a7e7</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#cfb7eb;color:#000000"><code>#cfb7eb</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#80aab1;color:#000000"><code>#80aab1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9ccfd8;color:#000000"><code>#9ccfd8</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#aed8df;color:#000000"><code>#aed8df</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c07e7c;color:#000000"><code>#c07e7c</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ea9a97;color:#000000"><code>#ea9a97</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#eeacaa;color:#000000"><code>#eeacaa</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#5a576e;color:#ffffff"><code>#5a576e</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#6e6a86;color:#ffffff"><code>#6e6a86</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#88859c;color:#000000"><code>#88859c</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1f1d30;color:#ffffff"><code>#1f1d30</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#232136;color:#ffffff"><code>#232136</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#2a273f;color:#ffffff"><code>#2a273f</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#2a283e;color:#ffffff"><code>#2a283e</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#393552;color:#ffffff"><code>#393552</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#44415a;color:#ffffff"><code>#44415a</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#56526e;color:#ffffff"><code>#56526e</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#e0def4;color:#000000"><code>#e0def4</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#c5c3db;color:#000000"><code>#c5c3db</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#aba7c3;color:#000000"><code>#aba7c3</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#908caa;color:#000000"><code>#908caa</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#85819e;color:#000000"><code>#85819e</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#797592;color:#000000"><code>#797592</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#6e6a86;color:#ffffff"><code>#6e6a86</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### rose-pine-dawn

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#945164;color:#ffffff"><code>#945164</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#b4637a;color:#000000"><code>#b4637a</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#c27f92;color:#000000"><code>#c27f92</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#597570;color:#ffffff"><code>#597570</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#6d8f89;color:#000000"><code>#6d8f89</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#87a39e;color:#000000"><code>#87a39e</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c0812b;color:#000000"><code>#c0812b</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ea9d34;color:#000000"><code>#ea9d34</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#eeaf59;color:#000000"><code>#eeaf59</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#21566b;color:#ffffff"><code>#21566b</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#286983;color:#ffffff"><code>#286983</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#4f8499;color:#000000"><code>#4f8499</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#76648b;color:#ffffff"><code>#76648b</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#907aa9;color:#000000"><code>#907aa9</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#a492b8;color:#000000"><code>#a492b8</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#477982;color:#ffffff"><code>#477982</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#56949f;color:#000000"><code>#56949f</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#74a7b0;color:#000000"><code>#74a7b0</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#b06b67;color:#000000"><code>#b06b67</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#d7827e;color:#000000"><code>#d7827e</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#de9895;color:#000000"><code>#de9895</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#7d7987;color:#000000"><code>#7d7987</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#9893a5;color:#000000"><code>#9893a5</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#aba6b5;color:#000000"><code>#aba6b5</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#464261;color:#ffffff"><code>#464261</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#575372;color:#ffffff"><code>#575372</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#686482;color:#ffffff"><code>#686482</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#797593;color:#000000"><code>#797593</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#837f99;color:#000000"><code>#837f99</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#8e899f;color:#000000"><code>#8e899f</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#9893a5;color:#000000"><code>#9893a5</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fffaf3;color:#000000"><code>#fffaf3</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#faf4ed;color:#000000"><code>#faf4ed</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#f8f0e7;color:#000000"><code>#f8f0e7</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#f4ede8;color:#000000"><code>#f4ede8</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#f2e9e1;color:#000000"><code>#f2e9e1</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#dfdad9;color:#000000"><code>#dfdad9</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#cecacd;color:#000000"><code>#cecacd</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [rose-pine-main source](https://raw.githubusercontent.com/rose-pine/neovim/ff483051a47e27d84bdef47703538df1ed9f4a47/lua/rose-pine/palette.lua); bundled license: `rose-pine-neovim-license.txt`.
