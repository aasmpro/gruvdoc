# Horizon

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "horizon-dark"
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
| `horizon-dark` | dark |
| `horizon-light` | light |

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

### horizon-dark

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#bf4762;color:#ffffff"><code>#bf4762</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e95678;color:#000000"><code>#e95678</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ed7490;color:#000000"><code>#ed7490</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#22ad7d;color:#000000"><code>#22ad7d</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#29d398;color:#000000"><code>#29d398</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#50dbab;color:#000000"><code>#50dbab</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#cd967a;color:#000000"><code>#cd967a</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fab795;color:#000000"><code>#fab795</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fbc4a8;color:#000000"><code>#fbc4a8</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#1f99b2;color:#000000"><code>#1f99b2</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#26bbd9;color:#000000"><code>#26bbd9</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#4dc7e0;color:#000000"><code>#4dc7e0</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#9762b4;color:#000000"><code>#9762b4</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#b877db;color:#000000"><code>#b877db</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#c58fe1;color:#000000"><code>#c58fe1</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#49b8ba;color:#000000"><code>#49b8ba</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#59e1e3;color:#000000"><code>#59e1e3</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#77e6e8;color:#000000"><code>#77e6e8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c5796b;color:#000000"><code>#c5796b</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f09483;color:#000000"><code>#f09483</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f3a799;color:#000000"><code>#f3a799</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#999999;color:#000000"><code>#999999</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#bbbbbb;color:#000000"><code>#bbbbbb</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#c7c7c7;color:#000000"><code>#c7c7c7</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#06060c;color:#ffffff"><code>#06060c</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#16161c;color:#ffffff"><code>#16161c</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#1a1c23;color:#ffffff"><code>#1a1c23</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#1c1e26;color:#ffffff"><code>#1c1e26</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#232530;color:#ffffff"><code>#232530</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#2e303e;color:#ffffff"><code>#2e303e</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#6c6f93;color:#ffffff"><code>#6c6f93</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#d5d8da;color:#000000"><code>#d5d8da</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#d1d3d5;color:#000000"><code>#d1d3d5</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#ccced0;color:#000000"><code>#ccced0</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#c8caca;color:#000000"><code>#c8caca</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#c4c5c5;color:#000000"><code>#c4c5c5</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#bfc0c0;color:#000000"><code>#bfc0c0</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#bbbbbb;color:#000000"><code>#bbbbbb</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### horizon-light

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#b30d34;color:#ffffff"><code>#b30d34</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#da103f;color:#ffffff"><code>#da103f</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#e13b62;color:#000000"><code>#e13b62</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#22ad7d;color:#000000"><code>#22ad7d</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#29d398;color:#000000"><code>#29d398</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#50dbab;color:#000000"><code>#50dbab</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#cd967a;color:#000000"><code>#cd967a</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fab795;color:#000000"><code>#fab795</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fbc4a8;color:#000000"><code>#fbc4a8</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#1f99b2;color:#000000"><code>#1f99b2</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#26bbd9;color:#000000"><code>#26bbd9</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#4dc7e0;color:#000000"><code>#4dc7e0</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#712898;color:#ffffff"><code>#712898</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#8a31b9;color:#ffffff"><code>#8a31b9</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#9f56c6;color:#000000"><code>#9f56c6</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#49b8ba;color:#000000"><code>#49b8ba</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#59e1e3;color:#000000"><code>#59e1e3</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#77e6e8;color:#000000"><code>#77e6e8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#ca5419;color:#000000"><code>#ca5419</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f6661e;color:#000000"><code>#f6661e</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f88246;color:#000000"><code>#f88246</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#2a2a2a;color:#ffffff"><code>#2a2a2a</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#333333;color:#ffffff"><code>#333333</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#585858;color:#ffffff"><code>#585858</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#06060c;color:#ffffff"><code>#06060c</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#0e0e14;color:#ffffff"><code>#0e0e14</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#16161c;color:#ffffff"><code>#16161c</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#181920;color:#ffffff"><code>#181920</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#1a1c23;color:#ffffff"><code>#1a1c23</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#26282b;color:#ffffff"><code>#26282b</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#333333;color:#ffffff"><code>#333333</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fdf0ed;color:#000000"><code>#fdf0ed</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#fce5df;color:#000000"><code>#fce5df</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#fadad1;color:#000000"><code>#fadad1</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#d5d8da;color:#000000"><code>#d5d8da</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#f9cec3;color:#000000"><code>#f9cec3</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#f9ccc0;color:#000000"><code>#f9ccc0</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f9cbbe;color:#000000"><code>#f9cbbe</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [horizon-dark source](https://raw.githubusercontent.com/jolaleye/horizon-theme-vscode/5ae91b6d49bf291e0a34c0a1cb277d9738aadd90/src/dark/globals.json); bundled license: `jolaleye-horizon-theme-vscode-license.txt`.
- [horizon-light source](https://raw.githubusercontent.com/jolaleye/horizon-theme-vscode/5ae91b6d49bf291e0a34c0a1cb277d9738aadd90/src/bright/globals.json); bundled license: `jolaleye-horizon-theme-vscode-license.txt`.
