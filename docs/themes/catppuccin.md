# Catppuccin

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "catppuccin-mocha"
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
| `catppuccin-mocha` | dark |
| `catppuccin-macchiato` | dark |
| `catppuccin-frappe` | dark |
| `catppuccin-latte` | light |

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

### catppuccin-mocha

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c7728a;color:#000000"><code>#c7728a</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f38ba8;color:#000000"><code>#f38ba8</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f5a0b8;color:#000000"><code>#f5a0b8</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#88ba84;color:#000000"><code>#88ba84</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a6e3a1;color:#000000"><code>#a6e3a1</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b6e8b2;color:#000000"><code>#b6e8b2</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#ccb990;color:#000000"><code>#ccb990</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f9e2af;color:#000000"><code>#f9e2af</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fae7bd;color:#000000"><code>#fae7bd</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#7094cd;color:#000000"><code>#7094cd</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#89b4fa;color:#000000"><code>#89b4fa</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#9ec2fb;color:#000000"><code>#9ec2fb</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a688cb;color:#000000"><code>#a688cb</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#cba6f7;color:#000000"><code>#cba6f7</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d4b6f8;color:#000000"><code>#d4b6f8</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#79b9af;color:#000000"><code>#79b9af</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#94e2d5;color:#000000"><code>#94e2d5</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#a7e7dd;color:#000000"><code>#a7e7dd</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cd936f;color:#000000"><code>#cd936f</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#fab387;color:#000000"><code>#fab387</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#fbc19d;color:#000000"><code>#fbc19d</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#595c6e;color:#ffffff"><code>#595c6e</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#6c7086;color:#ffffff"><code>#6c7086</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#868a9c;color:#000000"><code>#868a9c</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#11111b;color:#ffffff"><code>#11111b</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#181825;color:#ffffff"><code>#181825</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#1e1e2e;color:#ffffff"><code>#1e1e2e</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#282839;color:#ffffff"><code>#282839</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#313244;color:#ffffff"><code>#313244</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#45475a;color:#ffffff"><code>#45475a</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#585b70;color:#ffffff"><code>#585b70</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#cdd6f4;color:#000000"><code>#cdd6f4</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#bac2de;color:#000000"><code>#bac2de</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#a6adc8;color:#000000"><code>#a6adc8</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#9ca3bd;color:#000000"><code>#9ca3bd</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#9399b2;color:#000000"><code>#9399b2</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#7f849c;color:#000000"><code>#7f849c</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#6c7086;color:#ffffff"><code>#6c7086</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### catppuccin-macchiato

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c26f7b;color:#000000"><code>#c26f7b</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#ed8796;color:#000000"><code>#ed8796</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f09da9;color:#000000"><code>#f09da9</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#88b37a;color:#000000"><code>#88b37a</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a6da95;color:#000000"><code>#a6da95</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b6e1a8;color:#000000"><code>#b6e1a8</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c3ae82;color:#000000"><code>#c3ae82</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#eed49f;color:#000000"><code>#eed49f</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f1dcb0;color:#000000"><code>#f1dcb0</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#718ec8;color:#000000"><code>#718ec8</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#8aadf4;color:#000000"><code>#8aadf4</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#9fbcf6;color:#000000"><code>#9fbcf6</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a283ca;color:#000000"><code>#a283ca</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c6a0f6;color:#000000"><code>#c6a0f6</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d0b1f8;color:#000000"><code>#d0b1f8</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#72afa6;color:#000000"><code>#72afa6</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#8bd5ca;color:#000000"><code>#8bd5ca</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#a0ddd4;color:#000000"><code>#a0ddd4</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c98b68;color:#000000"><code>#c98b68</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f5a97f;color:#000000"><code>#f5a97f</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f7b896;color:#000000"><code>#f7b896</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#5a5e74;color:#ffffff"><code>#5a5e74</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#6e738d;color:#ffffff"><code>#6e738d</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#888ca2;color:#000000"><code>#888ca2</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#181926;color:#ffffff"><code>#181926</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#1e2030;color:#ffffff"><code>#1e2030</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#24273a;color:#ffffff"><code>#24273a</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#2d3044;color:#ffffff"><code>#2d3044</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#363a4f;color:#ffffff"><code>#363a4f</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#494d64;color:#ffffff"><code>#494d64</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#5b6078;color:#ffffff"><code>#5b6078</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#cad3f5;color:#000000"><code>#cad3f5</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#b8c0e0;color:#000000"><code>#b8c0e0</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#a5adcb;color:#000000"><code>#a5adcb</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#9ca4c1;color:#000000"><code>#9ca4c1</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#939ab7;color:#000000"><code>#939ab7</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#8087a2;color:#000000"><code>#8087a2</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#6e738d;color:#ffffff"><code>#6e738d</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### catppuccin-frappe

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#bd6b6c;color:#000000"><code>#bd6b6c</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e78284;color:#000000"><code>#e78284</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#eb989a;color:#000000"><code>#eb989a</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#88ab70;color:#000000"><code>#88ab70</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a6d189;color:#000000"><code>#a6d189</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b6d99e;color:#000000"><code>#b6d99e</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#bca476;color:#000000"><code>#bca476</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e5c890;color:#000000"><code>#e5c890</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ead2a4;color:#000000"><code>#ead2a4</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#738bc3;color:#000000"><code>#738bc3</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#8caaee;color:#000000"><code>#8caaee</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#a1b9f1;color:#000000"><code>#a1b9f1</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a682bd;color:#000000"><code>#a682bd</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#ca9ee6;color:#000000"><code>#ca9ee6</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d4afeb;color:#000000"><code>#d4afeb</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#6aa49c;color:#000000"><code>#6aa49c</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#81c8be;color:#000000"><code>#81c8be</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#98d2ca;color:#000000"><code>#98d2ca</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c48261;color:#000000"><code>#c48261</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ef9f76;color:#000000"><code>#ef9f76</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f2b08f;color:#000000"><code>#f2b08f</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#5e6379;color:#ffffff"><code>#5e6379</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#737994;color:#000000"><code>#737994</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#8c91a7;color:#000000"><code>#8c91a7</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#232634;color:#ffffff"><code>#232634</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#292c3c;color:#ffffff"><code>#292c3c</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#303446;color:#ffffff"><code>#303446</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#383c50;color:#ffffff"><code>#383c50</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#414559;color:#ffffff"><code>#414559</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#51576d;color:#ffffff"><code>#51576d</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#626880;color:#ffffff"><code>#626880</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#c6d0f5;color:#000000"><code>#c6d0f5</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#b5bfe2;color:#000000"><code>#b5bfe2</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#a5adce;color:#000000"><code>#a5adce</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#9ca4c4;color:#000000"><code>#9ca4c4</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#949cbb;color:#000000"><code>#949cbb</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#838ba7;color:#000000"><code>#838ba7</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#737994;color:#000000"><code>#737994</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### catppuccin-latte

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#ac0c2f;color:#ffffff"><code>#ac0c2f</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#d20f39;color:#ffffff"><code>#d20f39</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#da3a5d;color:#000000"><code>#da3a5d</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#348323;color:#ffffff"><code>#348323</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#40a02b;color:#000000"><code>#40a02b</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#62b151;color:#000000"><code>#62b151</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b77418;color:#000000"><code>#b77418</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#df8e1d;color:#000000"><code>#df8e1d</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e5a246;color:#000000"><code>#e5a246</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#1954c9;color:#ffffff"><code>#1954c9</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#1e66f5;color:#ffffff"><code>#1e66f5</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#4682f7;color:#000000"><code>#4682f7</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#702fc4;color:#ffffff"><code>#702fc4</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#8839ef;color:#ffffff"><code>#8839ef</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#9d5df2;color:#000000"><code>#9d5df2</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#13787d;color:#ffffff"><code>#13787d</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#179299;color:#000000"><code>#179299</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#41a6ab;color:#000000"><code>#41a6ab</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d05209;color:#000000"><code>#d05209</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#fe640b;color:#000000"><code>#fe640b</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#fe8037;color:#000000"><code>#fe8037</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#808390;color:#000000"><code>#808390</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#9ca0b0;color:#000000"><code>#9ca0b0</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#aeb1be;color:#000000"><code>#aeb1be</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#4c4f69;color:#ffffff"><code>#4c4f69</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#5c5f77;color:#ffffff"><code>#5c5f77</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#6c6f85;color:#ffffff"><code>#6c6f85</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#74778c;color:#000000"><code>#74778c</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#7c7f93;color:#000000"><code>#7c7f93</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#8c8fa1;color:#000000"><code>#8c8fa1</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#9ca0b0;color:#000000"><code>#9ca0b0</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eff1f5;color:#000000"><code>#eff1f5</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#e6e9ef;color:#000000"><code>#e6e9ef</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#dce0e8;color:#000000"><code>#dce0e8</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#d4d8e1;color:#000000"><code>#d4d8e1</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#ccd0da;color:#000000"><code>#ccd0da</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#bcc0cc;color:#000000"><code>#bcc0cc</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#acb0be;color:#000000"><code>#acb0be</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [catppuccin-mocha source](https://raw.githubusercontent.com/catppuccin/palette/07d02aa110ef9eb7e7427afca5c73ba9cf7f8ebd/palette.json); bundled license: `catppuccin-palette-license.txt`.
