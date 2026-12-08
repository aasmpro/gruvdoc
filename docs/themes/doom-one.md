# Doom One

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "doom-one"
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
| `doom-one` | dark, light |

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

### doom-one

#### Dark

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#d15958;color:#000000"><code>#d15958</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#ff6c6b;color:#000000"><code>#ff6c6b</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ff8686;color:#000000"><code>#ff8686</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#7d9c53;color:#000000"><code>#7d9c53</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#98be65;color:#000000"><code>#98be65</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#abca81;color:#000000"><code>#abca81</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c29c65;color:#000000"><code>#c29c65</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ecbe7b;color:#000000"><code>#ecbe7b</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#efca93;color:#000000"><code>#efca93</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#4290c4;color:#000000"><code>#4290c4</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#51afef;color:#000000"><code>#51afef</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#70bdf2;color:#000000"><code>#70bdf2</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a262b5;color:#000000"><code>#a262b5</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c678dd;color:#000000"><code>#c678dd</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d090e3;color:#000000"><code>#d090e3</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#39b2d1;color:#000000"><code>#39b2d1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#46d9ff;color:#000000"><code>#46d9ff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#67e0ff;color:#000000"><code>#67e0ff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#b36d3b;color:#000000"><code>#b36d3b</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#da8548;color:#000000"><code>#da8548</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#e19b69;color:#000000"><code>#e19b69</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#4b5055;color:#ffffff"><code>#4b5055</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#5b6268;color:#ffffff"><code>#5b6268</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#797e83;color:#000000"><code>#797e83</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

#### Light

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#bb473c;color:#ffffff"><code>#bb473c</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e45649;color:#000000"><code>#e45649</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#e9746a;color:#000000"><code>#e9746a</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#428441;color:#000000"><code>#428441</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#50a14f;color:#000000"><code>#50a14f</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#70b26f;color:#000000"><code>#70b26f</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#7d5501;color:#ffffff"><code>#7d5501</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#986801;color:#ffffff"><code>#986801</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ab832f;color:#000000"><code>#ab832f</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#3462c6;color:#ffffff"><code>#3462c6</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#4078f2;color:#000000"><code>#4078f2</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#6290f4;color:#000000"><code>#6290f4</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#881f86;color:#ffffff"><code>#881f86</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#a626a4;color:#ffffff"><code>#a626a4</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#b64db4;color:#000000"><code>#b64db4</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#016c9a;color:#ffffff"><code>#016c9a</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#0184bc;color:#000000"><code>#0184bc</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#2f9ac8;color:#000000"><code>#2f9ac8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#b36d3b;color:#000000"><code>#b36d3b</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#da8548;color:#000000"><code>#da8548</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#e19b69;color:#000000"><code>#e19b69</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#2e3036;color:#ffffff"><code>#2e3036</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#383a42;color:#ffffff"><code>#383a42</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#5c5d64;color:#ffffff"><code>#5c5d64</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1c1f24;color:#ffffff"><code>#1c1f24</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#1b2229;color:#ffffff"><code>#1b2229</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#202328;color:#ffffff"><code>#202328</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#23272e;color:#ffffff"><code>#23272e</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#282c34;color:#ffffff"><code>#282c34</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#383a42;color:#ffffff"><code>#383a42</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#9ca0a4;color:#000000"><code>#9ca0a4</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fafafa;color:#000000"><code>#fafafa</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#e7e7e7;color:#000000"><code>#e7e7e7</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#dfdfdf;color:#000000"><code>#dfdfdf</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#c6c7c7;color:#000000"><code>#c6c7c7</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#9ca0a4;color:#000000"><code>#9ca0a4</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#5b6268;color:#ffffff"><code>#5b6268</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#3f444a;color:#ffffff"><code>#3f444a</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [doom-one source](https://raw.githubusercontent.com/doomemacs/themes/0177f6cb960f347dc354f83780e8328a2c03f5a5/themes/doom-one-theme.el); bundled license: `doomemacs-license.txt`.
- [doom-one source](https://raw.githubusercontent.com/doomemacs/themes/0177f6cb960f347dc354f83780e8328a2c03f5a5/themes/doom-one-light-theme.el); bundled license: `doomemacs-license.txt`.
