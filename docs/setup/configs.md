---
icon: lucide/settings-2
---

# Configs

Configure DeltaDocs in deltadocs.toml. Each table below names a section; keys
are relative to that section. Examples are independent TOML fragments, so choose
one form for each key and declare each table only once in your file.

## Defaults and overrides

Defaults below assume project.defaults is true. Nested tables merge with bundled
defaults; explicit scalars and lists replace them. Empty lists clear inherited
lists. With defaults = false, the engine supplies its own defaults and requires
an explicit project name. Paths are relative to the configuration file unless
stated otherwise. Asset paths are relative to docs_dir.

See [configuration compatibility](compatibility.md) for native Zensical names and
layouts, and [migration](migration.md) for converting a native configuration.
Plugin, extension, Mermaid option, icon-role, and extra tables have open keys:
their values depend on the selected integration or template. The open forms are
listed below alongside DeltaDocs' fixed settings.

## Project

Use [project] for site metadata, build paths, and assets.

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>defaults</td>
<td>true</td>
<td>true or false; inherit bundled settings.</td>
<td markdown="block">

```toml
defaults = false
```

</td>
</tr>
<tr>
<td>name</td>
<td>DeltaDocs</td>
<td>Site title string.</td>
<td markdown="block">

```toml
name = "Project docs"
```

</td>
</tr>
<tr>
<td>url</td>
<td>Unset</td>
<td>Absolute published URL string, or empty string. Required for enabled LLM output.</td>
<td markdown="block">

```toml
url = "https://example.com/docs/"
```

</td>
</tr>
<tr>
<td>author</td>
<td>Unset</td>
<td>Author string.</td>
<td markdown="block">

```toml
author = "Ross"
```

</td>
</tr>
<tr>
<td>description</td>
<td>Unset</td>
<td>Description string.</td>
<td markdown="block">

```toml
description = "Project guides and reference"
```

</td>
</tr>
<tr>
<td>docs_dir</td>
<td>docs</td>
<td>Nonempty relative path within the project.</td>
<td markdown="block">

```toml
docs_dir = "docs"
```

</td>
</tr>
<tr>
<td>site_dir</td>
<td>site</td>
<td>Nonempty output path within the project; cannot overlap docs_dir, except docs_dir may be the project root.</td>
<td markdown="block">

```toml
site_dir = "site"
```

</td>
</tr>
<tr>
<td>dev_addr</td>
<td>localhost:8000</td>
<td>Host and port string.</td>
<td markdown="block">

```toml
dev_addr = "127.0.0.1:8080"
```

</td>
</tr>
<tr>
<td>watch</td>
<td>Empty list</td>
<td>List of existing file or directory paths.</td>
<td markdown="block">

```toml
watch = ["src", "README.md"]
```

</td>
</tr>
<tr>
<td>strict</td>
<td>false</td>
<td>true or false; fail on warnings.</td>
<td markdown="block">

```toml
strict = true
```

</td>
</tr>
<tr>
<td>use_directory_urls</td>
<td>true</td>
<td>true or false.</td>
<td markdown="block">

```toml
use_directory_urls = false
```

</td>
</tr>
<tr>
<td>exclude_docs</td>
<td>Empty string</td>
<td>Gitignore-style pattern string; multiline strings accepted.</td>
<td markdown="block">

```toml
exclude_docs = """
/private/
*.tmp
"""
```

</td>
</tr>
<tr>
<td>draft_docs</td>
<td>/drafts/</td>
<td>Pattern string; available in preview, excluded from production.</td>
<td markdown="block">

```toml
draft_docs = "/drafts/"
```

</td>
</tr>
<tr>
<td>extra_css</td>
<td>Empty list</td>
<td>List of stylesheet path or URL strings.</td>
<td markdown="block">

```toml
extra_css = ["assets/custom.css"]
```

</td>
</tr>
<tr>
<td>extra_javascript</td>
<td>Empty list</td>
<td>List of paths/URLs or tables with path, type (string), async and defer (booleans).</td>
<td markdown="block">

```toml
extra_javascript = ["assets/custom.js", { path = "assets/module.js", type = "module", async = true, defer = true }]
```

</td>
</tr>
<tr>
<td>extra_templates</td>
<td>Empty list</td>
<td>List of template path strings.</td>
<td markdown="block">

```toml
extra_templates = ["custom.html"]
```

</td>
</tr>
<tr>
<td>hooks</td>
<td>Empty / unset</td>
<td>Legacy engine hook path list; execution depends on the pinned engine.</td>
<td markdown="block">

```toml
hooks = ["hooks.py"]
```

