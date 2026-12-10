---
icon: lucide/sparkles
---

# Features

DeltaDocs generates documentation sites with configurable themes and publishing workflows. It includes 55 bundled color schemes across 21 families; see [themes](../themes/index.md) for the available palettes.

## Theme and fonts

Select a named palette with `theme.palette.scheme`, such as `gruvbox`,
`catppuccin-mocha`, or `tokyo-night-storm`. There is no separate palette
`variant` field. The selected scheme supplies page, syntax, admonition, and
diagram colors in both display modes. Native neutral anchors stay exact in both display modes; only missing levels
are generated. See the [palette source audit](../contributing/palette-sources.md).

Hue colors use `dark-red`, `red`, and `light-red`, with the same pattern for the
other hues and gray. Neutral scales are numbered from `0` through `6`;
`bg*` and `fg*` colors follow the display mode. Black and white are global.
CSS variables expose the resolved colors, and `color-*` / `bg-color-*` classes
apply them in content. Each scheme's native colors appear once in its family
guide. See [colors](../themes/colors.md) and [using colors in content](../themes/colors.md#using-colors-in-content).

DeltaDocs serves JetBrains Mono locally for text and code, with Google Fonts requests disabled. See [fonts](../themes/fonts.md) for available weights and configuration.

DeltaDocs gives admonitions and collapsible blocks palette-based backgrounds and configurable icon shapes. Icons and collapse arrows follow title text; `theme.style.border` controls borders. Configure shared or per-type background colors and custom icons under `[theme.admonitions]`. See [admonition configuration](../authoring/components/admonitions.md#configuration) and the [admonition examples](../authoring/components/admonitions.md).

## Navigation and search

The configuration enables instant navigation, navigation tabs that hide on scroll, a table of contents in the right sidebar, a back-to-top button, and previous/next page links in the footer. DeltaDocs provides search and highlighting. Headings have `#` permalinks for sharing sections.

Navigation settings live under `[nav]` in `deltadocs.toml`:

```toml
[nav]
features = ["tabs", "instant", "top", "footer"]
# exclude = "/drafts/"
# items = [{ Home = "index.md" }, { Guide = "guide.md" }]
```

`features` contains navigation feature names without the `navigation.` prefix.
Use an empty list to disable the default navigation features. `items` optionally
sets the page order; omit it for automatic navigation. `exclude` hides matching
pages from navigation. Content/search features remain under `[theme]`, with
Markdown extensions and plugins in their own sections.

## Code blocks

The configured highlighting extensions support language-aware syntax highlighting, line numbers, highlighted lines, and inline code highlighting. DeltaDocs adds copy buttons.

You can enable annotations and shareable line selections on individual blocks with the `.annotate` and `.select` classes. Give a selectable block its own ID so its line links survive changes to the order of blocks on the page. The [code examples](../authoring/components/code-blocks.md) show the markup, including keyboard key notation.

## Content and Markdown

The enabled Markdown extensions and the core engine styles support the following content. The demos pair rendered examples with their source.

| Content | What you can use |
| --- | --- |
| [Admonitions](../authoring/components/admonitions.md) | Callouts, custom titles, and collapsible blocks. |
| [Content tabs](../authoring/components/content-tabs.md) | Tabbed code examples or other content. |
| [Grids and cards](../authoring/components/grids.md) | Linked cards that stack on narrow screens. |
| [Buttons](../authoring/components/buttons.md) | Links styled as default or accent buttons, with optional solid fills and icons. |
| [Icons and emoji](../authoring/components/icons-and-emojis.md) | SVG icons and emoji, with optional color classes. |
| [Images](../authoring/components/images.md) | Captions and lazy loading when you add the corresponding markup. |
| [Abbreviations](../authoring/components/abbreviations.md) | Definitions shown when readers hover over an abbreviation. |
| [Footnotes](../authoring/components/footnotes.md) | References with single-line or multiline notes. |
| [Lists](../authoring/components/lists.md) | Ordered, unordered, definition, and task lists. |
| [Formatting](../authoring/components/formatting.md) | Change markup, highlighted text, subscript, and superscript. |

The configuration also enables smart symbols, emphasis handling, attributes on Markdown elements, Markdown inside HTML, file snippets, and page metadata. The macros plugin is enabled for using variables and macros in page content. Check `markdown_extensions` and `plugins` in `deltadocs.toml` for the configured extensions.

## Sortable tables

DeltaDocs adds sortable columns to article tables with headers, excluding code-highlighting tables. Sorting works with a mouse or keyboard, with visible focus on the sort buttons. Tables are initialized on first load and after instant navigation. See the [table examples](../authoring/components/data-tables.md) for controls and markup.

## Diagrams

Mermaid support is configured through SuperFences and the core engine. DeltaDocs adds fonts and theme colors for labels, nodes, notes, and arrows. The theme uses shared diagram styles for contrast and typography.

Diagrams are centered when they fit and scroll horizontally when they are wider than the page. Diagrams have a transparent background. The optional `.deltadocs-diagram-scroll` wrapper adds padding. Add `tabindex="0"` to make the wrapper keyboard-scrollable with a visible focus outline. See the [diagram examples](../authoring/components/diagrams.md) for the wrapper markup and supported diagram examples.

## Footer

DeltaDocs renders a configurable list of footer text items with optional icons and links, automatic dividers, and a custom layout for social links. See [footer customization](../authoring/components/footer.md) for settings and examples.

## Authoring and publishing

The authoring setup includes local draft previews, production draft exclusion, and strict link checks. See [authoring and preview](../authoring/index.md) for commands and configuration. DeltaDocs minifies HTML and the table-sorting script. PyMdown removes ordinary Markdown comments.

The included GitHub workflow runs strict builds for pull requests and publishes the default branch to GitHub Pages. See the [setup instructions](../index.md) for installation and deployment details.

Math rendering and a tags index require additional configuration. The [optional features guide](../authoring/index.md#optional-features) explains how to add them.
