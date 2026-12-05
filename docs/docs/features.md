# Features

GruvDoc bundles a Gruvbox theme, local fonts, custom styles, and publishing workflows with a configured Material for MkDocs site. This page covers the GruvDoc additions and the features enabled through MkDocs, Material, Markdown extensions, and plugins.

## Theme and fonts

GruvDoc provides 24 color choices for both `primary` and `accent`, plus a black primary preset. The Gruvbox scheme applies its palette to page backgrounds, text, links, code, and other interface elements. CSS variables expose the palette, and the `color-*` and `bg-color-*` utility classes let you use it in your content. See [colors](colors.md) and [using colors in content](colors.md#using-colors-in-content).

GruvDoc serves JetBrains Mono locally for text and code, with Google Fonts requests disabled. See [fonts](fonts.md) for available weights and configuration.

GruvDoc also gives admonitions and collapsible blocks Gruvbox borders, backgrounds, and icons. See the [admonition examples](../demo/admonitions.md).

## Navigation and search

The Material configuration enables instant navigation, sticky navigation tabs, a table of contents integrated into the sidebar, a back-to-top button, and previous/next page links in the footer. MkDocs provides site search, with Material's search highlighting enabled. Headings have `#` permalinks for sharing sections.

These settings live in `mkdocs.yml` under `theme.features`, `markdown_extensions`, and `plugins`.

## Code blocks

The configured highlighting extensions support language-aware syntax highlighting, line numbers, highlighted lines, and inline code highlighting. Material adds copy buttons.

You can enable annotations and shareable line selections on individual blocks with the `.annotate` and `.select` classes. Give a selectable block its own ID so its line links survive changes to the order of blocks on the page. The [code examples](../demo/code-blocks.md) show the markup, including keyboard key notation.

## Content and Markdown

The enabled Markdown extensions and Material styles support the following content. The demos pair rendered examples with their source.

| Content | What you can use |
| --- | --- |
| [Admonitions](../demo/admonitions.md) | Callouts, custom titles, and collapsible blocks. |
| [Content tabs](../demo/content-tabs.md) | Tabbed code examples or other content. |
| [Grids and cards](../demo/grids.md) | Linked cards that stack on narrow screens. |
| [Buttons](../demo/buttons.md) | Links styled as default or primary buttons, with optional icons. |
| [Icons and emoji](../demo/icons-emojis.md) | SVG icons and emoji, with optional color classes. |
| [Images](../demo/images.md) | Captions and lazy loading when you add the corresponding markup. |
| [Abbreviations](../demo/abbreviations.md) | Definitions shown when readers hover over an abbreviation. |
| [Footnotes](../demo/footnotes.md) | References with single-line or multiline notes. |
| [Lists](../demo/lists.md) | Ordered, unordered, definition, and task lists. |
| [Formatting](../demo/formatting.md) | Change markup, highlighted text, subscript, and superscript. |

The configuration also enables smart symbols, emphasis handling, attributes on Markdown elements, Markdown inside HTML, file snippets, and page metadata. The macros plugin is enabled for using variables and macros in page content. Check `markdown_extensions` and `plugins` in `mkdocs.yml` for the configured extensions.

## Sortable tables

GruvDoc adds sortable columns to article tables with headers, excluding code-highlighting tables. Sorting works with a mouse or keyboard, with visible focus on the sort buttons. Tables are initialized on first load and after instant navigation. See the [table examples](../demo/data-tables.md) for controls and markup.

## Diagrams

Mermaid support is configured through SuperFences and Material. GruvDoc adds fonts and theme colors for labels, nodes, notes, and arrows. Its `mermaid-theme.js` adjusts rendered diagrams to give titles, labels, notes, and legends enough space, including sequence loops, timeline cards, user journey boxes, requirement boxes, and Git graphs.

Diagrams are centered when they fit and scroll horizontally when they are wider than the page. The optional `.gruvdoc-diagram-scroll` wrapper adds padding and a theme-colored background. Add `tabindex="0"` to make the wrapper keyboard-scrollable with a visible focus outline. See the [diagram examples](../demo/diagrams.md) for the wrapper markup and supported diagram examples.

## Footer

GruvDoc adds linked version and license labels, configurable “Made with” credits, and a custom layout for copyright and social links. See [footer customization](utils.md) for settings and examples.

## Style fixes

GruvDoc's `fixes.css` includes these adjustments:

- Search placeholder text, selections, table headers, and checked task items use theme colors.
- Active navigation tabs use bold text.
- Buttons have custom padding, borders, colors, icon alignment, and visible keyboard focus. On coarse-pointer devices, they have a minimum height of 44 pixels.
- Code toolbar controls use the code foreground and accent colors.
- The back-to-top button has a theme-colored border and aligned icon. Header text is vertically aligned.

The file also contains commented CSS for hiding the entire footer or setting a separate header background. Uncomment those rules if you want either customization.

## Authoring and publishing

The authoring setup includes local draft previews, production draft exclusion, and strict link checks. See [authoring and preview](authoring.md) for commands and configuration. The minify plugin is configured to minify HTML and JavaScript and remove HTML comments.

The included GitHub workflow builds pull requests and publishes the default branch to GitHub Pages. The GitLab workflow builds and publishes the default branch. Both run strict builds. See the [setup instructions](../index.md) for installation and deployment details.

Math rendering and a tags index require additional configuration. The [optional features guide](authoring.md#optional-features) explains how to add them.
