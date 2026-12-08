# Nord

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "nord-dark"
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
| `nord-dark` | dark |
| `nord-light` | light |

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

### nord-dark

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#9d5057;color:#ffffff"><code>#9d5057</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#bf616a;color:#000000"><code>#bf616a</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#cb7d85;color:#000000"><code>#cb7d85</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#869c73;color:#000000"><code>#869c73</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a3be8c;color:#000000"><code>#a3be8c</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b4caa1;color:#000000"><code>#b4caa1</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c1a672;color:#000000"><code>#c1a672</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ebcb8b;color:#000000"><code>#ebcb8b</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#efd4a0;color:#000000"><code>#efd4a0</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6a849e;color:#000000"><code>#6a849e</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#81a1c1;color:#000000"><code>#81a1c1</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b2cc;color:#000000"><code>#98b2cc</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#94748e;color:#000000"><code>#94748e</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#b48ead;color:#000000"><code>#b48ead</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#c2a2bc;color:#000000"><code>#c2a2bc</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#709dab;color:#000000"><code>#709dab</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#88c0d0;color:#000000"><code>#88c0d0</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9dcbd8;color:#000000"><code>#9dcbd8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#ab6f5c;color:#000000"><code>#ab6f5c</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#d08770;color:#000000"><code>#d08770</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#d89d8a;color:#000000"><code>#d89d8a</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#3e4757;color:#ffffff"><code>#3e4757</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#4c566a;color:#ffffff"><code>#4c566a</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#6c7485;color:#ffffff"><code>#6c7485</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#2e3440;color:#ffffff"><code>#2e3440</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#343b49;color:#ffffff"><code>#343b49</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#3b4252;color:#ffffff"><code>#3b4252</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#3f4758;color:#ffffff"><code>#3f4758</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#434c5e;color:#ffffff"><code>#434c5e</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#485164;color:#ffffff"><code>#485164</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#4c566a;color:#ffffff"><code>#4c566a</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eceff4;color:#000000"><code>#eceff4</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#eaedf3;color:#000000"><code>#eaedf3</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#e7ebf1;color:#000000"><code>#e7ebf1</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#e5e9f0;color:#000000"><code>#e5e9f0</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#e1e5ee;color:#000000"><code>#e1e5ee</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#dce2eb;color:#000000"><code>#dce2eb</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#d8dee9;color:#000000"><code>#d8dee9</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### nord-light

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#9d5057;color:#ffffff"><code>#9d5057</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#bf616a;color:#000000"><code>#bf616a</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#cb7d85;color:#000000"><code>#cb7d85</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#869c73;color:#000000"><code>#869c73</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a3be8c;color:#000000"><code>#a3be8c</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b4caa1;color:#000000"><code>#b4caa1</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c1a672;color:#000000"><code>#c1a672</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ebcb8b;color:#000000"><code>#ebcb8b</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#efd4a0;color:#000000"><code>#efd4a0</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6a849e;color:#000000"><code>#6a849e</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#81a1c1;color:#000000"><code>#81a1c1</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b2cc;color:#000000"><code>#98b2cc</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#94748e;color:#000000"><code>#94748e</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#b48ead;color:#000000"><code>#b48ead</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#c2a2bc;color:#000000"><code>#c2a2bc</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#709dab;color:#000000"><code>#709dab</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#88c0d0;color:#000000"><code>#88c0d0</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9dcbd8;color:#000000"><code>#9dcbd8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#ab6f5c;color:#000000"><code>#ab6f5c</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#d08770;color:#000000"><code>#d08770</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#d89d8a;color:#000000"><code>#d89d8a</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#3e4757;color:#ffffff"><code>#3e4757</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#4c566a;color:#ffffff"><code>#4c566a</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#6c7485;color:#ffffff"><code>#6c7485</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#2e3440;color:#ffffff"><code>#2e3440</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#343b49;color:#ffffff"><code>#343b49</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#3b4252;color:#ffffff"><code>#3b4252</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#3f4758;color:#ffffff"><code>#3f4758</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#434c5e;color:#ffffff"><code>#434c5e</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#485164;color:#ffffff"><code>#485164</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#4c566a;color:#ffffff"><code>#4c566a</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eceff4;color:#000000"><code>#eceff4</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#eaedf3;color:#000000"><code>#eaedf3</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#e7ebf1;color:#000000"><code>#e7ebf1</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#e5e9f0;color:#000000"><code>#e5e9f0</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#e1e5ee;color:#000000"><code>#e1e5ee</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#dce2eb;color:#000000"><code>#dce2eb</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#d8dee9;color:#000000"><code>#d8dee9</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [nord-dark source](https://raw.githubusercontent.com/nordtheme/nord/1cef71605416a222e57225b544540ce0fcec18d4/src/nord.scss); bundled license: `nordtheme-nord-license.txt`.
