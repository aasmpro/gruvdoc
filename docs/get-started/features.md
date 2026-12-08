# Features

DeltaDocs generates documentation sites with configurable themes and publishing workflows. It includes 55 bundled color schemes across 21 families; see [themes](../themes/index.md) for the available palettes.

## Theme and fonts

Select a named palette with `theme.palette.scheme`, such as `gruvbox`,
`catppuccin-mocha`, or `tokyo-night-storm`. There is no separate palette
`variant` field. The selected scheme supplies page, syntax, admonition, and
diagram colors in both display modes. Native neutral anchors stay exact in both display modes; only missing levels
are generated. See the [palette source audit](../contributing/palette-audit.md).

Hue colors use `dark-red`, `red`, and `light-red`, with the same pattern for the
other hues and gray. Neutral scales are numbered from `0` through `6`;
`bg*` and `fg*` colors follow the display mode. Black and white are global.
CSS variables expose the resolved colors, and `color-*` / `bg-color-*` classes
apply them in content. Each scheme's native colors appear once in its family
guide. See [colors](../guides/customization/colors.md) and [using colors in content](../guides/customization/colors.md#using-colors-in-content).

DeltaDocs serves JetBrains Mono locally for text and code, with Google Fonts requests disabled. See [fonts](../reference/fonts.md) for available weights and configuration.

DeltaDocs also gives admonitions and collapsible blocks palette-based borders and backgrounds, plus configurable icons. Configure a shared color, override individual types, or add custom types and icons under `[theme.admonitions]`. See [admonition configuration](../components/admonitions.md#configuration) and the [admonition examples](../components/admonitions.md).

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

You can enable annotations and shareable line selections on individual blocks with the `.annotate` and `.select` classes. Give a selectable block its own ID so its line links survive changes to the order of blocks on the page. The [code examples](../components/code-blocks.md) show the markup, including keyboard key notation.

## Content and Markdown

The enabled Markdown extensions and the core engine styles support the following content. The demos pair rendered examples with their source.

| Content | What you can use |
| --- | --- |
| [Admonitions](../components/admonitions.md) | Callouts, custom titles, and collapsible blocks. |
| [Content tabs](../components/content-tabs.md) | Tabbed code examples or other content. |
| [Grids and cards](../components/grids.md) | Linked cards that stack on narrow screens. |
| [Buttons](../components/buttons.md) | Links styled as default or accent buttons, with optional solid fills and icons. |
| [Icons and emoji](../components/icons-emojis.md) | SVG icons and emoji, with optional color classes. |
| [Images](../components/images.md) | Captions and lazy loading when you add the corresponding markup. |
| [Abbreviations](../components/abbreviations.md) | Definitions shown when readers hover over an abbreviation. |
| [Footnotes](../components/footnotes.md) | References with single-line or multiline notes. |
| [Lists](../components/lists.md) | Ordered, unordered, definition, and task lists. |
| [Formatting](../components/formatting.md) | Change markup, highlighted text, subscript, and superscript. |

The configuration also enables smart symbols, emphasis handling, attributes on Markdown elements, Markdown inside HTML, file snippets, and page metadata. The macros plugin is enabled for using variables and macros in page content. Check `markdown_extensions` and `plugins` in `deltadocs.toml` for the configured extensions.

## Sortable tables

DeltaDocs adds sortable columns to article tables with headers, excluding code-highlighting tables. Sorting works with a mouse or keyboard, with visible focus on the sort buttons. Tables are initialized on first load and after instant navigation. See the [table examples](../components/data-tables.md) for controls and markup.

## Diagrams

Mermaid support is configured through SuperFences and the core engine. DeltaDocs adds fonts and theme colors for labels, nodes, notes, and arrows. The theme uses shared diagram styles for contrast and typography.

Diagrams are centered when they fit and scroll horizontally when they are wider than the page. Diagrams have a transparent background. The optional `.deltadocs-diagram-scroll` wrapper adds padding. Add `tabindex="0"` to make the wrapper keyboard-scrollable with a visible focus outline. See the [diagram examples](../components/diagrams.md) for the wrapper markup and supported diagram examples.

## Footer

DeltaDocs renders a configurable list of footer text items with optional icons and links, automatic dividers, and a custom layout for social links. See [footer customization](../guides/customization/footer.md) for settings and examples.

## Style fixes

DeltaDocs's `fixes.css` includes these adjustments:

- Search placeholder text, selections, table headers, and checked task items use theme colors.
- Active navigation tabs use bold text.
- Buttons have custom padding, borders, colors, icon alignment, and visible keyboard focus. On coarse-pointer devices, they have a minimum height of 44 pixels.
- Code toolbar controls use the code foreground and accent colors.
- The back-to-top and mobile table of contents buttons share the theme background tint and foreground colors, with visible keyboard focus. Header text is vertically aligned.

The file also contains commented CSS for hiding the entire footer or setting a separate header background. Uncomment those rules if you want either customization.

## Authoring and publishing

The authoring setup includes local draft previews, production draft exclusion, and strict link checks. See [authoring and preview](../guides/writing-pages.md) for commands and configuration. DeltaDocs minifies HTML and the table-sorting script. PyMdown removes ordinary Markdown comments.

The included GitHub workflow runs strict builds for pull requests and publishes the default branch to GitHub Pages. See the [setup instructions](../index.md) for installation and deployment details.

Math rendering and a tags index require additional configuration. The [optional features guide](../guides/writing-pages.md#optional-features) explains how to add them.
