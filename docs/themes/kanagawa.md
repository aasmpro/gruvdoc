# Kanagawa

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "kanagawa-wave"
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
| `kanagawa-wave` | dark |
| `kanagawa-dragon` | dark |
| `kanagawa-lotus` | light |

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

### kanagawa-wave

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#a03437;color:#ffffff"><code>#a03437</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#c34043;color:#ffffff"><code>#c34043</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ce6265;color:#000000"><code>#ce6265</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#617957;color:#ffffff"><code>#617957</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#76946a;color:#000000"><code>#76946a</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#8fa785;color:#000000"><code>#8fa785</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#9d865a;color:#000000"><code>#9d865a</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#c0a36e;color:#000000"><code>#c0a36e</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#cbb488;color:#000000"><code>#cbb488</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6780b1;color:#000000"><code>#6780b1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#7e9cd8;color:#000000"><code>#7e9cd8</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#95aedf;color:#000000"><code>#95aedf</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#7a6897;color:#ffffff"><code>#7a6897</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#957fb8;color:#000000"><code>#957fb8</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#a896c5;color:#000000"><code>#a896c5</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#577a70;color:#ffffff"><code>#577a70</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#6a9589;color:#000000"><code>#6a9589</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#85a89e;color:#000000"><code>#85a89e</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#d18354;color:#000000"><code>#d18354</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffa066;color:#000000"><code>#ffa066</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#ffb182;color:#000000"><code>#ffb182</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#454559;color:#ffffff"><code>#454559</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#54546d;color:#ffffff"><code>#54546d</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#737387;color:#ffffff"><code>#737387</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#16161d;color:#ffffff"><code>#16161d</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#181820;color:#ffffff"><code>#181820</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#1a1a22;color:#ffffff"><code>#1a1a22</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#1f1f28;color:#ffffff"><code>#1f1f28</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#2a2a37;color:#ffffff"><code>#2a2a37</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#363646;color:#ffffff"><code>#363646</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#54546d;color:#ffffff"><code>#54546d</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#dcd7ba;color:#000000"><code>#dcd7ba</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#d5cfad;color:#000000"><code>#d5cfad</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#cfc8a0;color:#000000"><code>#cfc8a0</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#c8c093;color:#000000"><code>#c8c093</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#aba685;color:#000000"><code>#aba685</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#8f8b77;color:#000000"><code>#8f8b77</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#727169;color:#ffffff"><code>#727169</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### kanagawa-dragon

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#a15f5a;color:#ffffff"><code>#a15f5a</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#c4746e;color:#000000"><code>#c4746e</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#cf8d88;color:#000000"><code>#cf8d88</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#717e65;color:#000000"><code>#717e65</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#8a9a7b;color:#000000"><code>#8a9a7b</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#9fac93;color:#000000"><code>#9fac93</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#a19271;color:#000000"><code>#a19271</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#c4b28a;color:#000000"><code>#c4b28a</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#cfc09f;color:#000000"><code>#cfc09f</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#728690;color:#000000"><code>#728690</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#8ba4b0;color:#000000"><code>#8ba4b0</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#a0b4be;color:#000000"><code>#a0b4be</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#857886;color:#000000"><code>#857886</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#a292a3;color:#000000"><code>#a292a3</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#b3a6b4;color:#000000"><code>#b3a6b4</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#748685;color:#000000"><code>#748685</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#8ea4a2;color:#000000"><code>#8ea4a2</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#a2b4b3;color:#000000"><code>#a2b4b3</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#957865;color:#000000"><code>#957865</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#b6927b;color:#000000"><code>#b6927b</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#c3a693;color:#000000"><code>#c3a693</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#504d4a;color:#ffffff"><code>#504d4a</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#625e5a;color:#ffffff"><code>#625e5a</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#7e7b78;color:#000000"><code>#7e7b78</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#0d0c0c;color:#ffffff"><code>#0d0c0c</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#12120f;color:#ffffff"><code>#12120f</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#181616;color:#ffffff"><code>#181616</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#1d1c19;color:#ffffff"><code>#1d1c19</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#282727;color:#ffffff"><code>#282727</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#393836;color:#ffffff"><code>#393836</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#625e5a;color:#ffffff"><code>#625e5a</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#c5c9c5;color:#000000"><code>#c5c9c5</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#b6b8b0;color:#000000"><code>#b6b8b0</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a6a69c;color:#000000"><code>#a6a69c</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#a2a098;color:#000000"><code>#a2a098</code> · <code>light-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#9e9b93;color:#000000"><code>#9e9b93</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#8c8f8a;color:#000000"><code>#8c8f8a</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#7a8382;color:#000000"><code>#7a8382</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### kanagawa-lotus

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#a43444;color:#ffffff"><code>#a43444</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#c84053;color:#ffffff"><code>#c84053</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#d26272;color:#000000"><code>#d26272</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#5b7040;color:#ffffff"><code>#5b7040</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#6f894e;color:#000000"><code>#6f894e</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#899e6e;color:#000000"><code>#899e6e</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#625d34;color:#ffffff"><code>#625d34</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#77713f;color:#ffffff"><code>#77713f</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#8f8b62;color:#000000"><code>#8f8b62</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#3f567f;color:#ffffff"><code>#3f567f</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#4d699b;color:#ffffff"><code>#4d699b</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#6d84ad;color:#000000"><code>#6d84ad</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#503e6b;color:#ffffff"><code>#503e6b</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#624c83;color:#ffffff"><code>#624c83</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#7e6c99;color:#ffffff"><code>#7e6c99</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#496560;color:#ffffff"><code>#496560</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#597b75;color:#ffffff"><code>#597b75</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#77938e;color:#000000"><code>#77938e</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#a75900;color:#ffffff"><code>#a75900</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#cc6d00;color:#000000"><code>#cc6d00</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#d5872e;color:#000000"><code>#d5872e</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#717069;color:#ffffff"><code>#717069</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#8a8980;color:#000000"><code>#8a8980</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#9f9e97;color:#000000"><code>#9f9e97</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#43436c;color:#ffffff"><code>#43436c</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#4c4c68;color:#ffffff"><code>#4c4c68</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#545464;color:#ffffff"><code>#545464</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#626162;color:#ffffff"><code>#626162</code> · <code>dark-3</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#716e61;color:#ffffff"><code>#716e61</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#7e7c70;color:#000000"><code>#7e7c70</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#8a8980;color:#000000"><code>#8a8980</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#f2ecbc;color:#000000"><code>#f2ecbc</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#e5ddb0;color:#000000"><code>#e5ddb0</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#e7dba0;color:#000000"><code>#e7dba0</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#dcd7ba;color:#000000"><code>#dcd7ba</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#e4d794;color:#000000"><code>#e4d794</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#dcd5ac;color:#000000"><code>#dcd5ac</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#d5cea3;color:#000000"><code>#d5cea3</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [kanagawa-wave source](https://raw.githubusercontent.com/rebelot/kanagawa.nvim/bb85e4bfc8d89b0e62c8fa53ccdd13d12e2f77b3/lua/kanagawa/colors.lua); bundled license: `rebelot-license.txt`.