</td>
</tr>
<tr>
<td>google_analytics</td>
<td>Unset</td>
<td>Legacy tracking ID and domain list; execution depends on the pinned engine.</td>
<td markdown="block">

```toml
google_analytics = ["tracking-id", "auto"]
```

</td>
</tr>
</tbody>
</table>

## Repo

Use [repo] for repository links and publishing remotes.

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>name</td>
<td>Detected from host when possible</td>
<td>Label string.</td>
<td markdown="block">

```toml
name = "GitHub"
```

</td>
</tr>
<tr>
<td>url</td>
<td>Unset</td>
<td>Absolute repository URL string, or empty string.</td>
<td markdown="block">

```toml
url = "https://github.com/example/project"
```

</td>
</tr>
<tr>
<td>position</td>
<td>header</td>
<td>header or footer.</td>
<td markdown="block">

```toml
position = "footer"
```

</td>
</tr>
<tr>
<td>edit_uri</td>
<td>Host-dependent: edit/master/docs for GitHub/GitLab; src/default/docs for Bitbucket</td>
<td>Relative edit path string; empty string hides edit links. docs uses the configured docs_dir.</td>
<td markdown="block">

```toml
edit_uri = "edit/main/docs/"
```

</td>
</tr>
<tr>
<td>edit_uri_template</td>
<td>Unset</td>
<td>Edit URL template string with path placeholders; overrides edit_uri.</td>
<td markdown="block">

```toml
edit_uri_template = "edit/main/docs/{path}"
```

</td>
</tr>
<tr>
<td>remote_branch</td>
<td>gh-pages</td>
<td>Git branch string.</td>
<td markdown="block">

```toml
remote_branch = "gh-pages"
```

</td>
</tr>
<tr>
<td>remote_name</td>
<td>origin</td>
<td>Git remote string.</td>
<td markdown="block">

```toml
remote_name = "origin"
```

</td>
</tr>
</tbody>
</table>

## Nav

Use [nav]. Omit items for automatic navigation. Groups can nest recursively.

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>items</td>
<td>Automatic navigation</td>
<td>List of page strings or title-to-path/group tables; empty list accepted.</td>
<td markdown="block">

```toml
items = ["index.md", { Guide = [{ Overview = "guide/index.md" }, "guide/install.md"] }, { External = "https://example.com" }]
```

</td>
</tr>
<tr>
<td>exclude</td>
<td>Unset</td>
<td>Gitignore-style pattern string, including multiline strings.</td>
<td markdown="block">

```toml
exclude = "/internal/"
```

</td>
</tr>
<tr>
<td>features</td>
<td>tabs, instant, top, footer</td>
<td>List of feature strings; tabs, tabs.sticky, sections, expand, path, prune, indexes, instant, instant.prefetch, instant.progress, instant.preview, tracking, top, footer, toc.follow, toc.integrate. Empty list disables defaults.</td>
<td markdown="block">

```toml
features = ["tabs", "sections", "toc.follow"]
```

</td>
</tr>
</tbody>
</table>

Navigation items also accept TOML array-of-table syntax. This is equivalent to
an inline items list; choose one form in a file:

```toml
[[nav.items]]
Home = "index.md"

[[nav.items]]
Guide = [{ Overview = "guide/index.md" }, "guide/install.md"]
```

## Theme

Use [theme]. A theme name string is also accepted as project.theme; table settings allow individual overrides.

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>name</td>
<td>deltadocs</td>
<td>Installed theme name string.</td>
<td markdown="block">

```toml
name = "deltadocs"
```

</td>
</tr>
<tr>
<td>variant</td>
<td>modern</td>
<td>Renderer layout variant string; modern or classic.</td>
<td markdown="block">

```toml
variant = "classic"
```

</td>
</tr>
<tr>
<td>mode</td>
<td>auto</td>
<td>auto, dark, light. Saved visitor choice wins when switching is enabled.</td>
<td markdown="block">

```toml
mode = "dark"
```

</td>
</tr>
<tr>
<td>switchable</td>
<td>true</td>
<td>true or false; false hides the toggle and ignores saved choices.</td>
<td markdown="block">

```toml
switchable = false
```

</td>
</tr>
<tr>
<td>surface_mode</td>
<td>translucent</td>
<td>translucent or opaque.</td>
<td markdown="block">

```toml
surface_mode = "opaque"
```

</td>
</tr>
<tr>
<td>icon_set</td>
<td>lucide</td>
<td>lucide, material, fontawesome, octicons, tabler, hugeicons, phosphor, remix.</td>
<td markdown="block">

```toml
icon_set = "material"
```

