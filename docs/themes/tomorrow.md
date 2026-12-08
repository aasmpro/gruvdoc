# Tomorrow

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "tomorrow-night"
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
| `tomorrow-night` | dark |
| `tomorrow-night-eighties` | dark |
| `tomorrow-light` | light |
| `tomorrow-night-blue` | dark |
| `tomorrow-night-bright` | dark |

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

### tomorrow-night

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#a75454;color:#ffffff"><code>#a75454</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#cc6666;color:#000000"><code>#cc6666</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#d58282;color:#000000"><code>#d58282</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#949b55;color:#000000"><code>#949b55</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#b5bd68;color:#000000"><code>#b5bd68</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#c2c983;color:#000000"><code>#c2c983</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c5a25f;color:#000000"><code>#c5a25f</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f0c674;color:#000000"><code>#f0c674</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f3d08d;color:#000000"><code>#f3d08d</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6a859c;color:#000000"><code>#6a859c</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#81a2be;color:#000000"><code>#81a2be</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b3ca;color:#000000"><code>#98b3ca</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#927999;color:#000000"><code>#927999</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#b294bb;color:#000000"><code>#b294bb</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#c0a7c7;color:#000000"><code>#c0a7c7</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#719c96;color:#000000"><code>#719c96</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#8abeb7;color:#000000"><code>#8abeb7</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9fcac4;color:#000000"><code>#9fcac4</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#b6794e;color:#000000"><code>#b6794e</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#de935f;color:#000000"><code>#de935f</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#e4a67c;color:#000000"><code>#e4a67c</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#7b7d7b;color:#000000"><code>#7b7d7b</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#969896;color:#000000"><code>#969896</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a9aba9;color:#000000"><code>#a9aba9</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#303030;color:#ffffff"><code>#303030</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#333333;color:#ffffff"><code>#333333</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#373737;color:#ffffff"><code>#373737</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#3a3a3a;color:#ffffff"><code>#3a3a3a</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#444444;color:#ffffff"><code>#444444</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#4e4e4e;color:#ffffff"><code>#4e4e4e</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#585858;color:#ffffff"><code>#585858</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#c5c8c6;color:#000000"><code>#c5c8c6</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#bdc0be;color:#000000"><code>#bdc0be</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#b5b8b6;color:#000000"><code>#b5b8b6</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#aeb0ae;color:#000000"><code>#aeb0ae</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a6a8a6;color:#000000"><code>#a6a8a6</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#9ea09e;color:#000000"><code>#9ea09e</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#969896;color:#000000"><code>#969896</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### tomorrow-night-eighties

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c66264;color:#000000"><code>#c66264</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f2777a;color:#000000"><code>#f2777a</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f48f92;color:#000000"><code>#f48f92</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#7da77d;color:#000000"><code>#7da77d</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#99cc99;color:#000000"><code>#99cc99</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#abd5ab;color:#000000"><code>#abd5ab</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d1a754;color:#000000"><code>#d1a754</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffcc66;color:#000000"><code>#ffcc66</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffd582;color:#000000"><code>#ffd582</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#547da7;color:#000000"><code>#547da7</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#6699cc;color:#000000"><code>#6699cc</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#82abd5;color:#000000"><code>#82abd5</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a77da7;color:#000000"><code>#a77da7</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#cc99cc;color:#000000"><code>#cc99cc</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d5abd5;color:#000000"><code>#d5abd5</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#54a7a7;color:#000000"><code>#54a7a7</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#66cccc;color:#000000"><code>#66cccc</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#82d5d5;color:#000000"><code>#82d5d5</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cc7747;color:#000000"><code>#cc7747</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f99157;color:#000000"><code>#f99157</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#faa575;color:#000000"><code>#faa575</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#7d7d7d;color:#000000"><code>#7d7d7d</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#999999;color:#000000"><code>#999999</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#ababab;color:#000000"><code>#ababab</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#2d2d2d;color:#ffffff"><code>#2d2d2d</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#313131;color:#ffffff"><code>#313131</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#353535;color:#ffffff"><code>#353535</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#393939;color:#ffffff"><code>#393939</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#414141;color:#ffffff"><code>#414141</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#494949;color:#ffffff"><code>#494949</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#515151;color:#ffffff"><code>#515151</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#cccccc;color:#000000"><code>#cccccc</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#c4c4c4;color:#000000"><code>#c4c4c4</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#bbbbbb;color:#000000"><code>#bbbbbb</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#b2b2b2;color:#000000"><code>#b2b2b2</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#aaaaaa;color:#000000"><code>#aaaaaa</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a2a2a2;color:#000000"><code>#a2a2a2</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#999999;color:#000000"><code>#999999</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### tomorrow-light

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#a42122;color:#ffffff"><code>#a42122</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#c82829;color:#ffffff"><code>#c82829</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#d24f50;color:#000000"><code>#d24f50</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#5d7300;color:#ffffff"><code>#5d7300</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#718c00;color:#000000"><code>#718c00</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#8ba12e;color:#000000"><code>#8ba12e</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c09600;color:#000000"><code>#c09600</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#eab700;color:#000000"><code>#eab700</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#eec42e;color:#000000"><code>#eec42e</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#365d8f;color:#ffffff"><code>#365d8f</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#4271ae;color:#ffffff"><code>#4271ae</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#648bbd;color:#000000"><code>#648bbd</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#70498a;color:#ffffff"><code>#70498a</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#8959a8;color:#ffffff"><code>#8959a8</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#9e77b8;color:#000000"><code>#9e77b8</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#337d82;color:#ffffff"><code>#337d82</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#3e999f;color:#000000"><code>#3e999f</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#61abb0;color:#000000"><code>#61abb0</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c96f19;color:#000000"><code>#c96f19</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f5871f;color:#000000"><code>#f5871f</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f79d47;color:#000000"><code>#f79d47</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#747673;color:#ffffff"><code>#747673</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#8e908c;color:#000000"><code>#8e908c</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a2a4a1;color:#000000"><code>#a2a4a1</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#4d4d4c;color:#ffffff"><code>#4d4d4c</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#636361;color:#ffffff"><code>#636361</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#787a77;color:#000000"><code>#787a77</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#8e908c;color:#000000"><code>#8e908c</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#a6a7a5;color:#000000"><code>#a6a7a5</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#bebfbd;color:#000000"><code>#bebfbd</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#d6d6d6;color:#000000"><code>#d6d6d6</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#ffffff;color:#000000"><code>#ffffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#fcfcfc;color:#000000"><code>#fcfcfc</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#fafafa;color:#000000"><code>#fafafa</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f7f7f7;color:#000000"><code>#f7f7f7</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f4f4f4;color:#000000"><code>#f4f4f4</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f2f2f2;color:#000000"><code>#f2f2f2</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#efefef;color:#000000"><code>#efefef</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### tomorrow-night-blue

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#d18186;color:#000000"><code>#d18186</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#ff9da4;color:#000000"><code>#ff9da4</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ffafb4;color:#000000"><code>#ffafb4</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#abc68b;color:#000000"><code>#abc68b</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#d1f1a9;color:#000000"><code>#d1f1a9</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#d9f4b8;color:#000000"><code>#d9f4b8</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d1c38e;color:#000000"><code>#d1c38e</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffeead;color:#000000"><code>#ffeead</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fff1bc;color:#000000"><code>#fff1bc</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#99b3d1;color:#000000"><code>#99b3d1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#bbdaff;color:#000000"><code>#bbdaff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#c7e1ff;color:#000000"><code>#c7e1ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#c199d1;color:#000000"><code>#c199d1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#ebbbff;color:#000000"><code>#ebbbff</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#efc7ff;color:#000000"><code>#efc7ff</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#7dd1d1;color:#000000"><code>#7dd1d1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#99ffff;color:#000000"><code>#99ffff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#abffff;color:#000000"><code>#abffff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d1a275;color:#000000"><code>#d1a275</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffc58f;color:#000000"><code>#ffc58f</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffcfa3;color:#000000"><code>#ffcfa3</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#5d6d96;color:#ffffff"><code>#5d6d96</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#7285b7;color:#000000"><code>#7285b7</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#8b9bc4;color:#000000"><code>#8b9bc4</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#002451;color:#ffffff"><code>#002451</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#00295b;color:#ffffff"><code>#00295b</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#002f64;color:#ffffff"><code>#002f64</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#00346e;color:#ffffff"><code>#00346e</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#003879;color:#ffffff"><code>#003879</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#003b83;color:#ffffff"><code>#003b83</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#003f8e;color:#ffffff"><code>#003f8e</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#ffffff;color:#000000"><code>#ffffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#e8ebf3;color:#000000"><code>#e8ebf3</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#d0d6e7;color:#000000"><code>#d0d6e7</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#b8c2db;color:#000000"><code>#b8c2db</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a1aecf;color:#000000"><code>#a1aecf</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#8a99c3;color:#000000"><code>#8a99c3</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#7285b7;color:#000000"><code>#7285b7</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### tomorrow-night-bright

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#af4044;color:#ffffff"><code>#af4044</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#d54e53;color:#000000"><code>#d54e53</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#dd6e72;color:#000000"><code>#dd6e72</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#98a63d;color:#000000"><code>#98a63d</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#b9ca4a;color:#000000"><code>#b9ca4a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#c6d46b;color:#000000"><code>#c6d46b</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#bda23a;color:#000000"><code>#bda23a</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e7c547;color:#000000"><code>#e7c547</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ebcf68;color:#000000"><code>#ebcf68</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6488b3;color:#000000"><code>#6488b3</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#7aa6da;color:#000000"><code>#7aa6da</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#92b6e1;color:#000000"><code>#92b6e1</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a07cb1;color:#000000"><code>#a07cb1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c397d8;color:#000000"><code>#c397d8</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#ceaadf;color:#000000"><code>#ceaadf</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#5c9d91;color:#000000"><code>#5c9d91</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#70c0b1;color:#000000"><code>#70c0b1</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#8acbbf;color:#000000"><code>#8acbbf</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#bd7339;color:#000000"><code>#bd7339</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#e78c45;color:#000000"><code>#e78c45</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#eba166;color:#000000"><code>#eba166</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#7b7d7b;color:#000000"><code>#7b7d7b</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#969896;color:#000000"><code>#969896</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a9aba9;color:#000000"><code>#a9aba9</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#000000;color:#ffffff"><code>#000000</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#0e0e0e;color:#ffffff"><code>#0e0e0e</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#1c1c1c;color:#ffffff"><code>#1c1c1c</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#2a2a2a;color:#ffffff"><code>#2a2a2a</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#323232;color:#ffffff"><code>#323232</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#3a3a3a;color:#ffffff"><code>#3a3a3a</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#424242;color:#ffffff"><code>#424242</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eaeaea;color:#000000"><code>#eaeaea</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#dcdcdc;color:#000000"><code>#dcdcdc</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#cecfce;color:#000000"><code>#cecfce</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#c0c1c0;color:#000000"><code>#c0c1c0</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#b2b3b2;color:#000000"><code>#b2b3b2</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a4a6a4;color:#000000"><code>#a4a6a4</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#969896;color:#000000"><code>#969896</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [tomorrow-night source](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow-Night.vim); bundled license: `chriskempson-license.txt`.
- [tomorrow-night-eighties source](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow-Night-Eighties.vim); bundled license: `chriskempson-license.txt`.
- [tomorrow-light source](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow.vim); bundled license: `chriskempson-license.txt`.
- [tomorrow-night-blue source](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow-Night-Blue.vim); bundled license: `chriskempson-license.txt`.
- [tomorrow-night-bright source](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow-Night-Bright.vim); bundled license: `chriskempson-license.txt`.
