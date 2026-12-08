# Monokai

Select a palette directly with `theme.palette.scheme`.

## Configuration

```toml
[theme]
name = "deltadocs"

[theme.palette]
scheme = "monokai"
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
| `monokai` | dark |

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

### monokai

Display mode: **dark**.

<table>
<thead><tr><th>Color</th><th>Dark</th><th>Base</th><th>Light</th></tr></thead>
<tbody>
<tr><th scope="row">Red</th><td class="deltadocs-color-cell" style="background-color:#cc1f5d;color:#ffffff"><code>#cc1f5d</code> · <code>dark-red</code></td><td class="deltadocs-color-cell" style="background-color:#f92672;color:#000000"><code>#f92672</code> · <code>red</code></td><td class="deltadocs-color-cell" style="background-color:#fa4d8b;color:#000000"><code>#fa4d8b</code> · <code>light-red</code></td></tr>
<tr><th scope="row">Green</th><td class="deltadocs-color-cell" style="background-color:#88b926;color:#000000"><code>#88b926</code> · <code>dark-green</code></td><td class="deltadocs-color-cell" style="background-color:#a6e22e;color:#000000"><code>#a6e22e</code> · <code>green</code></td><td class="deltadocs-color-cell" style="background-color:#b6e754;color:#000000"><code>#b6e754</code> · <code>light-green</code></td></tr>
<tr><th scope="row">Yellow</th><td class="deltadocs-color-cell" style="background-color:#bdb45f;color:#000000"><code>#bdb45f</code> · <code>dark-yellow</code></td><td class="deltadocs-color-cell" style="background-color:#e6db74;color:#000000"><code>#e6db74</code> · <code>yellow</code></td><td class="deltadocs-color-cell" style="background-color:#ebe18d;color:#000000"><code>#ebe18d</code> · <code>light-yellow</code></td></tr>
<tr><th scope="row">Blue</th><td class="deltadocs-color-cell" style="background-color:#54b2c4;color:#000000"><code>#54b2c4</code> · <code>dark-blue</code></td><td class="deltadocs-color-cell" style="background-color:#66d9ef;color:#000000"><code>#66d9ef</code> · <code>blue</code></td><td class="deltadocs-color-cell" style="background-color:#82e0f2;color:#000000"><code>#82e0f2</code> · <code>light-blue</code></td></tr>
<tr><th scope="row">Purple</th><td class="deltadocs-color-cell" style="background-color:#8f6ad1;color:#000000"><code>#8f6ad1</code> · <code>dark-purple</code></td><td class="deltadocs-color-cell" style="background-color:#ae81ff;color:#000000"><code>#ae81ff</code> · <code>purple</code></td><td class="deltadocs-color-cell" style="background-color:#bd98ff;color:#000000"><code>#bd98ff</code> · <code>light-purple</code></td></tr>
<tr><th scope="row">Aqua</th><td class="deltadocs-color-cell" style="background-color:#54b2c4;color:#000000"><code>#54b2c4</code> · <code>dark-aqua</code></td><td class="deltadocs-color-cell" style="background-color:#66d9ef;color:#000000"><code>#66d9ef</code> · <code>aqua</code></td><td class="deltadocs-color-cell" style="background-color:#82e0f2;color:#000000"><code>#82e0f2</code> · <code>light-aqua</code></td></tr>
<tr><th scope="row">Orange</th><td class="deltadocs-color-cell" style="background-color:#cf7c19;color:#000000"><code>#cf7c19</code> · <code>dark-orange</code></td><td class="deltadocs-color-cell" style="background-color:#fd971f;color:#000000"><code>#fd971f</code> · <code>orange</code></td><td class="deltadocs-color-cell" style="background-color:#fdaa47;color:#000000"><code>#fdaa47</code> · <code>light-orange</code></td></tr>
<tr><th scope="row">Gray</th><td class="deltadocs-color-cell" style="background-color:#767671;color:#000000"><code>#767671</code> · <code>dark-gray</code></td><td class="deltadocs-color-cell" style="background-color:#90908a;color:#000000"><code>#90908a</code> · <code>gray</code></td><td class="deltadocs-color-cell" style="background-color:#a4a49f;color:#000000"><code>#a4a49f</code> · <code>light-gray</code></td></tr>
</tbody>
</table>

Neutral scales:

<table>
<thead><tr><th>Scale</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><th scope="row">Dark</th><td class="deltadocs-color-cell" style="background-color:#1e1f1c;color:#ffffff"><code>#1e1f1c</code> · <code>dark-0</code></td><td class="deltadocs-color-cell" style="background-color:#272822;color:#ffffff"><code>#272822</code> · <code>dark-1</code></td><td class="deltadocs-color-cell" style="background-color:#34352f;color:#ffffff"><code>#34352f</code> · <code>dark-2</code></td><td class="deltadocs-color-cell" style="background-color:#3e3d32;color:#ffffff"><code>#3e3d32</code> · <code>dark-3</code></td><td class="deltadocs-color-cell" style="background-color:#414339;color:#ffffff"><code>#414339</code> · <code>dark-4</code></td><td class="deltadocs-color-cell" style="background-color:#464741;color:#ffffff"><code>#464741</code> · <code>dark-5</code></td><td class="deltadocs-color-cell" style="background-color:#767771;color:#000000"><code>#767771</code> · <code>dark-6</code></td></tr>
<tr><th scope="row">Light</th><td class="deltadocs-color-cell" style="background-color:#f8f8f2;color:#000000"><code>#f8f8f2</code> · <code>light-0</code></td><td class="deltadocs-color-cell" style="background-color:#f8f8f1;color:#000000"><code>#f8f8f1</code> · <code>light-1</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#f8f8f0;color:#000000"><code>#f8f8f0</code> · <code>light-2</code></td><td class="deltadocs-color-cell" style="background-color:#ccccc7;color:#000000"><code>#ccccc7</code> · <code>light-3</code></td><td class="deltadocs-color-cell" style="background-color:#c2c2bf;color:#000000"><code>#c2c2bf</code> · <code>light-4</code></td><td class="deltadocs-color-cell" style="background-color:#a9a9a4;color:#000000"><code>#a9a9a4</code> · <code>light-5</code> <small>generated</small></td><td class="deltadocs-color-cell" style="background-color:#90908a;color:#000000"><code>#90908a</code> · <code>light-6</code></td></tr>
</tbody>
</table>

Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow
the active mode; see [color settings](../docs/colors.md) for usage.

<!-- generated-palette:end -->

## Sources

These mappings were checked against pinned source files. See the
[palette source audit](../reference/palette-audit.md) for all 55 checks.

- [monokai source](https://raw.githubusercontent.com/microsoft/vscode/adcc50d216ccd36156049fa025a1b4ed0b2d0bba/extensions/theme-monokai/themes/monokai-color-theme.json); bundled license: `microsoft-vscode-license.txt`.