</td>
</tr>
<tr>
<td>language</td>
<td>en</td>
<td>Supported translation language code string.</td>
<td markdown="block">

```toml
language = "de"
```

</td>
</tr>
<tr>
<td>direction</td>
<td>ltr</td>
<td>ltr or rtl.</td>
<td markdown="block">

```toml
direction = "rtl"
```

</td>
</tr>
<tr>
<td>logo</td>
<td>assets/images/favicon.svg</td>
<td>Asset path string.</td>
<td markdown="block">

```toml
logo = "assets/logo.svg"
```

</td>
</tr>
<tr>
<td>favicon</td>
<td>assets/images/favicon.png</td>
<td>Asset path string.</td>
<td markdown="block">

```toml
favicon = "assets/favicon.png"
```

</td>
</tr>
<tr>
<td>custom_dir</td>
<td>Unset</td>
<td>Template override directory path.</td>
<td markdown="block">

```toml
custom_dir = "docs/overrides"
```

</td>
</tr>
<tr>
<td>static_templates</td>
<td>Theme templates</td>
<td>List of additional template names.</td>
<td markdown="block">

```toml
static_templates = ["custom.html"]
```

</td>
</tr>
<tr>
<td>features</td>
<td>content.action.copy, content.code.copy, search.highlight</td>
<td>List of engine feature strings, including content.action.edit, content.action.view, content.code.annotate, content.tabs.link, content.tooltips, search.suggest, search.share, header.autohide; empty list clears defaults.</td>
<td markdown="block">

```toml
features = ["content.code.copy", "search.highlight"]
```

</td>
</tr>
<tr>
<td>font</td>
<td>Table below</td>
<td>false disables font loading; table supplies text, code, diagram.</td>
<td markdown="block">

```toml
font = false
```

</td>
</tr>
</tbody>
</table>

The theme name string form replaces the inherited theme table:

```toml
[project]
theme = "deltadocs"
```

## Theme font

Use [theme.font], or an inline font table under theme. See [fonts](../themes/fonts.md).

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>text</td>
<td>JetBrains Mono</td>
<td>Font-family string.</td>
<td markdown="block">

```toml
text = "Roboto Mono"
```

</td>
</tr>
<tr>
<td>text_accent</td>
<td>Scheme neutral shade: light-4 in dark mode, dark-4 in light mode</td>
<td>Shared dimmed/secondary text color across the site. Named palette color or hex, shared or a complete dark/light table. Independent of foreground tint.</td>
<td markdown="block">

```toml
text_accent = { dark = "light-4", light = "dark-4" }
# Shared color:
# text_accent = "#888888"
```

</td>
</tr>
<tr>
<td>code</td>
<td>JetBrains Mono</td>
<td>Font-family string.</td>
<td markdown="block">

```toml
code = "Roboto Mono"
```

</td>
</tr>
<tr>
<td>diagram</td>
<td>JetBrains Mono</td>
<td>Font-family string.</td>
<td markdown="block">

```toml
diagram = "Roboto Mono"
```

</td>
</tr>
</tbody>
</table>

## Theme icon

Use [theme.icon]. Explicit icon paths override icon_set. Nested roles use nested tables or dotted keys. See [icons](../authoring/components/icons-and-emojis.md).

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>Role name</td>
<td>Selected icon set mapping</td>
<td>Icon path string. Roles include logo, edit, view, repo, menu, search, close, top, previous, next, alternate, share, copy, annotation, sun, moon, chevron_right, chevron_left, return, select, check, square, checked, pin, sort, sort_up, sort_down.</td>
<td markdown="block">

```toml
logo = "lucide/book-open"
```

</td>
</tr>
<tr>
<td>tag, source, blog, admonition</td>
<td>Selected icon set mapping</td>
<td>Nested role-to-icon tables. tag accepts default or tag names; source accepts updated, created, author, authors, github, gitlab, forks, stars, version; blog accepts back, date, date_updated, categories, readtime; admonition accepts type names.</td>
<td markdown="block">

```toml
tag = { default = "lucide/tag" }
admonition = { note = "lucide/info" }
```

</td>
</tr>
</tbody>
</table>

## Theme palette

Use [theme.palette] for one palette, or repeated [[theme.palette]] entries. Each entry accepts every key below. Mode tables require both dark and light. See [all scheme names and colors](../themes/index.md) and [color behavior](../themes/colors.md).

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>scheme</td>
<td>gruvbox</td>
<td>Bundled scheme name string or dark/light table of scheme names.</td>
<td markdown="block">

```toml
scheme = "gruvbox"
# Alternative:
# scheme = { dark = "catppuccin-mocha", light = "catppuccin-latte" }
```

