---
hide:
  - navigation
  - toc
---

<div class="dd-landing" markdown>

<section class="dd-hero" markdown>

# One system,<br> to document them all!

<p class="dd-intro">Turn your Markdown into a documentation site that feels like your project. 55 color schemes, expressive authoring, and an official Agent Skill to help your AI assistant build and maintain it.</p>

<div class="dd-actions" markdown>

[Start building :lucide-arrow-right:](#your-next-docs-site-starts-here){ .md-button }
[Explore the features](#features){ .md-button .md-button--outline }
[Playground](themes/playground.md){ .md-button .md-button--outline }

</div>

</section>

<section class="dd-get-started" markdown>

## Your next docs site starts here.

Choose how you want to work. Ask your AI assistant to handle setup and authoring, or configure the site yourself in the terminal.

<section class="dd-start" markdown>

<div class="dd-start-copy" markdown>

### Build with your AI assistant

Open your project in Codex, Claude Code, Cursor, Gemini CLI, or OpenCode and start with the request shown here. Your assistant can install DeltaDocs, run non-interactive setup, and install the bundled skill for your agent.

Once the skill is installed, reload your agent if needed and select **deltadocs**. Ask it to write guides from your code, tune your theme, review outdated pages, or fix strict-build errors.

[Install the Agent Skill :lucide-arrow-up-right:](ai/installation.md) · [See example requests](ai/usage.md)

</div>

<div class="dd-terminal dd-assistant" markdown>

<div class="dd-terminal-title">AI assistant · example request</div>

```text
Set up DeltaDocs for this project. Inspect the repository, install DeltaDocs with uv, and use non-interactive setup to install its official skill for my agent. Preserve existing docs and configuration.
```

<p class="dd-terminal-note">Then select the deltadocs skill and keep going:</p>

```text
Use deltadocs to write a getting-started guide from this project's source, add it to navigation, and run a strict build. Report the changes and checks.
```

<p class="dd-terminal-note">Review the changes and validation results before publishing.</p>

</div>

</section>

<section class="dd-start" markdown>

<div class="dd-start-copy" markdown>

### Take the terminal route

Install [uv](https://docs.astral.sh/uv/), then run these three commands in your uv-managed project. The setup wizard walks you through your site, theme, fonts, optional Agent Skill, and publishing workflow.

Edit your Markdown, preview it locally, and run `uv run deltadocs build --strict` before publishing. You can add the skill later without replacing your pages.

[Build your first site :lucide-arrow-up-right:](get-started/index.md) · [Write your first page](guides/writing-pages.md)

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

</section>

<section class="dd-features" markdown>

## From your first page to a published site. { #features }

<div class="dd-feature-grid" markdown>

<div class="dd-feature dd-feature-ai" markdown>

:lucide-file-code-2:{ .dd-feature-icon }

### An Agent Skill for your docs

Give your coding assistant DeltaDocs-specific guidance for setup, configuration, migration, themes, and source-based writing. Use it to review documentation against your code and run the project's validation checks.

The skill ships with the Python package. Installing it works offline, stays local to your project, and protects modified managed files during updates.

[AI integration :lucide-arrow-right:](ai/index.md) · [Skill capabilities](ai/capabilities.md)

</div>

<div class="dd-feature" markdown>

:lucide-palette:{ .dd-feature-icon }

### 55 schemes. Both display modes.

Choose from 21 theme families, switch between light and dark, and tune primary and accent colors. Customize text, code, and diagram fonts, served locally with JetBrains Mono as the default.

[Explore the theme :lucide-arrow-right:](themes/index.md)

</div>

<div class="dd-feature" markdown>

:lucide-search:{ .dd-feature-icon }

### Help readers find their way

Search with highlighted matches, instant navigation, tabs, a table of contents, heading permalinks, back-to-top controls, and previous/next page links.

[Navigation and search :lucide-arrow-right:](get-started/features.md#navigation-and-search)

</div>

<div class="dd-feature" markdown>

:lucide-file-code-2:{ .dd-feature-icon }

### Code worth reading

Language-aware highlighting, line numbers, highlighted lines, copy buttons, annotations, and shareable line selections. Keep related examples together with content tabs.

[Code examples :lucide-arrow-right:](components/code-blocks.md) · [Content tabs](components/content-tabs.md)

</div>

<div class="dd-feature" markdown>

:lucide-workflow:{ .dd-feature-icon }

### Diagrams and sortable data

Explain a flow with Mermaid diagrams that follow your fonts and palette. Let readers sort table columns with a mouse or keyboard; wide diagrams scroll within the page.

[Mermaid diagrams :lucide-arrow-right:](components/diagrams.md) · [Sortable tables](components/data-tables.md)

</div>

<div class="dd-feature" markdown>

:lucide-shapes:{ .dd-feature-icon }

### Icons, callouts, and your identity

Choose from eight interface icon sets and use SVG icons and emoji in your pages. Give admonitions and collapsible blocks their own colors and icons, including custom types.

[Icons and emoji :lucide-arrow-right:](components/icons-emojis.md) · [Admonitions](components/admonitions.md)

</div>

<div class="dd-feature" markdown>

:lucide-git-branch:{ .dd-feature-icon }

### Preview, validate, publish

Preview drafts locally and exclude them from production. Catch broken links and anchors with strict builds. Export a GitHub Actions workflow to check pull requests and deploy to GitHub Pages.

[Drafts and validation :lucide-arrow-right:](guides/drafts.md) · [Publish your site](guides/publishing.md)

</div>

</div>

</section>

<section class="dd-authoring" markdown>

## More ways to explain an idea.

Every authoring guide pairs rendered examples with the Markdown behind them.

<div class="dd-authoring-grid" markdown>

<div markdown>

### Structure your content

- [Grids and linked cards](components/grids.md) for page collections.
- [Buttons](components/buttons.md) for clear calls to action.
- [Ordered, definition, and task lists](components/lists.md) for steps and checklists.
- [Images, captions, and lazy loading](components/images.md) for visual explanations.

</div>

<div markdown>

### Add context and detail

- [Abbreviations](components/abbreviations.md) for inline definitions.
- [Footnotes](components/footnotes.md) for supporting references.
- [Formatting](components/formatting.md) for highlights, edits, subscript, and superscript.
- [Keyboard notation](components/code-blocks.md#adding-keyboard-keys) for shortcuts.

</div>

<div markdown>

### Reuse and extend

Use file snippets, variables and macros, page metadata, element attributes, and Markdown inside HTML. Smart symbols and inline code highlighting are included too.

[Markdown capabilities :lucide-arrow-right:](get-started/features.md#content-and-markdown)

See [optional features](guides/writing-pages.md#optional-features) for math configuration and tags-index compatibility limits.

</div>

</div>

</section>

<section class="dd-customize" markdown>

## Your configuration. Your site.

Start with shared defaults and override what you need in `deltadocs.toml`. The seven-step setup wizard offers Basic or Full configuration, palette and diagram color selection, font choices, optional Agent Skill installation, and workflow installation.

<div class="dd-authoring-grid" markdown>

<div markdown>

### Make it yours

Customize [colors and content utilities](guides/customization/colors.md), [fonts](reference/fonts.md), [footer notes and social links](guides/customization/footer.md), your logo, and favicon. Add CSS, JavaScript, or individual template overrides while keeping the packaged theme up to date.

[Customization guide :lucide-arrow-right:](guides/customization/index.md)

</div>

<div markdown>

### Export what you need

Export Basic or Full config, a theme copy, or the GitHub Pages workflow independently. Configure navigation, build paths, locale, validation, extensions, and plugins in one place.

[Commands and exports :lucide-arrow-right:](reference/cli.md) · [Configuration](reference/configuration.md)

</div>

<div markdown>

### Prepare the output

Serve fonts locally, minify HTML and scripts, and configure redirects. Generate LLM text output using your published site URL. Check the compatibility guide for bundled integrations and network requirements.

[Integrations and compatibility :lucide-arrow-right:](reference/compatibility.md#bundled-integrations-and-outputs)

</div>

</div>

</section>

<section class="dd-next" markdown>

<div markdown>

## Already have documentation?

Keep your pages. Bring your settings. Setup detects existing DeltaDocs and supported MkDocs configurations; migration and resource exports give you more control.

</div>

[Migrate your configuration :lucide-arrow-right:](guides/migration.md){ .md-button .md-button--outline }

</section>

<div class="dd-resource-links" markdown>

[AI integration](ai/index.md) · [CLI commands](reference/cli.md) · [Customize your site](guides/customization/index.md) · [Drafts](guides/drafts.md) · [Strict builds](guides/validation.md) · [Export resources](reference/configuration.md)

</div>

</div>
