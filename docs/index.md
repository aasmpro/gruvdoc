---
hide:
  - navigation
  - toc
---

<div class="dd-landing" markdown>

<section class="dd-hero" markdown>

# One system,<br> to document them all!

<p class="dd-intro">Turn your Markdown into a documentation site that feels like your project. 55 color schemes, expressive authoring, and a clear path from first page to published.</p>

<div class="dd-actions" markdown>

[Start building :lucide-arrow-right:](docs/setup.md){ .md-button }
[Explore the features](#features){ .md-button .md-button--outline }

</div>

<p class="dd-hero-note">Python package. Local fonts. Your Markdown.</p>

</section>

<section class="dd-start" markdown>

<div class="dd-start-copy" markdown>

## Your next docs site starts here.

Install [uv](https://docs.astral.sh/uv/), then run these three commands in your uv-managed project. The setup wizard walks you through your site, theme, fonts, and publishing workflow.

[Meet the setup wizard :lucide-arrow-up-right:](docs/setup.md)

</div>

<div class="dd-terminal" markdown>

<div class="dd-terminal-title"><span aria-hidden="true">● ● ●</span> terminal</div>

```sh
uv add deltadocs
uv run deltadocs setup
uv run deltadocs serve
```

<p class="dd-terminal-note">Write a page. Preview locally. Make it yours.</p>

</div>

</section>

<section class="dd-features" markdown>

## From your first page to a published site. { #features }

<div class="dd-feature-grid" markdown>

<div class="dd-feature" markdown>

:lucide-palette:{ .dd-feature-icon }

### 55 schemes. Both display modes.

Choose from 21 theme families, switch between light and dark, and tune primary and accent colors. Customize text, code, and diagram fonts, served locally with JetBrains Mono as the default.

[Explore the theme :lucide-arrow-right:](themes/index.md)

<div class="dd-swatches" aria-label="Gruvbox palette preview"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>

</div>

<div class="dd-feature" markdown>

:lucide-search:{ .dd-feature-icon }

### Help readers find their way

Search with highlighted matches, instant navigation, tabs, a table of contents, heading permalinks, back-to-top controls, and previous/next page links.

[Navigation and search :lucide-arrow-right:](docs/features.md#navigation-and-search)

</div>

<div class="dd-feature" markdown>

:lucide-file-code-2:{ .dd-feature-icon }

### Code worth reading

Language-aware highlighting, line numbers, highlighted lines, copy buttons, annotations, and shareable line selections. Keep related examples together with content tabs.

[Code examples :lucide-arrow-right:](demo/code-blocks.md) · [Content tabs](demo/content-tabs.md)

</div>

<div class="dd-feature" markdown>

:lucide-workflow:{ .dd-feature-icon }

### Diagrams and sortable data

Explain a flow with Mermaid diagrams that follow your fonts and palette. Let readers sort table columns with a mouse or keyboard; wide diagrams scroll within the page.

[Mermaid diagrams :lucide-arrow-right:](demo/diagrams.md) · [Sortable tables](demo/data-tables.md)

</div>

<div class="dd-feature" markdown>

:lucide-shapes:{ .dd-feature-icon }

### Icons, callouts, and your identity

Choose from eight interface icon sets and use SVG icons and emoji in your pages. Give admonitions and collapsible blocks their own colors and icons, including custom types.

[Icons and emoji :lucide-arrow-right:](demo/icons-emojis.md) · [Admonitions](demo/admonitions.md)

</div>

<div class="dd-feature" markdown>

:lucide-git-branch:{ .dd-feature-icon }

### Preview, validate, publish

Preview drafts locally and exclude them from production. Catch broken links and anchors with strict builds. Export a GitHub Actions workflow to check pull requests and deploy to GitHub Pages.

[Drafts and validation :lucide-arrow-right:](docs/authoring.md) · [Publishing setup](docs/setup.md)

</div>

</div>

</section>

<section class="dd-authoring" markdown>

## More ways to explain an idea.

Every authoring guide pairs rendered examples with the Markdown behind them.

<div class="dd-authoring-grid" markdown>

<div markdown>

### Structure your content

- [Grids and linked cards](demo/grids.md) for page collections.
- [Buttons](demo/buttons.md) for clear calls to action.
- [Ordered, definition, and task lists](demo/lists.md) for steps and checklists.
- [Images, captions, and lazy loading](demo/images.md) for visual explanations.

</div>

<div markdown>

### Add context and detail

- [Abbreviations](demo/abbreviations.md) for inline definitions.
- [Footnotes](demo/footnotes.md) for supporting references.
- [Formatting](demo/formatting.md) for highlights, edits, subscript, and superscript.
- [Keyboard notation](demo/code-blocks.md#adding-keyboard-keys) for shortcuts.

</div>

<div markdown>

### Reuse and extend

Use file snippets, variables and macros, page metadata, element attributes, and Markdown inside HTML. Smart symbols and inline code highlighting are included too.

[Markdown capabilities :lucide-arrow-right:](docs/features.md#content-and-markdown)

[Math rendering and tag indexes](docs/authoring.md#optional-features) are available with additional configuration.

</div>

</div>

</section>

<section class="dd-customize" markdown>

## Your configuration. Your site.

Start with shared defaults and override what you need in `deltadocs.toml`. The six-step setup wizard offers Basic or Full configuration, palette and diagram color selection, font choices, and workflow installation.

<div class="dd-authoring-grid" markdown>

<div markdown>

### Make it yours

Customize [colors and content utilities](docs/colors.md), [fonts](docs/fonts.md), [footer notes and social links](docs/utils.md), your logo, and favicon. Add CSS, JavaScript, or individual template overrides while keeping the packaged theme up to date.

[Customization guide :lucide-arrow-right:](customization/index.md)

</div>

<div markdown>

### Export what you need

Export Basic or Full config, a theme copy, or the GitHub Pages workflow independently. Configure navigation, build paths, locale, validation, extensions, and plugins in one place.

[Commands and exports :lucide-arrow-right:](usage/index.md) · [Configuration](docs/configuration.md)

</div>

<div markdown>

### Prepare the output

Serve fonts locally, minify HTML and scripts, and configure redirects. Generate LLM text output using your published site URL. Check the compatibility guide for bundled integrations and network requirements.

[Integrations and compatibility :lucide-arrow-right:](reference/index.md#bundled-integrations-and-outputs)

</div>

</div>

</section>

<section class="dd-next" markdown>

<div markdown>

## Already have documentation?

Keep your pages. Bring your settings. Setup detects existing DeltaDocs and supported MkDocs configurations; migration and resource exports give you more control.

</div>

[Configuration & migration :lucide-arrow-right:](docs/configuration.md){ .md-button .md-button--outline }

</section>

<div class="dd-resource-links" markdown>

[CLI commands](usage/index.md) · [Customize your site](customization/index.md) · [Drafts & strict builds](docs/authoring.md) · [Export resources](docs/configuration.md)

</div>

</div>
