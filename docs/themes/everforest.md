# Everforest

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "everforest-medium"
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
| `everforest-medium` | dark, light |
| `everforest-hard` | dark, light |
| `everforest-soft` | dark, light |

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

### everforest-medium

#### Dark

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#bd6769;color:#000000"><code>#bd6769</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e67e80;color:#000000"><code>#e67e80</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#eb9597;color:#000000"><code>#eb9597</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#899d69;color:#000000"><code>#899d69</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a7c080;color:#000000"><code>#a7c080</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b7cb97;color:#000000"><code>#b7cb97</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b49a68;color:#000000"><code>#b49a68</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#dbbc7f;color:#000000"><code>#dbbc7f</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e1c896;color:#000000"><code>#e1c896</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#689993;color:#000000"><code>#689993</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#7fbbb3;color:#000000"><code>#7fbbb3</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#96c7c1;color:#000000"><code>#96c7c1</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#af7d95;color:#000000"><code>#af7d95</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#d699b6;color:#000000"><code>#d699b6</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#ddabc3;color:#000000"><code>#ddabc3</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#6b9d78;color:#000000"><code>#6b9d78</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#83c092;color:#000000"><code>#83c092</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#99cba6;color:#000000"><code>#99cba6</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#bd7d60;color:#000000"><code>#bd7d60</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#e69875;color:#000000"><code>#e69875</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ebab8e;color:#000000"><code>#ebab8e</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#6d7870;color:#ffffff"><code>#6d7870</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#859289;color:#000000"><code>#859289</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#9ba69e;color:#000000"><code>#9ba69e</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

#### Light

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#cb4643;color:#ffffff"><code>#cb4643</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f85552;color:#000000"><code>#f85552</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f97471;color:#000000"><code>#f97471</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#748401;color:#000000"><code>#748401</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#8da101;color:#000000"><code>#8da101</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#a2b22f;color:#000000"><code>#a2b22f</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b78300;color:#000000"><code>#b78300</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#dfa000;color:#000000"><code>#dfa000</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e5b12e;color:#000000"><code>#e5b12e</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#3079a2;color:#ffffff"><code>#3079a2</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#3a94c5;color:#000000"><code>#3a94c5</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#5da7cf;color:#000000"><code>#5da7cf</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#b75699;color:#000000"><code>#b75699</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#df69ba;color:#000000"><code>#df69ba</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#e584c6;color:#000000"><code>#e584c6</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#2b8966;color:#000000"><code>#2b8966</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#35a77c;color:#000000"><code>#35a77c</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#59b794;color:#000000"><code>#59b794</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c9671f;color:#000000"><code>#c9671f</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f57d26;color:#000000"><code>#f57d26</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f7944d;color:#000000"><code>#f7944d</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#798277;color:#000000"><code>#798277</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#939f91;color:#000000"><code>#939f91</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a6b0a5;color:#000000"><code>#a6b0a5</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#232a2e;color:#ffffff"><code>#232a2e</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#2d353b;color:#ffffff"><code>#2d353b</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#343f44;color:#ffffff"><code>#343f44</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#3d484d;color:#ffffff"><code>#3d484d</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#475258;color:#ffffff"><code>#475258</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#4f585e;color:#ffffff"><code>#4f585e</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#56635f;color:#ffffff"><code>#56635f</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fdf6e3;color:#000000"><code>#fdf6e3</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f4f0d9;color:#000000"><code>#f4f0d9</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#efebd4;color:#000000"><code>#efebd4</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#eae6d0;color:#000000"><code>#eae6d0</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#e6e2cc;color:#000000"><code>#e6e2cc</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#e0dcc7;color:#000000"><code>#e0dcc7</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#bdc3af;color:#000000"><code>#bdc3af</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### everforest-hard

#### Dark

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#bd6769;color:#000000"><code>#bd6769</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e67e80;color:#000000"><code>#e67e80</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#eb9597;color:#000000"><code>#eb9597</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#899d69;color:#000000"><code>#899d69</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a7c080;color:#000000"><code>#a7c080</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b7cb97;color:#000000"><code>#b7cb97</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b49a68;color:#000000"><code>#b49a68</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#dbbc7f;color:#000000"><code>#dbbc7f</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e1c896;color:#000000"><code>#e1c896</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#689993;color:#000000"><code>#689993</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#7fbbb3;color:#000000"><code>#7fbbb3</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#96c7c1;color:#000000"><code>#96c7c1</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#af7d95;color:#000000"><code>#af7d95</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#d699b6;color:#000000"><code>#d699b6</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#ddabc3;color:#000000"><code>#ddabc3</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#6b9d78;color:#000000"><code>#6b9d78</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#83c092;color:#000000"><code>#83c092</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#99cba6;color:#000000"><code>#99cba6</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#bd7d60;color:#000000"><code>#bd7d60</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#e69875;color:#000000"><code>#e69875</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ebab8e;color:#000000"><code>#ebab8e</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#6d7870;color:#ffffff"><code>#6d7870</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#859289;color:#000000"><code>#859289</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#9ba69e;color:#000000"><code>#9ba69e</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

