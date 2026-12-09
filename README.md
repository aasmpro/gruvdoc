# DeltaDocs

### One system, to document them all!

A documentation system built for developers and AI agents. Create, customize, and maintain Markdown-powered documentation with 55 color schemes, rich authoring features, and a dedicated Agent Skill.

Explore the [features](https://deltadocs.amiri.cc/usage/features/) or the
[documentations](https://deltadocs.amiri.cc/) for examples and guides.

## Get started

### Build with your AI assistant

Install using [skills.sh](https://www.skills.sh/aasmpro/deltadocs)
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

Review the generated pages, configuration, and validation results before
publishing. See [skill installation](https://deltadocs.amiri.cc/setup/agent-skill/)
for agent-specific options and [example requests](https://deltadocs.amiri.cc/usage/agent-skill/)
for writing, theming, and maintenance tasks.

### Take the terminal route

Install [DeltaDocs from PyPI](https://pypi.org/project/deltadocs/) in your project:

```sh
uv add deltadocs
```

Configure a site interactively:

```sh
uv run deltadocs setup
```

**Setup** follows 7 steps: project, repository, theme, palette, fonts, AI integration, and workflow configs. It detects existing DeltaDocs, Zensical or
MkDocs configs and prefills their values.

Choose Basic for common settings plus your choices, or Full for explicit
defaults and commented optional examples. Imported settings are preserved in
both modes.

Serve or build your docs:
```sh
uv run deltadocs serve
uv run deltadocs build --strict
```

Read the [setup guide](https://deltadocs.amiri.cc/setup/setup-wizard/) for the full wizard, color-grid
controls, and existing-config behavior.

Export individual resources without running setup:

```sh
uv run deltadocs export config       # choose basic/full interactively
uv run deltadocs export config basic
uv run deltadocs export config full
uv run deltadocs export theme overrides
uv run deltadocs export workflow
```

Config export writes `deltadocs.toml` and asks before replacing it. In a script,
specify basic/full explicitly; an existing config is never replaced without an
interactive confirmation. Theme export requires a new destination directory.
Workflow export creates `.github/workflows/deltadocs.yml` and refuses to replace
an existing file. Neither export creates documentation pages.

The workflow builds with `deltadocs build --strict` and deploys to GitHub Pages.
Commit `pyproject.toml` and `uv.lock`, and select **GitHub Actions** as the Pages
source in repository settings.

## Customize it
### Choose a color scheme

Select a named palette directly in `deltadocs.toml`:

```toml
[theme.palette]
scheme = "gruvbox"
# Optional overrides:
primary = "blue"
accent = "light-purple"
```

To select a scheme for each display mode, replace the `scheme` value with:

```toml
scheme = { dark = "catppuccin-mocha", light = "catppuccin-latte" }
```

Both keys are required. The header toggle switches modes and refreshes diagram
colors in place without reloading the page.
See [all schemes and palette tables](https://deltadocs.amiri.cc/themes/) for exact identifiers.

### Set tints and borders

Configure appearance in `deltadocs.toml`:

```toml
[theme.palette]
colored_bg_tint = { dark = 20, light = 10 }
colored_fg_tint = 100
# Optional diagram overrides:
diagram_colored_bg_tint = 25
diagram_colored_fg_tint = 80

[theme.style]
border = { size = "1px", radius = "0.3rem" }
diagram_border = { size = "2px" }
```

Base text and page colors keep their palette values. Diagram tints inherit
when omitted; diagram border fields inherit the site border. Omit border
`color` to follow active text, or set a palette name or hex value. See
[tint settings](docs/themes/colors.md#background-and-foreground-tints) and
[site borders](docs/themes/customization.md#set-site-borders) for defaults,
validation, and component behavior.

### Choose an icon set

Set the interface icon family in `deltadocs.toml`:

```toml
[theme]
icon_set = "lucide"
```

Supported sets are `lucide` (default), `material`, `fontawesome`, `octicons`,
`tabler`, `hugeicons`, `phosphor`, and `remix`.

See [Icons and emoji](https://deltadocs.amiri.cc/authoring/components/icons-and-emojis/) for all sets, examples,
overrides, and download troubleshooting.

## Migrate to DeltaDocs

```sh
uv run deltadocs migrate zensical.toml # or mkdocs.yaml
uv run deltadocs build --strict
```

The migration command writes `deltadocs.toml` beside the source, preserving the original
file and its theme, paths, plugin options, and custom values. Existing output
requires confirmation. Converted files use our short sections with
`defaults = false` under `[project]`, preserving native defaults instead of
silently enabling DeltaDocs features. Opt into shared DeltaDocs settings with
`defaults = true`. TOML input is supported; comments are not retained.

All supported engine settings can pass through our loader. Full config export
includes build paths, asset settings, locale, validation, and commented optional
integration examples. See the [configuration reference](https://deltadocs.amiri.cc/setup/configs/) and [migration guide](https://deltadocs.amiri.cc/setup/migration/)
for the complete field mapping and compatibility details.


## AI integration

The optional official `deltadocs` Agent Skill ships with the Python package.
Install it during setup or add it to an existing project:

```sh
uv run deltadocs skill install --agent codex --agent claude-code
uv run deltadocs skill status --json
uv run deltadocs skill update
```

Installation is project-local, works offline and needs no Node.js or AI service.
Managed file hashes protect local edits. Codex, Claude Code, Cursor, Gemini CLI
and OpenCode have verified discovery paths; model task performance is not implied.
For automation, use `uv run deltadocs setup --non-interactive --agents codex,claude-code`
or skip integration with `--no-skill`. Existing config and Markdown are preserved.

See [AI integration](https://deltadocs.amiri.cc/usage/agent-skill/),
[implementation and validation](https://deltadocs.amiri.cc/contributing/skill-evaluations/), and
[changelog](https://deltadocs.amiri.cc/contributing/changelog/).
