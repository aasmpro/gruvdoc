# Material Theme

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "material"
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
| `material` | dark |
| `material-darker` | dark |
| `material-palenight` | dark |
| `material-lighter` | light |
| `material-ocean` | dark |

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

### material

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c55d62;color:#000000"><code>#c55d62</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f07178;color:#000000"><code>#f07178</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f38b90;color:#000000"><code>#f38b90</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#a0be74;color:#000000"><code>#a0be74</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#c3e88d;color:#000000"><code>#c3e88d</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#ceeca2;color:#000000"><code>#ceeca2</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d1a658;color:#000000"><code>#d1a658</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffcb6b;color:#000000"><code>#ffcb6b</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffd486;color:#000000"><code>#ffd486</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6b8bd1;color:#000000"><code>#6b8bd1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#82aaff;color:#000000"><code>#82aaff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b9ff;color:#000000"><code>#98b9ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a378c0;color:#000000"><code>#a378c0</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c792ea;color:#000000"><code>#c792ea</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d1a6ee;color:#000000"><code>#d1a6ee</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#70b5d1;color:#000000"><code>#70b5d1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#89ddff;color:#000000"><code>#89ddff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9ee3ff;color:#000000"><code>#9ee3ff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cb7359;color:#000000"><code>#cb7359</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f78c6c;color:#000000"><code>#f78c6c</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f8a186;color:#000000"><code>#f8a186</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#455a64;color:#ffffff"><code>#455a64</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#546e7a;color:#ffffff"><code>#546e7a</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#738892;color:#000000"><code>#738892</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1e272c;color:#ffffff"><code>#1e272c</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#1c2c30;color:#ffffff"><code>#1c2c30</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#25363b;color:#ffffff"><code>#25363b</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#354a51;color:#ffffff"><code>#354a51</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#355058;color:#ffffff"><code>#355058</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#3e5f64;color:#ffffff"><code>#3e5f64</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#426367;color:#ffffff"><code>#426367</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eeffff;color:#000000"><code>#eeffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#d9e9ec;color:#000000"><code>#d9e9ec</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#c5d4d8;color:#000000"><code>#c5d4d8</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#b0bec5;color:#000000"><code>#b0bec5</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#8e999e;color:#000000"><code>#8e999e</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#6d7576;color:#ffffff"><code>#6d7576</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#4b504f;color:#ffffff"><code>#4b504f</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### material-darker

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c55d62;color:#000000"><code>#c55d62</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f07178;color:#000000"><code>#f07178</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f38b90;color:#000000"><code>#f38b90</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#a0be74;color:#000000"><code>#a0be74</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#c3e88d;color:#000000"><code>#c3e88d</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#ceeca2;color:#000000"><code>#ceeca2</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d1a658;color:#000000"><code>#d1a658</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffcb6b;color:#000000"><code>#ffcb6b</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffd486;color:#000000"><code>#ffd486</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6b8bd1;color:#000000"><code>#6b8bd1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#82aaff;color:#000000"><code>#82aaff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b9ff;color:#000000"><code>#98b9ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a378c0;color:#000000"><code>#a378c0</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c792ea;color:#000000"><code>#c792ea</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d1a6ee;color:#000000"><code>#d1a6ee</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#70b5d1;color:#000000"><code>#70b5d1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#89ddff;color:#000000"><code>#89ddff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9ee3ff;color:#000000"><code>#9ee3ff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cb7359;color:#000000"><code>#cb7359</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f78c6c;color:#000000"><code>#f78c6c</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f8a186;color:#000000"><code>#f8a186</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#424242;color:#ffffff"><code>#424242</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#515151;color:#ffffff"><code>#515151</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#707070;color:#ffffff"><code>#707070</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1a1a1a;color:#ffffff"><code>#1a1a1a</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#212121;color:#ffffff"><code>#212121</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#323232;color:#ffffff"><code>#323232</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#343434;color:#ffffff"><code>#343434</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#3f3f3f;color:#ffffff"><code>#3f3f3f</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#424242;color:#ffffff"><code>#424242</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#474747;color:#ffffff"><code>#474747</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eeffff;color:#000000"><code>#eeffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#d9e9ec;color:#000000"><code>#d9e9ec</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#c5d4d8;color:#000000"><code>#c5d4d8</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#b0bec5;color:#000000"><code>#b0bec5</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#a4adb2;color:#000000"><code>#a4adb2</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#989c9e;color:#000000"><code>#989c9e</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#8c8b8b;color:#000000"><code>#8c8b8b</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### material-palenight

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c55d62;color:#000000"><code>#c55d62</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f07178;color:#000000"><code>#f07178</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f38b90;color:#000000"><code>#f38b90</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#a0be74;color:#000000"><code>#a0be74</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#c3e88d;color:#000000"><code>#c3e88d</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#ceeca2;color:#000000"><code>#ceeca2</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d1a658;color:#000000"><code>#d1a658</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffcb6b;color:#000000"><code>#ffcb6b</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffd486;color:#000000"><code>#ffd486</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6b8bd1;color:#000000"><code>#6b8bd1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#82aaff;color:#000000"><code>#82aaff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b9ff;color:#000000"><code>#98b9ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a378c0;color:#000000"><code>#a378c0</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c792ea;color:#000000"><code>#c792ea</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d1a6ee;color:#000000"><code>#d1a6ee</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#70b5d1;color:#000000"><code>#70b5d1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#89ddff;color:#000000"><code>#89ddff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9ee3ff;color:#000000"><code>#9ee3ff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cb7359;color:#000000"><code>#cb7359</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f78c6c;color:#000000"><code>#f78c6c</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f8a186;color:#000000"><code>#f8a186</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#545a7a;color:#ffffff"><code>#545a7a</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#676e95;color:#ffffff"><code>#676e95</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#8288a8;color:#000000"><code>#8288a8</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1b1e2b;color:#ffffff"><code>#1b1e2b</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#202331;color:#ffffff"><code>#202331</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#292d3e;color:#ffffff"><code>#292d3e</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#364367;color:#ffffff"><code>#364367</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#444267;color:#ffffff"><code>#444267</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#414863;color:#ffffff"><code>#414863</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#515772;color:#ffffff"><code>#515772</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eeffff;color:#000000"><code>#eeffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#d6e3ee;color:#000000"><code>#d6e3ee</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#bec8de;color:#000000"><code>#bec8de</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a6accd;color:#000000"><code>#a6accd</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#949cc5;color:#000000"><code>#949cc5</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#838cbc;color:#000000"><code>#838cbc</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#717cb4;color:#000000"><code>#717cb4</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### material-lighter

