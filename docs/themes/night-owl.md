# Night Owl

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "night-owl"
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
| `night-owl` | dark, light |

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

### night-owl

#### Dark

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c44442;color:#ffffff"><code>#c44442</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#ef5350;color:#000000"><code>#ef5350</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f27270;color:#000000"><code>#f27270</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#1cb35a;color:#000000"><code>#1cb35a</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#22da6e;color:#000000"><code>#22da6e</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#4ae188;color:#000000"><code>#4ae188</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c2a174;color:#000000"><code>#c2a174</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ecc48d;color:#000000"><code>#ecc48d</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#efcfa2;color:#000000"><code>#efcfa2</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6b8bd1;color:#000000"><code>#6b8bd1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#82aaff;color:#000000"><code>#82aaff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b9ff;color:#000000"><code>#98b9ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a378c0;color:#000000"><code>#a378c0</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c792ea;color:#000000"><code>#c792ea</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d1a6ee;color:#000000"><code>#d1a6ee</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#68b4a6;color:#000000"><code>#68b4a6</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#7fdbca;color:#000000"><code>#7fdbca</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#96e1d4;color:#000000"><code>#96e1d4</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cb7359;color:#000000"><code>#cb7359</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f78c6c;color:#000000"><code>#f78c6c</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f8a186;color:#000000"><code>#f8a186</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#3e5263;color:#ffffff"><code>#3e5263</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#4b6479;color:#ffffff"><code>#4b6479</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#6b8091;color:#000000"><code>#6b8091</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

#### Light

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#b63230;color:#ffffff"><code>#b63230</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#de3d3b;color:#000000"><code>#de3d3b</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#e4605e;color:#000000"><code>#e4605e</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#077757;color:#ffffff"><code>#077757</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#08916a;color:#000000"><code>#08916a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#34a585;color:#000000"><code>#34a585</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b89002;color:#000000"><code>#b89002</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e0af02;color:#000000"><code>#e0af02</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e6bd30;color:#000000"><code>#e6bd30</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#3b61af;color:#ffffff"><code>#3b61af</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#4876d6;color:#000000"><code>#4876d6</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#698fdd;color:#000000"><code>#698fdd</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#7d3ea0;color:#ffffff"><code>#7d3ea0</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#994cc3;color:#ffffff"><code>#994cc3</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#ab6cce;color:#000000"><code>#ab6cce</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#22857d;color:#000000"><code>#22857d</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#2aa298;color:#000000"><code>#2aa298</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#50b3ab;color:#000000"><code>#50b3ab</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#b38b01;color:#000000"><code>#b38b01</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#daaa01;color:#000000"><code>#daaa01</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#e1b92f;color:#000000"><code>#e1b92f</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#768992;color:#000000"><code>#768992</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#90a7b2;color:#000000"><code>#90a7b2</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a4b7c0;color:#000000"><code>#a4b7c0</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#021320;color:#ffffff"><code>#021320</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#011627;color:#ffffff"><code>#011627</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#202431;color:#ffffff"><code>#202431</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#1d3b53;color:#ffffff"><code>#1d3b53</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#403f53;color:#ffffff"><code>#403f53</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#90a7b2;color:#000000"><code>#90a7b2</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#d9d9d9;color:#000000"><code>#d9d9d9</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fbfbfb;color:#000000"><code>#fbfbfb</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f0f0f0;color:#000000"><code>#f0f0f0</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#eeefff;color:#000000"><code>#eeefff</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#e0e0e0;color:#000000"><code>#e0e0e0</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#d2dee7;color:#000000"><code>#d2dee7</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#5f7e97;color:#000000"><code>#5f7e97</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#4b6479;color:#ffffff"><code>#4b6479</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [night-owl source](https://raw.githubusercontent.com/sdras/night-owl-vscode-theme/cc291eba7976b20d7c66bde6883c27b902196b07/themes/Night%20Owl-color-theme.json); bundled license: `sdras-license.txt`.
- [night-owl source](https://raw.githubusercontent.com/sdras/night-owl-vscode-theme/cc291eba7976b20d7c66bde6883c27b902196b07/themes/Night%20Owl-Light-color-theme.json); bundled license: `sdras-license.txt`.