#### Light

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#cb4643;color:#ffffff"><code>#cb4643</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f85552;color:#000000"><code>#f85552</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f97471;color:#000000"><code>#f97471</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#748401;color:#000000"><code>#748401</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#8da101;color:#000000"><code>#8da101</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#a2b22f;color:#000000"><code>#a2b22f</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b78300;color:#000000"><code>#b78300</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#dfa000;color:#000000"><code>#dfa000</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e5b12e;color:#000000"><code>#e5b12e</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#3079a2;color:#ffffff"><code>#3079a2</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#3a94c5;color:#000000"><code>#3a94c5</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#5da7cf;color:#000000"><code>#5da7cf</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#b75699;color:#000000"><code>#b75699</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#df69ba;color:#000000"><code>#df69ba</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#e584c6;color:#000000"><code>#e584c6</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#2b8966;color:#000000"><code>#2b8966</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#35a77c;color:#000000"><code>#35a77c</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#59b794;color:#000000"><code>#59b794</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c9671f;color:#000000"><code>#c9671f</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f57d26;color:#000000"><code>#f57d26</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f7944d;color:#000000"><code>#f7944d</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#798277;color:#000000"><code>#798277</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#939f91;color:#000000"><code>#939f91</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a6b0a5;color:#000000"><code>#a6b0a5</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1e2326;color:#ffffff"><code>#1e2326</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#272e33;color:#ffffff"><code>#272e33</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#2e383c;color:#ffffff"><code>#2e383c</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#374145;color:#ffffff"><code>#374145</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#414b50;color:#ffffff"><code>#414b50</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#495156;color:#ffffff"><code>#495156</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#4f5b58;color:#ffffff"><code>#4f5b58</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#fffbef;color:#000000"><code>#fffbef</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f8f5e4;color:#000000"><code>#f8f5e4</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#f2efdf;color:#000000"><code>#f2efdf</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#f0ecdc;color:#000000"><code>#f0ecdc</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#edeada;color:#000000"><code>#edeada</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#e8e5d5;color:#000000"><code>#e8e5d5</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#bec5b2;color:#000000"><code>#bec5b2</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### everforest-soft

#### Dark

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#bd6769;color:#000000"><code>#bd6769</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e67e80;color:#000000"><code>#e67e80</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#eb9597;color:#000000"><code>#eb9597</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#899d69;color:#000000"><code>#899d69</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a7c080;color:#000000"><code>#a7c080</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b7cb97;color:#000000"><code>#b7cb97</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b49a68;color:#000000"><code>#b49a68</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#dbbc7f;color:#000000"><code>#dbbc7f</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e1c896;color:#000000"><code>#e1c896</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#689993;color:#000000"><code>#689993</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#7fbbb3;color:#000000"><code>#7fbbb3</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#96c7c1;color:#000000"><code>#96c7c1</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#af7d95;color:#000000"><code>#af7d95</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#d699b6;color:#000000"><code>#d699b6</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#ddabc3;color:#000000"><code>#ddabc3</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#6b9d78;color:#000000"><code>#6b9d78</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#83c092;color:#000000"><code>#83c092</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#99cba6;color:#000000"><code>#99cba6</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#bd7d60;color:#000000"><code>#bd7d60</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#e69875;color:#000000"><code>#e69875</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ebab8e;color:#000000"><code>#ebab8e</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#6d7870;color:#ffffff"><code>#6d7870</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#859289;color:#000000"><code>#859289</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#9ba69e;color:#000000"><code>#9ba69e</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

#### Light

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#cb4643;color:#ffffff"><code>#cb4643</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f85552;color:#000000"><code>#f85552</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f97471;color:#000000"><code>#f97471</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#748401;color:#000000"><code>#748401</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#8da101;color:#000000"><code>#8da101</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#a2b22f;color:#000000"><code>#a2b22f</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b78300;color:#000000"><code>#b78300</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#dfa000;color:#000000"><code>#dfa000</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e5b12e;color:#000000"><code>#e5b12e</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#3079a2;color:#ffffff"><code>#3079a2</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#3a94c5;color:#000000"><code>#3a94c5</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#5da7cf;color:#000000"><code>#5da7cf</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#b75699;color:#000000"><code>#b75699</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#df69ba;color:#000000"><code>#df69ba</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#e584c6;color:#000000"><code>#e584c6</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#2b8966;color:#000000"><code>#2b8966</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#35a77c;color:#000000"><code>#35a77c</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#59b794;color:#000000"><code>#59b794</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c9671f;color:#000000"><code>#c9671f</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f57d26;color:#000000"><code>#f57d26</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f7944d;color:#000000"><code>#f7944d</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#798277;color:#000000"><code>#798277</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#939f91;color:#000000"><code>#939f91</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a6b0a5;color:#000000"><code>#a6b0a5</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#293136;color:#ffffff"><code>#293136</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#333c43;color:#ffffff"><code>#333c43</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#3a464c;color:#ffffff"><code>#3a464c</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#434f55;color:#ffffff"><code>#434f55</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#4d5960;color:#ffffff"><code>#4d5960</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#555f66;color:#ffffff"><code>#555f66</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#5d6b66;color:#ffffff"><code>#5d6b66</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#f3ead3;color:#000000"><code>#f3ead3</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#eae4ca;color:#000000"><code>#eae4ca</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#e5dfc5;color:#000000"><code>#e5dfc5</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#e1dcc2;color:#000000"><code>#e1dcc2</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#ddd8be;color:#000000"><code>#ddd8be</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#d8d3ba;color:#000000"><code>#d8d3ba</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#b9c0ab;color:#000000"><code>#b9c0ab</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [everforest-medium source](https://raw.githubusercontent.com/sainnhe/everforest/85a86eb62409e3ec88713bff3d1b9d7374e112e4/autoload/everforest.vim); bundled license: `sainnhe-everforest-license.txt`.