Display mode: **light**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#bc2f2b;color:#ffffff"><code>#bc2f2b</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#e53935;color:#000000"><code>#e53935</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#ea5d59;color:#000000"><code>#ea5d59</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#779749;color:#000000"><code>#779749</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#91b859;color:#000000"><code>#91b859</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#a5c577;color:#000000"><code>#a5c577</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#ca862b;color:#000000"><code>#ca862b</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f6a434;color:#000000"><code>#f6a434</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#f8b459;color:#000000"><code>#f8b459</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#506b97;color:#ffffff"><code>#506b97</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#6182b8;color:#000000"><code>#6182b8</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#7d98c5;color:#000000"><code>#7d98c5</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#663fd1;color:#ffffff"><code>#663fd1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#7c4dff;color:#ffffff"><code>#7c4dff</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#946dff;color:#000000"><code>#946dff</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#2f8e94;color:#000000"><code>#2f8e94</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#39adb5;color:#000000"><code>#39adb5</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#5dbcc2;color:#000000"><code>#5dbcc2</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cb593a;color:#000000"><code>#cb593a</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f76d47;color:#000000"><code>#f76d47</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f88768;color:#000000"><code>#f88768</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#8b9da5;color:#000000"><code>#8b9da5</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#aabfc9;color:#000000"><code>#aabfc9</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#b9cbd3;color:#000000"><code>#b9cbd3</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#000000;color:#ffffff"><code>#000000</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#1c2529;color:#ffffff"><code>#1c2529</code> · <code>dark-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#384951;color:#ffffff"><code>#384951</code> · <code>dark-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#546e7a;color:#ffffff"><code>#546e7a</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#69818c;color:#000000"><code>#69818c</code> · <code>dark-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#7f949e;color:#000000"><code>#7f949e</code> · <code>dark-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#94a7b0;color:#000000"><code>#94a7b0</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#ffffff;color:#000000"><code>#ffffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#fafafa;color:#000000"><code>#fafafa</code> · <code>light-1</code></td><td class="deltadocs-color-cell" style="background-color:#eeeeee;color:#000000"><code>#eeeeee</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#e7e7e8;color:#000000"><code>#e7e7e8</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#d3e1e8;color:#000000"><code>#d3e1e8</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#cfd8dc;color:#000000"><code>#cfd8dc</code> · <code>light-5</code></td><td class="deltadocs-color-cell" style="background-color:#d2d4d5;color:#000000"><code>#d2d4d5</code> · <code>light-6</code></td></tr>
</tbody>
</table>

