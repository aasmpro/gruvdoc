---
hide:
  - navigation
  - toc
---

<div class="dd-landing" markdown>

<section class="dd-hero" markdown>

# One system,<br> to document them all!

<p class="dd-intro">A documentation system built for developers and AI agents. Create, customize, and maintain Markdown-powered documentation with 55 color schemes, rich authoring features, and a dedicated Agent Skill.</p>

<div class="dd-actions" markdown>

[Start building :lucide-arrow-right:](#your-next-docs-site-starts-here){ .md-button }
[Explore the features](#features){ .md-button .md-button--outline }
[Playground](themes/playground.md){ .md-button .md-button--outline }

</div>

</section>

<section class="dd-get-started" id="your-next-docs-site-starts-here" markdown>

<section class="dd-start" markdown>

<div class="dd-start-copy" markdown>

### Build with your AI assistant

Install using [skills.sh](https://www.skills.sh/aasmpro/deltadocs)

Review the generated pages, configuration, and validation results before
publishing. See [skill installation](https://deltadocs.amiri.cc/ai/installation/)
for agent-specific options and [example requests](https://deltadocs.amiri.cc/ai/usage/)
for writing, theming, and maintenance tasks.

</div>

<div class="dd-terminal dd-assistant" markdown>

<div class="dd-terminal-title" markdown>

:lucide-circle:{ .dd-agent-icon aria-hidden="true" } Sauron Agent

</div>

```
npx skills add aasmpro/deltadocs
```

or simply prompt your agent:

```text
Set up DeltaDocs and its official Agent Skill for this project, preserving existing docs and configuration. check https://deltadocs.amiri.cc for instructions.
```

then use it:

```text
Use deltadocs to write a getting-started guide from this project's source, add it to navigation, and run a strict build. Report the changes and checks.
```

</div>

</section>

<section class="dd-start" markdown>

<div class="dd-start-copy" markdown>

### Take the terminal route

**Setup** follows 7 steps: project, repository, theme, palette, fonts, AI integration, and workflow configs. It detects existing DeltaDocs, Zensical or
MkDocs configs and prefills their values.

Choose Basic for common settings plus your choices, or Full for explicit
defaults and commented optional examples. Imported settings are preserved in
both modes.

Read the [setup guide](https://deltadocs.amiri.cc/reference/setup/) for the full wizard, color-grid
controls, and existing-config behavior.

</div>

<div class="dd-terminal" markdown>

<div class="dd-terminal-title"><span aria-hidden="true">● ● ●</span> terminal</div>

Install [DeltaDocs from PyPI](https://pypi.org/project/deltadocs/) in your project:

```sh
uv add deltadocs
```

Configure a site interactively:

```sh
uv run deltadocs setup
```

Serve or build your docs:
```sh
uv run deltadocs serve
uv run deltadocs build --strict
```

</div>

</section>

<section class="dd-start" markdown>

<div class="dd-start-copy" markdown>

### Export individual resources

Config export writes `deltadocs.toml` and asks before replacing it. In a script,
specify basic/full explicitly; an existing config is never replaced without an
interactive confirmation. Theme export requires a new destination directory.
Workflow export creates `.github/workflows/deltadocs.yml` and refuses to replace
an existing file. Neither export creates documentation pages.

The workflow builds with `deltadocs build --strict` and deploys to GitHub Pages.
Commit `pyproject.toml` and `uv.lock`, and select **GitHub Actions** as the Pages
source in repository settings.

</div>

<div class="dd-terminal" markdown>

<div class="dd-terminal-title"><span aria-hidden="true">● ● ●</span> terminal</div>

Export individual resources without running setup:

```sh
uv run deltadocs export config       # choose basic/full interactively
uv run deltadocs export config basic
uv run deltadocs export config full
uv run deltadocs export theme overrides
uv run deltadocs export workflow
```

</div>

</section>

</section>

<section class="dd-features" markdown>

## Features { #features }

<div class="dd-feature-grid" markdown>

<div class="dd-feature dd-feature-ai" markdown>

:lucide-bot:{ .dd-feature-icon }

### An Agent Skill for your docs

Give your coding assistant DeltaDocs-specific guidance for setup, configuration, migration, themes, and source-based writing. Use it to review documentation against your code and run the project's validation checks.

The skill ships with the Python package. Installing it works offline, stays local to your project, and protects modified managed files during updates.

[Use the Agent Skill :lucide-arrow-right:](usage/agent-skill/index.md)

</div>

<div class="dd-feature" markdown>

:lucide-palette:{ .dd-feature-icon }

### Choose a color scheme

Choose from 21 theme families, switch between light and dark, and tune primary and accent colors. Customize text, code, and diagram fonts, served locally with JetBrains Mono as the default.

[Explore the theme :lucide-arrow-right:](themes/index.md)

</div>

<div class="dd-feature" markdown>

:lucide-search:{ .dd-feature-icon }

### Help readers find their way

Search with highlighted matches, instant navigation, tabs, a table of contents, heading permalinks, back-to-top controls, and previous/next page links.

[Navigation and search :lucide-arrow-right:](usage/features.md#navigation-and-search)

</div>

<div class="dd-feature" markdown>

:lucide-file-code-2:{ .dd-feature-icon }

### Format code examples

Language-aware highlighting, line numbers, highlighted lines, copy buttons, annotations, and shareable line selections. Keep related examples together with content tabs.

[Code examples :lucide-arrow-right:](authoring/components/code-blocks.md) · [Content tabs](authoring/components/content-tabs.md)

</div>

<div class="dd-feature" markdown>

:lucide-workflow:{ .dd-feature-icon }

### Diagrams and sortable data

Explain a flow with Mermaid diagrams that follow your fonts and palette. Let readers sort table columns with a mouse or keyboard; wide diagrams scroll within the page.

[Mermaid diagrams :lucide-arrow-right:](authoring/components/diagrams.md) · [Sortable tables](authoring/components/data-tables.md)

</div>

<div class="dd-feature" markdown>

:lucide-shapes:{ .dd-feature-icon }

### Add icons and callouts

Choose from eight interface icon sets and use SVG icons and emoji in your pages. Give admonitions and collapsible blocks their own colors and icons, including custom types.

[Icons and emoji :lucide-arrow-right:](authoring/components/icons-and-emojis.md) · [Admonitions](authoring/components/admonitions.md)

</div>

<div class="dd-feature" markdown>

:lucide-git-branch:{ .dd-feature-icon }

### Preview, validate, publish

Preview drafts locally and exclude them from production. Catch broken links and anchors with strict builds. Export a GitHub Actions workflow to check pull requests and deploy to GitHub Pages.

[Drafts and validation :lucide-arrow-right:](authoring/preview-drafts.md) · [Publish your site](usage/publishing.md)

</div>

</div>

</section>

<section class="dd-authoring" markdown>

## Write your pages

Every authoring guide pairs rendered examples with the Markdown behind them.

<div class="dd-authoring-grid" markdown>

<div markdown>

### Structure your content

- [Grids and linked cards](authoring/components/grids.md) for page collections.
- [Buttons](authoring/components/buttons.md) for clear calls to action.
- [Ordered, definition, and task lists](authoring/components/lists.md) for steps and checklists.
- [Images, captions, and lazy loading](authoring/components/images.md) for visual explanations.

</div>

<div markdown>

### Add context and detail

- [Abbreviations](authoring/components/abbreviations.md) for inline definitions.
- [Footnotes](authoring/components/footnotes.md) for supporting references.
- [Formatting](authoring/components/formatting.md) for highlights, edits, subscript, and superscript.
- [Keyboard notation](authoring/components/code-blocks.md#adding-keyboard-keys) for shortcuts.

</div>

<div markdown>

### Reuse and extend

Use file snippets, variables and macros, page metadata, element attributes, and Markdown inside HTML. Smart symbols and inline code highlighting are included too.

[Markdown capabilities :lucide-arrow-right:](usage/features.md#content-and-markdown)

See [optional features](authoring/index.md#optional-features) for math configuration and tags-index compatibility limits.

</div>

</div>

</section>

<section class="dd-customize" markdown>

## Configure your site

Start with shared defaults and override what you need in `deltadocs.toml`. The seven-step setup wizard offers Basic or Full configuration, palette and diagram color selection, font choices, optional Agent Skill installation, and workflow installation.

<div class="dd-authoring-grid" markdown>

<div markdown>

### Customize the theme

Customize [colors and content utilities](themes/colors.md), [fonts](themes/fonts.md), [footer notes and social links](authoring/components/footer.md), your logo, and favicon. Add CSS, JavaScript, or individual template overrides while keeping the packaged theme up to date.

[Customization guide :lucide-arrow-right:](themes/customization.md)

</div>

<div markdown>

### Export what you need

Export Basic or Full config, a theme copy, or the GitHub Pages workflow independently. Configure navigation, build paths, locale, validation, extensions, and plugins in one place.

[Commands and exports :lucide-arrow-right:](usage/cli.md) · [Configuration](setup/configs.md)

</div>

<div markdown>

### Prepare the output

Serve fonts locally, minify HTML and scripts, and configure redirects. Generate LLM text output using your published site URL. Check the compatibility guide for bundled integrations and network requirements.

[Integrations and compatibility :lucide-arrow-right:](usage/compatibility.md#bundled-integrations-and-outputs)

</div>

</div>

</section>

<section class="dd-next" markdown>

<div markdown>

## Already have documentation?

Setup preserves your pages and detects existing DeltaDocs and supported MkDocs configurations; migration and resource exports give you more control.

</div>

[Migrate your configuration :lucide-arrow-right:](setup/migration.md){ .md-button .md-button--outline }

</section>

<div class="dd-resource-links" markdown>

[AI integration](usage/agent-skill/index.md) · [CLI commands](usage/cli.md) · [Customize your site](themes/customization.md) · [Drafts](authoring/preview-drafts.md) · [Strict builds](usage/validation.md) · [Export resources](setup/configs.md)

</div>

</div>
