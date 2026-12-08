# Tokyo Night

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "tokyo-night"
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
| `tokyo-night` | dark |
| `tokyo-night-storm` | dark |
| `tokyo-night-moon` | dark |
| `tokyo-night-day` | light |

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

### tokyo-night

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#cb6174;color:#000000"><code>#cb6174</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f7768e;color:#000000"><code>#f7768e</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f88fa2;color:#000000"><code>#f88fa2</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#82a957;color:#000000"><code>#82a957</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#9ece6a;color:#000000"><code>#9ece6a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#afd785;color:#000000"><code>#afd785</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b89055;color:#000000"><code>#b89055</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e0af68;color:#000000"><code>#e0af68</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e6bd83;color:#000000"><code>#e6bd83</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6485cb;color:#000000"><code>#6485cb</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#7aa2f7;color:#000000"><code>#7aa2f7</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#92b3f8;color:#000000"><code>#92b3f8</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#997ecb;color:#000000"><code>#997ecb</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#bb9af7;color:#000000"><code>#bb9af7</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#c7acf8;color:#000000"><code>#c7acf8</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#67aad1;color:#000000"><code>#67aad1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#7dcfff;color:#000000"><code>#7dcfff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#94d8ff;color:#000000"><code>#94d8ff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d18252;color:#000000"><code>#d18252</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff9e64;color:#000000"><code>#ff9e64</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffaf80;color:#000000"><code>#ffaf80</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#474e70;color:#ffffff"><code>#474e70</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#565f89;color:#ffffff"><code>#565f89</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#747c9e;color:#000000"><code>#747c9e</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#0c0e14;color:#ffffff"><code>#0c0e14</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#16161e;color:#ffffff"><code>#16161e</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#1a1b26;color:#ffffff"><code>#1a1b26</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#292e42;color:#ffffff"><code>#292e42</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#3b4261;color:#ffffff"><code>#3b4261</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#414868;color:#ffffff"><code>#414868</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#545c7e;color:#ffffff"><code>#545c7e</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#c0caf5;color:#000000"><code>#c0caf5</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#b8c2eb;color:#000000"><code>#b8c2eb</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#b1b9e0;color:#000000"><code>#b1b9e0</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a9b1d6;color:#000000"><code>#a9b1d6</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#979fc5;color:#000000"><code>#979fc5</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#858cb3;color:#000000"><code>#858cb3</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#737aa2;color:#000000"><code>#737aa2</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### tokyo-night-storm

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#cb6174;color:#000000"><code>#cb6174</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f7768e;color:#000000"><code>#f7768e</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f88fa2;color:#000000"><code>#f88fa2</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#82a957;color:#000000"><code>#82a957</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#9ece6a;color:#000000"><code>#9ece6a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#afd785;color:#000000"><code>#afd785</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#b89055;color:#000000"><code>#b89055</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e0af68;color:#000000"><code>#e0af68</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e6bd83;color:#000000"><code>#e6bd83</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6485cb;color:#000000"><code>#6485cb</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#7aa2f7;color:#000000"><code>#7aa2f7</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#92b3f8;color:#000000"><code>#92b3f8</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#997ecb;color:#000000"><code>#997ecb</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#bb9af7;color:#000000"><code>#bb9af7</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#c7acf8;color:#000000"><code>#c7acf8</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#67aad1;color:#000000"><code>#67aad1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#7dcfff;color:#000000"><code>#7dcfff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#94d8ff;color:#000000"><code>#94d8ff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d18252;color:#000000"><code>#d18252</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff9e64;color:#000000"><code>#ff9e64</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffaf80;color:#000000"><code>#ffaf80</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#474e70;color:#ffffff"><code>#474e70</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#565f89;color:#ffffff"><code>#565f89</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#747c9e;color:#000000"><code>#747c9e</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1b1e2d;color:#ffffff"><code>#1b1e2d</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#1f2335;color:#ffffff"><code>#1f2335</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#24283b;color:#ffffff"><code>#24283b</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#292e42;color:#ffffff"><code>#292e42</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#3b4261;color:#ffffff"><code>#3b4261</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#414868;color:#ffffff"><code>#414868</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#545c7e;color:#ffffff"><code>#545c7e</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#c0caf5;color:#000000"><code>#c0caf5</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#b8c2eb;color:#000000"><code>#b8c2eb</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#b1b9e0;color:#000000"><code>#b1b9e0</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a9b1d6;color:#000000"><code>#a9b1d6</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#979fc5;color:#000000"><code>#979fc5</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#858cb3;color:#000000"><code>#858cb3</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#737aa2;color:#000000"><code>#737aa2</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### tokyo-night-moon

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#d16068;color:#000000"><code>#d16068</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#ff757f;color:#000000"><code>#ff757f</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ff8e96;color:#000000"><code>#ff8e96</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#a0be74;color:#000000"><code>#a0be74</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#c3e88d;color:#000000"><code>#c3e88d</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#ceeca2;color:#000000"><code>#ceeca2</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d1a362;color:#000000"><code>#d1a362</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffc777;color:#000000"><code>#ffc777</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffd18f;color:#000000"><code>#ffd18f</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6b8bd1;color:#000000"><code>#6b8bd1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#82aaff;color:#000000"><code>#82aaff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b9ff;color:#000000"><code>#98b9ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#9d7dd1;color:#000000"><code>#9d7dd1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c099ff;color:#000000"><code>#c099ff</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#cbabff;color:#000000"><code>#cbabff</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#6eb8cf;color:#000000"><code>#6eb8cf</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#86e1fc;color:#000000"><code>#86e1fc</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9ce6fd;color:#000000"><code>#9ce6fd</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d17b59;color:#000000"><code>#d17b59</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ff966c;color:#000000"><code>#ff966c</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffa986;color:#000000"><code>#ffa986</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#515988;color:#ffffff"><code>#515988</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#636da6;color:#ffffff"><code>#636da6</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#7f87b6;color:#000000"><code>#7f87b6</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#191b29;color:#ffffff"><code>#191b29</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#1e2030;color:#ffffff"><code>#1e2030</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#222436;color:#ffffff"><code>#222436</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#2f334d;color:#ffffff"><code>#2f334d</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#3b4261;color:#ffffff"><code>#3b4261</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#444a73;color:#ffffff"><code>#444a73</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#545c7e;color:#ffffff"><code>#545c7e</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#c8d3f5;color:#000000"><code>#c8d3f5</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#b1bbe1;color:#000000"><code>#b1bbe1</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#99a3cc;color:#000000"><code>#99a3cc</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#828bb8;color:#000000"><code>#828bb8</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#7d85b1;color:#000000"><code>#7d85b1</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#7880a9;color:#000000"><code>#7880a9</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#737aa2;color:#000000"><code>#737aa2</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### tokyo-night-day

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#a23737;color:#ffffff"><code>#a23737</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#c64343;color:#ffffff"><code>#c64343</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#d06565;color:#000000"><code>#d06565</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#48602f;color:#ffffff"><code>#48602f</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#587539;color:#ffffff"><code>#587539</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#768e5d;color:#000000"><code>#768e5d</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#735933;color:#ffffff"><code>#735933</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#8c6c3e;color:#ffffff"><code>#8c6c3e</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#a18661;color:#000000"><code>#a18661</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#2667bf;color:#ffffff"><code>#2667bf</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#2e7de9;color:#000000"><code>#2e7de9</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#5494ed;color:#000000"><code>#5494ed</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#7d45c6;color:#ffffff"><code>#7d45c6</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#9854f1;color:#000000"><code>#9854f1</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#ab73f4;color:#000000"><code>#ab73f4</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#146978;color:#ffffff"><code>#146978</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#188092;color:#ffffff"><code>#188092</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#4297a6;color:#000000"><code>#4297a6</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#914b00;color:#ffffff"><code>#914b00</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#b15c00;color:#ffffff"><code>#b15c00</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#bf792e;color:#000000"><code>#bf792e</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#6c7394;color:#ffffff"><code>#6c7394</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#848cb5;color:#000000"><code>#848cb5</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#9aa1c2;color:#000000"><code>#9aa1c2</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#3760bf;color:#ffffff"><code>#3760bf</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#4765b3;color:#ffffff"><code>#4765b3</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#586ba6;color:#ffffff"><code>#586ba6</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#68709a;color:#ffffff"><code>#68709a</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#7179a3;color:#000000"><code>#7179a3</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#7b83ac;color:#000000"><code>#7b83ac</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#848cb5;color:#000000"><code>#848cb5</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#e1e2e7;color:#000000"><code>#e1e2e7</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#d8dce5;color:#000000"><code>#d8dce5</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#d0d5e3;color:#000000"><code>#d0d5e3</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#cacede;color:#000000"><code>#cacede</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#c4c8da;color:#000000"><code>#c4c8da</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#b6bbd2;color:#000000"><code>#b6bbd2</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a8aecb;color:#000000"><code>#a8aecb</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [tokyo-night source](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/lua/tokyonight/colors/night.lua); bundled license: `folke-tokyonight.nvim-license.txt`.
- [tokyo-night source](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/lua/tokyonight/colors/storm.lua); bundled license: `folke-tokyonight.nvim-license.txt`.
- [tokyo-night-moon source](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/lua/tokyonight/colors/moon.lua); bundled license: `folke-tokyonight.nvim-license.txt`.
- [tokyo-night-day source](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/extras/vim/colors/tokyonight-day.vim); bundled license: `folke-tokyonight.nvim-license.txt`.
