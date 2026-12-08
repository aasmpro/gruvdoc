# Palenight

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "palenight"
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
| `palenight` | dark |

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

### palenight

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

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [palenight source](https://raw.githubusercontent.com/marko-cerovac/material.nvim/92f7366a9315cd386bc4fa4d716fde375dda210f/lua/material/colors/init.lua); bundled license: `marko-cerovac-license.txt`.
