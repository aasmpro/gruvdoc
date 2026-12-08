# GitHub

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "github-dark"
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
| `github-dark` | dark |
| `github-light` | light |
| `github-dimmed` | dark |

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

### github-dark

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#d1655d;color:#000000"><code>#d1655d</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#ff7b72;color:#000000"><code>#ff7b72</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ff938b;color:#000000"><code>#ff938b</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#349842;color:#000000"><code>#349842</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#3fb950;color:#000000"><code>#3fb950</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#62c670;color:#000000"><code>#62c670</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#ac7d1c;color:#000000"><code>#ac7d1c</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#d29922;color:#000000"><code>#d29922</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#daab4a;color:#000000"><code>#daab4a</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#4888d1;color:#000000"><code>#4888d1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#58a6ff;color:#000000"><code>#58a6ff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#76b6ff;color:#000000"><code>#76b6ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#9a73d1;color:#000000"><code>#9a73d1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#bc8cff;color:#000000"><code>#bc8cff</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#c8a1ff;color:#000000"><code>#c8a1ff</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#2fa2aa;color:#000000"><code>#2fa2aa</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#39c5cf;color:#000000"><code>#39c5cf</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#5dcfd8;color:#000000"><code>#5dcfd8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c57033;color:#000000"><code>#c57033</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f0883e;color:#000000"><code>#f0883e</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f39d61;color:#000000"><code>#f39d61</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#5a616a;color:#ffffff"><code>#5a616a</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#6e7681;color:#ffffff"><code>#6e7681</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#888f98;color:#000000"><code>#888f98</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#0d1117;color:#ffffff"><code>#0d1117</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#12161c;color:#ffffff"><code>#12161c</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#161b22;color:#ffffff"><code>#161b22</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#21262d;color:#ffffff"><code>#21262d</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#30363d;color:#ffffff"><code>#30363d</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#3c424a;color:#ffffff"><code>#3c424a</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#484f58;color:#ffffff"><code>#484f58</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#f0f6fc;color:#000000"><code>#f0f6fc</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#dce4ea;color:#000000"><code>#dce4ea</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#c9d1d9;color:#000000"><code>#c9d1d9</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#b1bac4;color:#000000"><code>#b1bac4</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#8b949e;color:#000000"><code>#8b949e</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#7c8590;color:#000000"><code>#7c8590</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#6e7681;color:#ffffff"><code>#6e7681</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### github-light

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#aa1c26;color:#ffffff"><code>#aa1c26</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#cf222e;color:#ffffff"><code>#cf222e</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#d84a54;color:#000000"><code>#d84a54</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#15682d;color:#ffffff"><code>#15682d</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#1a7f37;color:#ffffff"><code>#1a7f37</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#43965b;color:#000000"><code>#43965b</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#7e5400;color:#ffffff"><code>#7e5400</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#9a6700;color:#ffffff"><code>#9a6700</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ac822e;color:#000000"><code>#ac822e</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#0756b3;color:#ffffff"><code>#0756b3</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#0969da;color:#ffffff"><code>#0969da</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#3584e1;color:#000000"><code>#3584e1</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#6b42b7;color:#ffffff"><code>#6b42b7</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#8250df;color:#ffffff"><code>#8250df</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#9870e5;color:#000000"><code>#9870e5</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#16666b;color:#ffffff"><code>#16666b</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#1b7c83;color:#ffffff"><code>#1b7c83</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#449499;color:#000000"><code>#449499</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#9a3e00;color:#ffffff"><code>#9a3e00</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#bc4c00;color:#ffffff"><code>#bc4c00</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#c86c2e;color:#000000"><code>#c86c2e</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#737a82;color:#000000"><code>#737a82</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#8c959f;color:#000000"><code>#8c959f</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a1a8b0;color:#000000"><code>#a1a8b0</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#24292f;color:#ffffff"><code>#24292f</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#2b3037;color:#ffffff"><code>#2b3037</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#32383f;color:#ffffff"><code>#32383f</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#424a53;color:#ffffff"><code>#424a53</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#57606a;color:#ffffff"><code>#57606a</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#626c76;color:#ffffff"><code>#626c76</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#6e7781;color:#000000"><code>#6e7781</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#f6f8fa;color:#000000"><code>#f6f8fa</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f0f3f6;color:#000000"><code>#f0f3f6</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#eaeef2;color:#000000"><code>#eaeef2</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#d0d7de;color:#000000"><code>#d0d7de</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#afb8c1;color:#000000"><code>#afb8c1</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#9ea6b0;color:#000000"><code>#9ea6b0</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#8c959f;color:#000000"><code>#8c959f</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### github-dimmed

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c85c54;color:#000000"><code>#c85c54</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f47067;color:#000000"><code>#f47067</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f68a82;color:#000000"><code>#f68a82</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#478c4a;color:#000000"><code>#478c4a</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#57ab5a;color:#000000"><code>#57ab5a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#75ba78;color:#000000"><code>#75ba78</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#a2761f;color:#000000"><code>#a2761f</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#c69026;color:#000000"><code>#c69026</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#d0a44d;color:#000000"><code>#d0a44d</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#447fc9;color:#000000"><code>#447fc9</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#539bf5;color:#000000"><code>#539bf5</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#72adf7;color:#000000"><code>#72adf7</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#906bc5;color:#000000"><code>#906bc5</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#b083f0;color:#000000"><code>#b083f0</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#be99f3;color:#000000"><code>#be99f3</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#2fa2aa;color:#000000"><code>#2fa2aa</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#39c5cf;color:#000000"><code>#39c5cf</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#5dcfd8;color:#000000"><code>#5dcfd8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#b86b32;color:#000000"><code>#b86b32</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#e0823d;color:#000000"><code>#e0823d</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#e69860;color:#000000"><code>#e69860</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#515a65;color:#ffffff"><code>#515a65</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#636e7b;color:#ffffff"><code>#636e7b</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#7f8893;color:#000000"><code>#7f8893</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#22272e;color:#ffffff"><code>#22272e</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#282d34;color:#ffffff"><code>#282d34</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#2d333b;color:#ffffff"><code>#2d333b</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#373e47;color:#ffffff"><code>#373e47</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#444c56;color:#ffffff"><code>#444c56</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#4c545f;color:#ffffff"><code>#4c545f</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#545d68;color:#ffffff"><code>#545d68</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#cdd9e5;color:#000000"><code>#cdd9e5</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#bdcad6;color:#000000"><code>#bdcad6</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#adbac7;color:#000000"><code>#adbac7</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#909dab;color:#000000"><code>#909dab</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#768390;color:#000000"><code>#768390</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#6c7886;color:#000000"><code>#6c7886</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#636e7b;color:#ffffff"><code>#636e7b</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [github-dark source](https://raw.githubusercontent.com/projekt0n/github-nvim-theme/c106c9472154d6b2c74b74565616b877ae8ed31d/lua/github-theme/palette/primitives/dark.lua); bundled license: `projekt0n-github-nvim-theme-license.txt`.
- [github-light source](https://raw.githubusercontent.com/projekt0n/github-nvim-theme/c106c9472154d6b2c74b74565616b877ae8ed31d/lua/github-theme/palette/primitives/light.lua); bundled license: `projekt0n-github-nvim-theme-license.txt`.
- [github-dimmed source](https://raw.githubusercontent.com/projekt0n/github-nvim-theme/c106c9472154d6b2c74b74565616b877ae8ed31d/lua/github-theme/palette/primitives/dark_dimmed.lua); bundled license: `projekt0n-github-nvim-theme-license.txt`.