</td>
</tr>
<tr>
<td>primary</td>
<td>Scheme primary (dark-green for gruvbox)</td>
<td>Palette color or hex string, shared or a complete dark/light table.</td>
<td markdown="block">

```toml
primary = "dark-blue"
# Alternative:
# primary = { dark = "light-blue", light = "dark-blue" }
```

</td>
</tr>
<tr>
<td>accent</td>
<td>Scheme accent (dark-green for gruvbox)</td>
<td>Palette color or hex string, shared or a complete dark/light table.</td>
<td markdown="block">

```toml
accent = "dark-green"
# Alternative:
# accent = { dark = "light-blue", light = "dark-blue" }
```

</td>
</tr>
<tr>
<td>background</td>
<td>Scheme background</td>
<td>Palette color or hex string, shared or a complete dark/light table.</td>
<td markdown="block">

```toml
background = { dark = "dark-0", light = "light-0" }
# Alternative:
# background = { dark = "light-blue", light = "dark-blue" }
```

</td>
</tr>
<tr>
<td>text</td>
<td>Scheme text</td>
<td>Palette color or hex string, shared or a complete dark/light table.</td>
<td markdown="block">

```toml
text = { dark = "light-1", light = "dark-1" }
# Alternative:
# text = { dark = "light-blue", light = "dark-blue" }
```

</td>
</tr>
<tr>
<td>code</td>
<td>inherit</td>
<td>inherit or bundled scheme name, shared string or complete dark/light table. Explicit schemes bypass tints.</td>
<td markdown="block">

```toml
code = "inherit"
# Alternative:
# code = { dark = "catppuccin-mocha", light = "catppuccin-latte" }
```

</td>
</tr>
<tr>
<td>diagram</td>
<td>inherit</td>
<td>inherit or nonempty color list; either shared or complete dark/light table. Lists accept palette colors and #RGB or #RRGGBB.</td>
<td markdown="block">

```toml
diagram = "inherit"
# Alternatives:
# diagram = ["blue", "#79740e"]
# diagram = { dark = ["light-blue"], light = ["dark-blue"] }
```

</td>
</tr>
<tr>
<td>diagram_mode</td>
<td>palette</td>
<td>palette (add remaining colors), strict (cycle configured colors), shades (include lighter/darker variants).</td>
<td markdown="block">

```toml
diagram_mode = "strict"
```

</td>
</tr>
<tr>
<td>colored_bg_tint</td>
<td>Component defaults (usually 10%; diagrams usually 15%)</td>
<td>Finite number from 0 to 100, including decimals, or complete dark/light table of numbers. Zero is an explicit override.</td>
<td markdown="block">

```toml
colored_bg_tint = 25
# Alternative:
# colored_bg_tint = { dark = 20, light = 10.5 }
```

</td>
</tr>
<tr>
<td>colored_fg_tint</td>
<td>100</td>
<td>Finite number from 0 to 100, including decimals, or complete dark/light table of numbers. Zero is an explicit override.</td>
<td markdown="block">

```toml
colored_fg_tint = 25
# Alternative:
# colored_fg_tint = { dark = 20, light = 10.5 }
```

</td>
</tr>
<tr>
<td>diagram_colored_bg_tint</td>
<td>Inherits colored_bg_tint</td>
<td>Finite number from 0 to 100, including decimals, or complete dark/light table of numbers. Zero is an explicit override.</td>
<td markdown="block">

```toml
diagram_colored_bg_tint = 25
# Alternative:
# diagram_colored_bg_tint = { dark = 20, light = 10.5 }
```

</td>
</tr>
<tr>
<td>diagram_colored_fg_tint</td>
<td>Inherits colored_fg_tint</td>
<td>Finite number from 0 to 100, including decimals, or complete dark/light table of numbers. Zero is an explicit override.</td>
<td markdown="block">

```toml
diagram_colored_fg_tint = 25
# Alternative:
# diagram_colored_fg_tint = { dark = 20, light = 10.5 }
```

</td>
</tr>
<tr>
<td>media</td>
<td>Unset</td>
<td>CSS media query string for palette entry.</td>
<td markdown="block">

```toml
media = "(prefers-color-scheme: dark)"
```

</td>
</tr>
<tr>
<td>toggle</td>
<td>Unset</td>
<td>Table with icon path and accessible name strings.</td>
<td markdown="block">

```toml
toggle = { icon = "lucide/sun", name = "Switch to light mode" }
```

</td>
</tr>
</tbody>
</table>

