# One Dark

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "one-dark"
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
| `one-dark` | dark |
| `one-light` | light |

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

### one-dark

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#b85960;color:#000000"><code>#b85960</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e06c75;color:#000000"><code>#e06c75</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#e6868e;color:#000000"><code>#e6868e</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#7da063;color:#000000"><code>#7da063</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#98c379;color:#000000"><code>#98c379</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#abce91;color:#000000"><code>#abce91</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#bc9d65;color:#000000"><code>#bc9d65</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e5c07b;color:#000000"><code>#e5c07b</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#eacb93;color:#000000"><code>#eacb93</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#5090c4;color:#000000"><code>#5090c4</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#61afef;color:#000000"><code>#61afef</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#7dbdf2;color:#000000"><code>#7dbdf2</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a262b5;color:#000000"><code>#a262b5</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c678dd;color:#000000"><code>#c678dd</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d090e3;color:#000000"><code>#d090e3</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#47959f;color:#000000"><code>#47959f</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#56b6c2;color:#000000"><code>#56b6c2</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#74c3cd;color:#000000"><code>#74c3cd</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#ab7e54;color:#000000"><code>#ab7e54</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#d19a66;color:#000000"><code>#d19a66</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#d9ac82;color:#000000"><code>#d9ac82</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#4b515c;color:#ffffff"><code>#4b515c</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#5c6370;color:#ffffff"><code>#5c6370</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#797f8a;color:#000000"><code>#797f8a</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#282c34;color:#ffffff"><code>#282c34</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#31353e;color:#ffffff"><code>#31353e</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#393e48;color:#ffffff"><code>#393e48</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#424852;color:#ffffff"><code>#424852</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#4b515c;color:#ffffff"><code>#4b515c</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#535a66;color:#ffffff"><code>#535a66</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#5c6370;color:#ffffff"><code>#5c6370</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#abb2bf;color:#000000"><code>#abb2bf</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#a4abb8;color:#000000"><code>#a4abb8</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#9da4b2;color:#000000"><code>#9da4b2</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#969eab;color:#000000"><code>#969eab</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#9097a4;color:#000000"><code>#9097a4</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#89909e;color:#000000"><code>#89909e</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#828997;color:#000000"><code>#828997</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### one-light

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#bb473c;color:#ffffff"><code>#bb473c</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e45649;color:#000000"><code>#e45649</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#e9746a;color:#000000"><code>#e9746a</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#428441;color:#000000"><code>#428441</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#50a14f;color:#000000"><code>#50a14f</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#70b26f;color:#000000"><code>#70b26f</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#9e6c01;color:#000000"><code>#9e6c01</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#c18401;color:#000000"><code>#c18401</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#cc9a2f;color:#000000"><code>#cc9a2f</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#3462c6;color:#ffffff"><code>#3462c6</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#4078f2;color:#000000"><code>#4078f2</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#6290f4;color:#000000"><code>#6290f4</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#881f86;color:#ffffff"><code>#881f86</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#a626a4;color:#ffffff"><code>#a626a4</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#b64db4;color:#000000"><code>#b64db4</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#016c9a;color:#ffffff"><code>#016c9a</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#0184bc;color:#000000"><code>#0184bc</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#2f9ac8;color:#000000"><code>#2f9ac8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#7d5501;color:#ffffff"><code>#7d5501</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#986801;color:#ffffff"><code>#986801</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ab832f;color:#000000"><code>#ab832f</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#838489;color:#000000"><code>#838489</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#a0a1a7;color:#000000"><code>#a0a1a7</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#b1b2b7;color:#000000"><code>#b1b2b7</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#383a42;color:#ffffff"><code>#383a42</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#40424b;color:#ffffff"><code>#40424b</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#484b54;color:#ffffff"><code>#484b54</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#50535c;color:#ffffff"><code>#50535c</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#595b65;color:#ffffff"><code>#595b65</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#61646e;color:#ffffff"><code>#61646e</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#696c77;color:#ffffff"><code>#696c77</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fafafa;color:#000000"><code>#fafafa</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#ebebec;color:#000000"><code>#ebebec</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#dcdcde;color:#000000"><code>#dcdcde</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#cdced0;color:#000000"><code>#cdced0</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#bebfc3;color:#000000"><code>#bebfc3</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#afb0b5;color:#000000"><code>#afb0b5</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a0a1a7;color:#000000"><code>#a0a1a7</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [one-dark source](https://raw.githubusercontent.com/atom/one-dark-syntax/9c96f4454362267ac45322063e193ccf9d2debb1/styles/colors.less); bundled license: `atom-one-dark-syntax-license.txt`.
- [one-light source](https://raw.githubusercontent.com/atom/one-light-syntax/d84579027410c576086dfca14d934c4bd74b0438/styles/colors.less); bundled license: `atom-one-light-syntax-license.txt`.
