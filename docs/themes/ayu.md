# Ayu

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "ayu-dark"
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
| `ayu-dark` | dark |
| `ayu-mirage` | dark |
| `ayu-light` | light |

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

### ayu-dark

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c55d62;color:#000000"><code>#c55d62</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f07178;color:#000000"><code>#f07178</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f38b90;color:#000000"><code>#f38b90</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#97a743;color:#000000"><code>#97a743</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#b8cc52;color:#000000"><code>#b8cc52</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#c5d571;color:#000000"><code>#c5d571</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d19445;color:#000000"><code>#d19445</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffb454;color:#000000"><code>#ffb454</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffc273;color:#000000"><code>#ffc273</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#2c86b2;color:#000000"><code>#2c86b2</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#36a3d9;color:#000000"><code>#36a3d9</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#5ab4e0;color:#000000"><code>#5ab4e0</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#d1c37d;color:#000000"><code>#d1c37d</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#ffee99;color:#000000"><code>#ffee99</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#fff1ab;color:#000000"><code>#fff1ab</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#7abda6;color:#000000"><code>#7abda6</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#95e6cb;color:#000000"><code>#95e6cb</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#a8ebd4;color:#000000"><code>#a8ebd4</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d1622a;color:#000000"><code>#d1622a</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff7733;color:#000000"><code>#ff7733</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff8f58;color:#000000"><code>#ff8f58</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#4b545e;color:#ffffff"><code>#4b545e</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#5c6773;color:#ffffff"><code>#5c6773</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#79828c;color:#000000"><code>#79828c</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#0f1419;color:#ffffff"><code>#0f1419</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#12161c;color:#ffffff"><code>#12161c</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#14191f;color:#ffffff"><code>#14191f</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#151a1e;color:#ffffff"><code>#151a1e</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#253340;color:#ffffff"><code>#253340</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#293440;color:#ffffff"><code>#293440</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#2d3640;color:#ffffff"><code>#2d3640</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#e6e1cf;color:#000000"><code>#e6e1cf</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#b8b8b0;color:#000000"><code>#b8b8b0</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#8a9092;color:#000000"><code>#8a9092</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#5c6773;color:#ffffff"><code>#5c6773</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#525e6a;color:#ffffff"><code>#525e6a</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#485462;color:#ffffff"><code>#485462</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#3e4b59;color:#ffffff"><code>#3e4b59</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### ayu-mirage

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c55d62;color:#000000"><code>#c55d62</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f07178;color:#000000"><code>#f07178</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f38b90;color:#000000"><code>#f38b90</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#99bd67;color:#000000"><code>#99bd67</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#bbe67e;color:#000000"><code>#bbe67e</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#c7eb95;color:#000000"><code>#c7eb95</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d1af68;color:#000000"><code>#d1af68</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffd57f;color:#000000"><code>#ffd57f</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffdd96;color:#000000"><code>#ffdd96</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#4baabd;color:#000000"><code>#4baabd</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#5ccfe6;color:#000000"><code>#5ccfe6</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#79d8eb;color:#000000"><code>#79d8eb</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#ae9dd1;color:#000000"><code>#ae9dd1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#d4bfff;color:#000000"><code>#d4bfff</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#dccbff;color:#000000"><code>#dccbff</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#7abda6;color:#000000"><code>#7abda6</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#95e6cb;color:#000000"><code>#95e6cb</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#a8ebd4;color:#000000"><code>#a8ebd4</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d18f47;color:#000000"><code>#d18f47</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffae57;color:#000000"><code>#ffae57</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffbd75;color:#000000"><code>#ffbd75</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#4b545e;color:#ffffff"><code>#4b545e</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#5c6773;color:#ffffff"><code>#5c6773</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#79828c;color:#000000"><code>#79828c</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#212733;color:#ffffff"><code>#212733</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#222936;color:#ffffff"><code>#222936</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#242b38;color:#ffffff"><code>#242b38</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#272d38;color:#ffffff"><code>#272d38</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#343f4c;color:#ffffff"><code>#343f4c</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#38434e;color:#ffffff"><code>#38434e</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#3d4751;color:#ffffff"><code>#3d4751</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#d9d7ce;color:#000000"><code>#d9d7ce</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#b1b5b4;color:#000000"><code>#b1b5b4</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#88929a;color:#000000"><code>#88929a</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#607080;color:#ffffff"><code>#607080</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#5f6d7c;color:#ffffff"><code>#5f6d7c</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#5d6a77;color:#ffffff"><code>#5d6a77</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#5c6773;color:#ffffff"><code>#5c6773</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### ayu-light

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c55d62;color:#000000"><code>#c55d62</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f07178;color:#000000"><code>#f07178</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f38b90;color:#000000"><code>#f38b90</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#6e9300;color:#000000"><code>#6e9300</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#86b300;color:#000000"><code>#86b300</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#9cc12e;color:#000000"><code>#9cc12e</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c67c14;color:#000000"><code>#c67c14</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f29718;color:#000000"><code>#f29718</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f4aa42;color:#000000"><code>#f4aa42</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#2c86b2;color:#000000"><code>#2c86b2</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#36a3d9;color:#000000"><code>#36a3d9</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#5ab4e0;color:#000000"><code>#5ab4e0</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#8664a7;color:#ffffff"><code>#8664a7</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#a37acc;color:#000000"><code>#a37acc</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#b492d5;color:#000000"><code>#b492d5</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#3e9d7d;color:#000000"><code>#3e9d7d</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#4cbf99;color:#000000"><code>#4cbf99</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#6ccbab;color:#000000"><code>#6ccbab</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d1622a;color:#000000"><code>#d1622a</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff7733;color:#000000"><code>#ff7733</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff8f58;color:#000000"><code>#ff8f58</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#8c9095;color:#000000"><code>#8c9095</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#abb0b6;color:#000000"><code>#abb0b6</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#babec3;color:#000000"><code>#babec3</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#5c6773;color:#ffffff"><code>#5c6773</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#697380;color:#ffffff"><code>#697380</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#75808c;color:#000000"><code>#75808c</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#828c99;color:#000000"><code>#828c99</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#9098a3;color:#000000"><code>#9098a3</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#9da4ac;color:#000000"><code>#9da4ac</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#abb0b6;color:#000000"><code>#abb0b6</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#ffffff;color:#000000"><code>#ffffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#fcfcfc;color:#000000"><code>#fcfcfc</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#fafafa;color:#000000"><code>#fafafa</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#f3f3f3;color:#000000"><code>#f3f3f3</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#f0eee4;color:#000000"><code>#f0eee4</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#e4e3de;color:#000000"><code>#e4e3de</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#d9d8d7;color:#000000"><code>#d9d8d7</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [ayu-dark source](https://raw.githubusercontent.com/ayu-theme/ayu-vim/01faacb4cb76e8cf72ad9858c581d80876260ab3/colors/ayu.vim); bundled license: `ayu-theme-ayu-vim-license.txt`.