Palette color names are red, green, yellow, blue, purple, aqua, orange, and gray,
with optional dark- or light- prefixes; dark-0 through dark-6; light-0 through
light-6; black and white. General palette colors
also accept #RGB, #RGBA, #RRGGBB, and #RRGGBBAA. Relative bg/fg names follow the
active mode. There is no palette variant key.

Multiple palettes use this alternative form:

```toml
[[theme.palette]]
media = "(prefers-color-scheme: light)"
scheme = "catppuccin-latte"
toggle = { icon = "lucide/moon", name = "Switch to dark mode" }

[[theme.palette]]
media = "(prefers-color-scheme: dark)"
scheme = "catppuccin-mocha"
toggle = { icon = "lucide/sun", name = "Switch to light mode" }
```

## Theme style

Use [theme.style]. Both tables accept the border fields below, inline or as nested tables. Diagram overrides inherit each omitted field from the site border.

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>border</td>
<td>size 0; active text color; radius 0.2rem</td>
<td>Table of size, color, radius.</td>
<td markdown="block">

```toml
border = { size = "1px", color = "primary", radius = "0.4rem" }
```

</td>
</tr>
<tr>
<td>diagram_border</td>
<td>Inherits border</td>
<td>Table of size, color, radius.</td>
<td markdown="block">

```toml
diagram_border = { size = "0.5px" }
```

</td>
</tr>
<tr>
<td>border.size, diagram_border.size</td>
<td>0 or inherited</td>
<td>Non-negative CSS length string with unit, or string 0.</td>
<td markdown="block">

```toml
border.size = "1px"
```

</td>
</tr>
<tr>
<td>border.color, diagram_border.color</td>
<td>Active text or inherited</td>
<td>Palette color, background, primary, accent, or hex color; omit to follow text. The literal foreground is invalid.</td>
<td markdown="block">

```toml
border.color = "#458588"
```

</td>
</tr>
<tr>
<td>border.radius, diagram_border.radius</td>
<td>0.2rem or inherited</td>
<td>Non-negative CSS length or percentage string, or string 0.</td>
<td markdown="block">

```toml
border.radius = "5%"
```

</td>
</tr>
</tbody>
</table>

## Theme admonitions

Use [theme.admonitions]. Type names are open, including custom admonitions. See [admonitions](../authoring/components/admonitions.md).

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>color</td>
<td>dark-green</td>
<td>Shared palette color, primary, accent, or CSS color string.</td>
<td markdown="block">

```toml
color = "dark-green"
```

</td>
</tr>
<tr>
<td>Type name</td>
<td>note color dark-blue; idea color light-purple; others inherit shared color</td>
<td>Table containing color and/or icon strings. Icons inherit title text color.</td>
<td markdown="block">

```toml
note = { color = "dark-blue", icon = "lucide/info" }
custom = { color = "#458588", icon = "lucide/star" }
```

</td>
</tr>
</tbody>
</table>

## Theme diagrams

