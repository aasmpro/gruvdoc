# Nightfox

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "nightfox"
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
| `nightfox` | dark |
| `duskfox` | dark |
| `nordfox` | dark |
| `terafox` | dark |
| `carbonfox` | dark |
| `dayfox` | light |
| `dawnfox` | light |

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

### nightfox

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#a54159;color:#ffffff"><code>#a54159</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#c94f6d;color:#000000"><code>#c94f6d</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#d36f87;color:#000000"><code>#d36f87</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#6a927e;color:#000000"><code>#6a927e</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#81b29a;color:#000000"><code>#81b29a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#98c0ac;color:#000000"><code>#98c0ac</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b49d5f;color:#000000"><code>#b49d5f</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#dbc074;color:#000000"><code>#dbc074</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e1cb8d;color:#000000"><code>#e1cb8d</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#5d80af;color:#000000"><code>#5d80af</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#719cd6;color:#000000"><code>#719cd6</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#8baedd;color:#000000"><code>#8baedd</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#8163af;color:#ffffff"><code>#8163af</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#9d79d6;color:#000000"><code>#9d79d6</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#af91dd;color:#000000"><code>#af91dd</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#51a8aa;color:#000000"><code>#51a8aa</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#63cdcf;color:#000000"><code>#63cdcf</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#7fd6d8;color:#000000"><code>#7fd6d8</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c88550;color:#000000"><code>#c88550</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f4a261;color:#000000"><code>#f4a261</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f6b37d;color:#000000"><code>#f6b37d</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#5e6977;color:#ffffff"><code>#5e6977</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#738091;color:#000000"><code>#738091</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#8c97a5;color:#000000"><code>#8c97a5</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#131a24;color:#ffffff"><code>#131a24</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#161e2a;color:#ffffff"><code>#161e2a</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#192330;color:#ffffff"><code>#192330</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#212e3f;color:#ffffff"><code>#212e3f</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#29394f;color:#ffffff"><code>#29394f</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#31445e;color:#ffffff"><code>#31445e</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#39506d;color:#ffffff"><code>#39506d</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#dfdfe0;color:#000000"><code>#dfdfe0</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#dadadc;color:#000000"><code>#dadadc</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#d6d6d7;color:#000000"><code>#d6d6d7</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#cdcecf;color:#000000"><code>#cdcecf</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#aeafb0;color:#000000"><code>#aeafb0</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#9099a6;color:#000000"><code>#9099a6</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#71839b;color:#000000"><code>#71839b</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### duskfox

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c15b78;color:#000000"><code>#c15b78</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#eb6f92;color:#000000"><code>#eb6f92</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ef89a6;color:#000000"><code>#ef89a6</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#869c73;color:#000000"><code>#869c73</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a3be8c;color:#000000"><code>#a3be8c</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b4caa1;color:#000000"><code>#b4caa1</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#ca9e62;color:#000000"><code>#ca9e62</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f6c177;color:#000000"><code>#f6c177</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f8cc8f;color:#000000"><code>#f8cc8f</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#478299;color:#000000"><code>#478299</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#569fba;color:#000000"><code>#569fba</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#74b0c6;color:#000000"><code>#74b0c6</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a189bd;color:#000000"><code>#a189bd</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c4a7e7;color:#000000"><code>#c4a7e7</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#cfb7eb;color:#000000"><code>#cfb7eb</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#80aab1;color:#000000"><code>#80aab1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9ccfd8;color:#000000"><code>#9ccfd8</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#aed8df;color:#000000"><code>#aed8df</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#c07e7c;color:#000000"><code>#c07e7c</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ea9a97;color:#000000"><code>#ea9a97</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#eeacaa;color:#000000"><code>#eeacaa</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#6a6680;color:#ffffff"><code>#6a6680</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#817c9c;color:#000000"><code>#817c9c</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#9894ae;color:#000000"><code>#9894ae</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#191726;color:#ffffff"><code>#191726</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#1e1c2e;color:#ffffff"><code>#1e1c2e</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#232136;color:#ffffff"><code>#232136</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#2d2a45;color:#ffffff"><code>#2d2a45</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#373354;color:#ffffff"><code>#373354</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#413c64;color:#ffffff"><code>#413c64</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#4b4673;color:#ffffff"><code>#4b4673</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eae8ff;color:#000000"><code>#eae8ff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#e5e3fa;color:#000000"><code>#e5e3fa</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#e0def4;color:#000000"><code>#e0def4</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#d6d4ea;color:#000000"><code>#d6d4ea</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#cdcbe0;color:#000000"><code>#cdcbe0</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#9e9ab3;color:#000000"><code>#9e9ab3</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#6e6a86;color:#ffffff"><code>#6e6a86</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### nordfox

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
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#a56b58;color:#000000"><code>#a56b58</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#c9826b;color:#000000"><code>#c9826b</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#d39886;color:#000000"><code>#d39886</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#4f5d71;color:#ffffff"><code>#4f5d71</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#60728a;color:#ffffff"><code>#60728a</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#7d8b9f;color:#000000"><code>#7d8b9f</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#232831;color:#ffffff"><code>#232831</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#282e38;color:#ffffff"><code>#282e38</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#2e3440;color:#ffffff"><code>#2e3440</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#39404f;color:#ffffff"><code>#39404f</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#444c5e;color:#ffffff"><code>#444c5e</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#4f586e;color:#ffffff"><code>#4f586e</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#5a657d;color:#ffffff"><code>#5a657d</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#e5e9f0;color:#000000"><code>#e5e9f0</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#d9dce0;color:#000000"><code>#d9dce0</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#cdcecf;color:#000000"><code>#cdcecf</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#c7cdd9;color:#000000"><code>#c7cdd9</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#abb1bb;color:#000000"><code>#abb1bb</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#9499a2;color:#000000"><code>#9499a2</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#7e8188;color:#000000"><code>#7e8188</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### terafox

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#be4b42;color:#ffffff"><code>#be4b42</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e85c51;color:#000000"><code>#e85c51</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ec7970;color:#000000"><code>#ec7970</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#648684;color:#000000"><code>#648684</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#7aa4a1;color:#000000"><code>#7aa4a1</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#92b4b2;color:#000000"><code>#92b4b2</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#cf8668;color:#000000"><code>#cf8668</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fda47f;color:#000000"><code>#fda47f</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#fdb496;color:#000000"><code>#fdb496</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#4a798b;color:#ffffff"><code>#4a798b</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#5a93aa;color:#000000"><code>#5a93aa</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#78a6b9;color:#000000"><code>#78a6b9</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#8e4b66;color:#ffffff"><code>#8e4b66</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#ad5c7c;color:#000000"><code>#ad5c7c</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#bc7994;color:#000000"><code>#bc7994</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#84a8b1;color:#000000"><code>#84a8b1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#a1cdd8;color:#000000"><code>#a1cdd8</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#b2d6df;color:#000000"><code>#b2d6df</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d16b3c;color:#000000"><code>#d16b3c</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff8349;color:#000000"><code>#ff8349</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff996a;color:#000000"><code>#ff996a</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#596872;color:#ffffff"><code>#596872</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#6d7f8b;color:#000000"><code>#6d7f8b</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#8796a0;color:#000000"><code>#8796a0</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#0f1c1e;color:#ffffff"><code>#0f1c1e</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#122023;color:#ffffff"><code>#122023</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#152528;color:#ffffff"><code>#152528</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#1d3337;color:#ffffff"><code>#1d3337</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#254147;color:#ffffff"><code>#254147</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#29484e;color:#ffffff"><code>#29484e</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#2d4f56;color:#ffffff"><code>#2d4f56</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eaeeee;color:#000000"><code>#eaeeee</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#eaecec;color:#000000"><code>#eaecec</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#ebebeb;color:#000000"><code>#ebebeb</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#e6eaea;color:#000000"><code>#e6eaea</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#cbd9d8;color:#000000"><code>#cbd9d8</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#92aaaa;color:#000000"><code>#92aaaa</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#587b7b;color:#ffffff"><code>#587b7b</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### carbonfox

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c3447b;color:#ffffff"><code>#c3447b</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#ee5396;color:#000000"><code>#ee5396</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f172a9;color:#000000"><code>#f172a9</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#1e9c57;color:#000000"><code>#1e9c57</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#25be6a;color:#000000"><code>#25be6a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#4cca85;color:#000000"><code>#4cca85</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#079b99;color:#000000"><code>#079b99</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#08bdba;color:#000000"><code>#08bdba</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#34c9c6;color:#000000"><code>#34c9c6</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#628bd1;color:#000000"><code>#628bd1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#78a9ff;color:#000000"><code>#78a9ff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#90b8ff;color:#000000"><code>#90b8ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#9c7ad1;color:#000000"><code>#9c7ad1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#be95ff;color:#000000"><code>#be95ff</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#caa8ff;color:#000000"><code>#caa8ff</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#2a91d1;color:#000000"><code>#2a91d1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#33b1ff;color:#000000"><code>#33b1ff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#58bfff;color:#000000"><code>#58bfff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#32b4b2;color:#000000"><code>#32b4b2</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#3ddbd9;color:#000000"><code>#3ddbd9</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#60e1e0;color:#000000"><code>#60e1e0</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#5a5b5c;color:#ffffff"><code>#5a5b5c</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#6e6f70;color:#ffffff"><code>#6e6f70</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#88898a;color:#000000"><code>#88898a</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#0c0c0c;color:#ffffff"><code>#0c0c0c</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#111111;color:#ffffff"><code>#111111</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#161616;color:#ffffff"><code>#161616</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#252525;color:#ffffff"><code>#252525</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#353535;color:#ffffff"><code>#353535</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#444444;color:#ffffff"><code>#444444</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#535353;color:#ffffff"><code>#535353</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#f9fbff;color:#000000"><code>#f9fbff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f6f8fc;color:#000000"><code>#f6f8fc</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f2f4f8;color:#000000"><code>#f2f4f8</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#dfdfe0;color:#000000"><code>#dfdfe0</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#b6b8bb;color:#000000"><code>#b6b8bb</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#989a9c;color:#000000"><code>#989a9c</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#7b7c7e;color:#000000"><code>#7b7c7e</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### dayfox

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#871c27;color:#ffffff"><code>#871c27</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#a5222f;color:#ffffff"><code>#a5222f</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#b54a54;color:#ffffff"><code>#b54a54</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#2f553a;color:#ffffff"><code>#2f553a</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#396847;color:#ffffff"><code>#396847</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#5d8368;color:#000000"><code>#5d8368</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#8d4502;color:#ffffff"><code>#8d4502</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ac5402;color:#ffffff"><code>#ac5402</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#bb7330;color:#000000"><code>#bb7330</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#213b8b;color:#ffffff"><code>#213b8b</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#2848a9;color:#ffffff"><code>#2848a9</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#4f69b8;color:#ffffff"><code>#4f69b8</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#5a2aa9;color:#ffffff"><code>#5a2aa9</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#6e33ce;color:#ffffff"><code>#6e33ce</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#8858d7;color:#ffffff"><code>#8858d7</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#216369;color:#ffffff"><code>#216369</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#287980;color:#ffffff"><code>#287980</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#4f9197;color:#000000"><code>#4f9197</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#7a4e50;color:#ffffff"><code>#7a4e50</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#955f61;color:#ffffff"><code>#955f61</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#a87c7d;color:#000000"><code>#a87c7d</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#6b645d;color:#ffffff"><code>#6b645d</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#837a72;color:#000000"><code>#837a72</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#99928b;color:#000000"><code>#99928b</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#302b5d;color:#ffffff"><code>#302b5d</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#362b5c;color:#ffffff"><code>#362b5c</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#3d2b5a;color:#ffffff"><code>#3d2b5a</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#643f61;color:#ffffff"><code>#643f61</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#824d5b;color:#ffffff"><code>#824d5b</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#ba9b9e;color:#000000"><code>#ba9b9e</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f2e9e1;color:#000000"><code>#f2e9e1</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#f6f2ee;color:#000000"><code>#f6f2ee</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#ede7e1;color:#000000"><code>#ede7e1</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#e4dcd4;color:#000000"><code>#e4dcd4</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#dbd1dd;color:#000000"><code>#dbd1dd</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#d3c7bb;color:#000000"><code>#d3c7bb</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#bebcb4;color:#000000"><code>#bebcb4</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#aab0ad;color:#000000"><code>#aab0ad</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### dawnfox

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#945164;color:#ffffff"><code>#945164</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#b4637a;color:#000000"><code>#b4637a</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#c27f92;color:#000000"><code>#c27f92</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#506f5f;color:#ffffff"><code>#506f5f</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#618774;color:#000000"><code>#618774</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#7d9d8d;color:#000000"><code>#7d9d8d</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#c0812b;color:#000000"><code>#c0812b</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ea9d34;color:#000000"><code>#ea9d34</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#eeaf59;color:#000000"><code>#eeaf59</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#21566b;color:#ffffff"><code>#21566b</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#286983;color:#ffffff"><code>#286983</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#4f8499;color:#000000"><code>#4f8499</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#76648b;color:#ffffff"><code>#76648b</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#907aa9;color:#000000"><code>#907aa9</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#a492b8;color:#000000"><code>#a492b8</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#477982;color:#ffffff"><code>#477982</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#56949f;color:#000000"><code>#56949f</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#74a7b0;color:#000000"><code>#74a7b0</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#b06b67;color:#000000"><code>#b06b67</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#d7827e;color:#000000"><code>#d7827e</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#de9895;color:#000000"><code>#de9895</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#7d7987;color:#000000"><code>#7d7987</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#9893a5;color:#000000"><code>#9893a5</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#aba6b5;color:#000000"><code>#aba6b5</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#4c4769;color:#ffffff"><code>#4c4769</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#524c71;color:#ffffff"><code>#524c71</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#575279;color:#ffffff"><code>#575279</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#625c87;color:#ffffff"><code>#625c87</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#a8a3b3;color:#000000"><code>#a8a3b3</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#c6c6d2;color:#000000"><code>#c6c6d2</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#e5e9f0;color:#000000"><code>#e5e9f0</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#faf4ed;color:#000000"><code>#faf4ed</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f2ece6;color:#000000"><code>#f2ece6</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#ebe5df;color:#000000"><code>#ebe5df</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#ebe0df;color:#000000"><code>#ebe0df</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#ebdfe4;color:#000000"><code>#ebdfe4</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#d4cfd6;color:#000000"><code>#d4cfd6</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#bdbfc9;color:#000000"><code>#bdbfc9</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [nightfox source](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/nightfox.lua); bundled license: `EdenEast-license.txt`.
- [duskfox source](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/duskfox.lua); bundled license: `EdenEast-license.txt`.
- [nordfox source](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/nordfox.lua); bundled license: `EdenEast-license.txt`.
- [terafox source](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/terafox.lua); bundled license: `EdenEast-license.txt`.
- [carbonfox source](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/carbonfox.lua); bundled license: `EdenEast-license.txt`.
- [dayfox source](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/dayfox.lua); bundled license: `EdenEast-license.txt`.
- [dawnfox source](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/dawnfox.lua); bundled license: `EdenEast-license.txt`.