### material-ocean

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#c55d62;color:#000000"><code>#c55d62</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f07178;color:#000000"><code>#f07178</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#f38b90;color:#000000"><code>#f38b90</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#a0be74;color:#000000"><code>#a0be74</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#c3e88d;color:#000000"><code>#c3e88d</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#ceeca2;color:#000000"><code>#ceeca2</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#d1a658;color:#000000"><code>#d1a658</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffcb6b;color:#000000"><code>#ffcb6b</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ffd486;color:#000000"><code>#ffd486</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#6b8bd1;color:#000000"><code>#6b8bd1</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#82aaff;color:#000000"><code>#82aaff</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#98b9ff;color:#000000"><code>#98b9ff</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#a378c0;color:#000000"><code>#a378c0</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#c792ea;color:#000000"><code>#c792ea</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#d1a6ee;color:#000000"><code>#d1a6ee</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#70b5d1;color:#000000"><code>#70b5d1</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#89ddff;color:#000000"><code>#89ddff</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#9ee3ff;color:#000000"><code>#9ee3ff</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cb7359;color:#000000"><code>#cb7359</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#f78c6c;color:#000000"><code>#f78c6c</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#f8a186;color:#000000"><code>#f8a186</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#393e4c;color:#ffffff"><code>#393e4c</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#464b5d;color:#ffffff"><code>#464b5d</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#676b7a;color:#ffffff"><code>#676b7a</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#090b10;color:#ffffff"><code>#090b10</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#0f111a;color:#ffffff"><code>#0f111a</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#1a1c25;color:#ffffff"><code>#1a1c25</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#1f2233;color:#ffffff"><code>#1f2233</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#232637;color:#ffffff"><code>#232637</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#3b3f51;color:#ffffff"><code>#3b3f51</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#464b5d;color:#ffffff"><code>#464b5d</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#eeffff;color:#000000"><code>#eeffff</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#d6e3ee;color:#000000"><code>#d6e3ee</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#bec8de;color:#000000"><code>#bec8de</code> · <code>light-2</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#a6accd;color:#000000"><code>#a6accd</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#949cc5;color:#000000"><code>#949cc5</code> · <code>light-4</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#838cbc;color:#000000"><code>#838cbc</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#717cb4;color:#000000"><code>#717cb4</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [material source](https://raw.githubusercontent.com/marko-cerovac/material.nvim/92f7366a9315cd386bc4fa4d716fde375dda210f/lua/material/colors/init.lua); bundled license: `marko-cerovac-license.txt`.