Use [theme.diagrams]. Shared palette is generated from theme.palette.diagram and diagram_mode, which take precedence over a direct shared palette. See [diagrams](../authoring/components/diagrams.md#diagram-settings).

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>font</td>
<td>Inherits theme.font.diagram and body size</td>
<td>Table with family (CSS font-family string) and size (positive number in pixels).</td>
<td markdown="block">

```toml
font = { family = "JetBrains Mono, monospace", size = 16 }
```

</td>
</tr>
<tr>
<td>themeVariables</td>
<td>Generated theme values</td>
<td>Open table of Mermaid theme variables; explicit values override generated colors.</td>
<td markdown="block">

```toml
themeVariables = { actorBkg = "#282828", lineColor = "#a89984" }
```

</td>
</tr>
<tr>
<td>options</td>
<td>Generated Mermaid initialization settings</td>
<td>Open table of Mermaid options; options.themeVariables wins over themeVariables.</td>
<td markdown="block">

```toml
options = { sequence = { actorMargin = 60 } }
```

</td>
</tr>
<tr>
<td>Mermaid keyword</td>
<td>Shared settings</td>
<td>Per-type table with palette, palette_mode, font, border, themeVariables, options. Keywords match source exactly; graph and flowchart are separate.</td>
<td markdown="block">

```toml
flowchart = { palette = ["blue"], palette_mode = "strict", font = "Roboto Mono", border = { size = "1px" }, options = { flowchart = { curve = "linear" } } }
```

</td>
</tr>
</tbody>
</table>

## Theme diagrams by type

Use [theme.diagrams.flowchart] or another exact Mermaid keyword. All Mermaid keywords can have overrides, including sequenceDiagram, stateDiagram-v2, swimlane-beta, and architecture-beta.

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>palette</td>
<td>Shared palette</td>
<td>inherit, nonempty color list, or complete dark/light table of either form.</td>
<td markdown="block">

```toml
palette = { dark = ["light-blue"], light = ["dark-blue"] }
```

</td>
</tr>
<tr>
<td>palette_mode</td>
<td>Shared diagram_mode</td>
<td>palette, strict, shades.</td>
<td markdown="block">

```toml
palette_mode = "shades"
```

</td>
</tr>
<tr>
<td>font</td>
<td>Shared font</td>
<td>Nonempty font-family name string.</td>
<td markdown="block">

```toml
font = "Roboto Mono"
```

</td>
</tr>
<tr>
<td>border</td>
<td>Shared diagram border</td>
<td>Table of size, color, radius with the same accepted fields as theme.style.border.</td>
<td markdown="block">

```toml
border = { size = "1px", radius = "4px" }
```

</td>
</tr>
<tr>
<td>themeVariables</td>
<td>Shared variables</td>
<td>Open Mermaid variable table, merged over shared variables.</td>
<td markdown="block">

```toml
themeVariables = { actorBkg = "#333333" }
```

</td>
</tr>
<tr>
<td>options</td>
<td>Shared options</td>
<td>Open Mermaid initialization table, merged over shared options.</td>
<td markdown="block">

```toml
options = { sequence = { actorMargin = 60 } }
```

</td>
</tr>
</tbody>
</table>

## Footer

Use [footer]. Lists can also use repeated [[footer.note]] or [[footer.social]] tables. See [footer](../authoring/components/footer.md).

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>note</td>
<td>Made with DeltaDocs, linked to the DeltaDocs repository</td>
<td>List of tables requiring text string and optionally icon and url strings. Empty list hides notes. Text is escaped; blank text is skipped.</td>
<td markdown="block">

```toml
note = [{ text = "MIT", icon = "lucide/scale", url = "https://example.com/license" }]
```

</td>
</tr>
<tr>
<td>social</td>
<td>Empty list</td>
<td>List of icon/url tables; optional name string labels the link. Empty list hides links.</td>
<td markdown="block">

```toml
social = [{ icon = "fontawesome/brands/github", url = "https://github.com/example", name = "GitHub" }]
```

</td>
</tr>
<tr>
<td>copyright</td>
<td>Unset</td>
<td>HTML string.</td>
<td markdown="block">

```toml
copyright = "&copy; 2026 Author"
```

</td>
</tr>
<tr>
<td>generator</td>
<td>Engine/theme default</td>
<td>true or false.</td>
<td markdown="block">

```toml
generator = false
```

</td>
</tr>
</tbody>
</table>

## Validation

Use [validation]. Each key accepts true or false. See [validation](../usage/validation.md).

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>invalid_links</td>
<td>true</td>
<td>true or false.</td>
<td markdown="block">

```toml
invalid_links = true
```

</td>
</tr>
<tr>
<td>invalid_link_anchors</td>
<td>true</td>
<td>true or false.</td>
<td markdown="block">

```toml
invalid_link_anchors = true
```

</td>
</tr>
<tr>
<td>unresolved_references</td>
<td>false</td>
<td>true or false.</td>
<td markdown="block">

```toml
unresolved_references = true
```

</td>
</tr>
<tr>
<td>unresolved_footnotes</td>
<td>false</td>
<td>true or false.</td>
<td markdown="block">

```toml
unresolved_footnotes = true
```

</td>
</tr>
<tr>
<td>unused_definitions</td>
<td>false</td>
<td>true or false.</td>
<td markdown="block">

```toml
unused_definitions = true
```

</td>
</tr>
<tr>
<td>unused_footnotes</td>
<td>false</td>
<td>true or false.</td>
<td markdown="block">

```toml
unused_footnotes = true
```

</td>
</tr>
<tr>
<td>shadowed_definitions</td>
<td>false</td>
<td>true or false.</td>
<td markdown="block">

```toml
shadowed_definitions = true
```

</td>
</tr>
<tr>
<td>shadowed_footnotes</td>
<td>false</td>
<td>true or false.</td>
<td markdown="block">

```toml
shadowed_footnotes = true
```

</td>
</tr>
<tr>
<td>absolute_links_relative_to_docs</td>
<td>false</td>
<td>true or false.</td>
<td markdown="block">

```toml
absolute_links_relative_to_docs = true
```

</td>
</tr>
</tbody>
</table>

## Markdown extensions

Use [markdown_extensions] with quoted dotted names. Each extension accepts an options table; values follow the extension schema. Nested tables and inline tables are equivalent.

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>abbr</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"abbr" = {}
```

</td>
</tr>
<tr>
<td>admonition</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"admonition" = {}
```

</td>
</tr>
<tr>
<td>attr_list</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"attr_list" = {}
```

</td>
</tr>
<tr>
<td>def_list</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"def_list" = {}
```

</td>
</tr>
<tr>
<td>footnotes</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"footnotes" = {}
```

</td>
</tr>
<tr>
<td>md_in_html</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"md_in_html" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.critic</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.critic" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.details</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.details" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.emoji</td>
<td>Enabled; {&#x27;emoji_index&#x27;: &#x27;deltadocs.icons.twemoji&#x27;, &#x27;emoji_generator&#x27;: &#x27;zensical.extensions.emoji.to_svg&#x27;}</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.emoji" = { emoji_index = "deltadocs.icons.twemoji", emoji_generator = "zensical.extensions.emoji.to_svg" }
```

</td>
</tr>
<tr>
<td>pymdownx.highlight</td>
<td>Enabled; {&#x27;anchor_linenums&#x27;: True, &#x27;line_spans&#x27;: &#x27;__span&#x27;}</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.highlight" = { anchor_linenums = true, line_spans = "__span" }
```

</td>
</tr>
<tr>
<td>pymdownx.inlinehilite</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.inlinehilite" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.keys</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.keys" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.mark</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.mark" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.caret</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.caret" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.smartsymbols</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.smartsymbols" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.superfences</td>
<td>Enabled; {&#x27;custom_fences&#x27;: [{&#x27;name&#x27;: &#x27;mermaid&#x27;, &#x27;class&#x27;: &#x27;mermaid&#x27;, &#x27;format&#x27;: &#x27;pymdownx.superfences.fence_code_format&#x27;}]}</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.superfences" = { custom_fences = [{ name = "mermaid", class = "mermaid", format = "pymdownx.superfences.fence_code_format" }] }
```

</td>
</tr>
<tr>
<td>pymdownx.snippets</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.snippets" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.tabbed</td>
<td>Enabled; {&#x27;alternate_style&#x27;: True}</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.tabbed" = { alternate_style = true }
```

</td>
</tr>
<tr>
<td>pymdownx.tilde</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.tilde" = {}
```

</td>
</tr>
<tr>
<td>pymdownx.betterem</td>
<td>Enabled; {&#x27;smart_enable&#x27;: &#x27;all&#x27;}</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.betterem" = { smart_enable = "all" }
```

</td>
</tr>
<tr>
<td>pymdownx.tasklist</td>
<td>Enabled; {&#x27;custom_checkbox&#x27;: True}</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.tasklist" = { custom_checkbox = true }
```

</td>
</tr>
<tr>
<td>meta</td>
<td>Enabled; empty options</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"meta" = {}
```

</td>
</tr>
<tr>
<td>toc</td>
<td>Enabled; {&#x27;permalink&#x27;: &#x27;#&#x27;}</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"toc" = { permalink = "#" }
```

</td>
</tr>
<tr>
<td>pymdownx.striphtml</td>
<td>Enabled; {&#x27;strip_comments&#x27;: True, &#x27;strip_js_on_attributes&#x27;: False}</td>
<td>Extension options table.</td>
<td markdown="block">

```toml
"pymdownx.striphtml" = { strip_comments = true, strip_js_on_attributes = false }
```

</td>
</tr>
<tr>
<td>Additional extension name</td>
<td>Disabled</td>
<td>Installed Python Markdown extension name mapped to its options table.</td>
<td markdown="block">

```toml
"pymdownx.arithmatex" = { generic = true }
```

</td>
</tr>
</tbody>
</table>

The native list form goes under project and replaces the bundled extension table.
List entries can be names or single-name option tables. An empty list clears the
DeltaDocs list; the engine can still add its required Markdown extensions.

```toml
[project]
markdown_extensions = ["admonition", { toc = { permalink = "#" } }]
```

## Plugins

Use [plugins], [plugins.name], inline tables, or the native list form below. Options are open and integration-specific; forwarding is subject to [engine compatibility](../usage/compatibility.md).

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>llmstxt</td>
<td>Enabled; {&#x27;full_output&#x27;: &#x27;llms-full.txt&#x27;, &#x27;sections&#x27;: {&#x27;Pages&#x27;: [&#x27;*.md&#x27;, &#x27;**/*.md&#x27;]}}</td>
<td>Plugin options table.</td>
<td markdown="block">

```toml
llmstxt = { full_output = "llms-full.txt", sections = { Pages = ["*.md", "**/*.md"] } }
```

</td>
</tr>
<tr>
<td>privacy</td>
<td>Enabled; {&#x27;assets_include&#x27;: [&#x27;fonts.googleapis.com/*&#x27;, &#x27;fonts.gstatic.com/*&#x27;], &#x27;links&#x27;: False}</td>
<td>Plugin options table.</td>
<td markdown="block">

```toml
privacy = { assets_include = ["fonts.googleapis.com/*", "fonts.gstatic.com/*"], links = false }
```

</td>
</tr>
<tr>
<td>search</td>
<td>Enabled; empty options</td>
<td>Plugin options table.</td>
<td markdown="block">

```toml
search = {}
```

</td>
</tr>
<tr>
<td>macros</td>
<td>Enabled; empty options</td>
<td>Plugin options table.</td>
<td markdown="block">

```toml
macros = {}
```

</td>
</tr>
<tr>
<td>minify</td>
<td>Enabled; {&#x27;minify_html&#x27;: True, &#x27;minify_js&#x27;: True}</td>
<td>Plugin options table.</td>
<td markdown="block">

```toml
minify = { minify_html = true, minify_js = true }
```

</td>
</tr>
<tr>
<td>Additional plugin name</td>
<td>Disabled</td>
<td>Plugin options table. Repeated instances require the list form.</td>
<td markdown="block">

```toml
redirects = { redirect_maps = { "old.md" = "new.md" } }
```

</td>
</tr>
</tbody>
</table>

The native list form replaces the bundled plugin table. It accepts names and
single-name option tables, preserves repeated instances, and accepts an empty list.
Supply it under project instead of declaring the plugins table:

```toml
[project]
plugins = ["search", { redirects = { redirect_maps = { "old.md" = "new.md" } } }]
```

Inherited llmstxt output is disabled without a site URL unless enabled is
explicitly configured. Its defaults produce llms.txt and llms-full.txt.
Optional integration names include tags, blog, rss, offline, optimize, social,
mkdocstrings, autorefs, git-authors, git-revision-date-localized, awesome-nav,
literate-nav, mkdocs-nav-weight, api-autonav, mkdocs-autoapi, include-markdown,
table-reader, markdown-exec, markdownextradata, meta-descriptions, glightbox,
callouts, gh-admonitions, mkdocs-audio, mkdocs-video, meta, mike, and exclude.
Supported options and execution depend on the pinned engine's integration.

## Extra

Use [extra] for arbitrary template and integration data. Values may be strings, numbers, booleans, dates/times, lists, or nested tables as supported by TOML and the consuming integration.

<table markdown="1">
<thead><tr><th>key</th><th>default</th><th>accepts</th><th>example</th></tr></thead>
<tbody>
<tr>
<td>Custom key</td>
<td>Unset</td>
<td>Any TOML value consumed by your templates or integration.</td>
<td markdown="block">

```toml
support_email = "docs@example.com"
```

</td>
</tr>
<tr>
<td>homepage</td>
<td>Unset</td>
<td>URL string.</td>
<td markdown="block">

```toml
homepage = "https://example.com"
```

</td>
</tr>
<tr>
<td>alternate</td>
<td>Unset</td>
<td>List of name, link, lang string tables.</td>
<td markdown="block">

```toml
alternate = [{ name = "English", link = "/en/", lang = "en" }]
```

</td>
</tr>
<tr>
<td>analytics, consent, version</td>
<td>Unset</td>
<td>Integration option tables; engine support varies.</td>
<td markdown="block">

```toml
analytics = { provider = "google", property = "G-XXXXXXXXXX" }
consent = { title = "Cookie consent", description = "Choose your settings" }
version = { provider = "mike" }
```

</td>
</tr>
<tr>
<td>polyfills</td>
<td>Empty list</td>
<td>List of script strings.</td>
<td markdown="block">

```toml
polyfills = ["https://example.com/polyfill.js"]
```

</td>
</tr>
</tbody>
</table>

## Basic and full exports

Export basic settings or a full file with commented optional examples. Exports
write deltadocs.toml and ask before replacing an existing file.

```sh
uv run deltadocs export config basic
uv run deltadocs export config full
```

Use DeltaDocs commands to load the sections and defaults:

```sh
uv run deltadocs serve
uv run deltadocs build --strict
uv run deltadocs build --config-file other.toml --strict
```

See the [setup wizard](setup-wizard.md) for discovery and editing behavior.
Publishing uses the workflow described in [publishing](../usage/publishing.md).
Agent skill settings are CLI installation choices; see [agent skills](../usage/agent-skill/index.md).
