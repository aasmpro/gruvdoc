# DeltaDocs

DeltaDocs is a static site generator with JetBrains Mono, keyboard-sortable tables,
and publishing workflows. Choose from 55 bundled color schemes across 21 families,
including Gruvbox, Catppuccin, Tokyo Night, Dracula, and Nord.

## Preview this site

Install [uv](https://docs.astral.sh/uv/), then run:

```sh
uv sync --locked
uv run deltadocs serve
uv run deltadocs build --strict
```

The first uncached build downloads JetBrains Mono. DeltaDocs serves the resulting
fonts from the generated site.

## Use DeltaDocs in another project

Install [DeltaDocs from PyPI](https://pypi.org/project/deltadocs/) in your project:

```sh
uv add deltadocs
```

Configure a site interactively:

```sh
uv run deltadocs setup
uv run deltadocs serve
uv run deltadocs build --strict
```

Setup follows seven steps: project, repository, theme, palette (including diagram
colors), fonts, optional AI integration, and workflow/save. It detects existing DeltaDocs or other supported
MkDocs configs and prefills their values. Navigation and footer settings stay
in the config. Workflow installation defaults to Yes; overwrites require
confirmation.

Choose Basic for common settings plus your choices, or Full for explicit
defaults and commented optional examples. Imported settings are preserved in
both modes. Use DeltaDocs build/serve to apply the customized layout and defaults.

Read the [setup guide](docs/reference/setup.md) for the full wizard, color-grid
controls, and existing-config behavior. The [configuration guide](docs/reference/configuration.md)
covers sections, inheritance, exports, and migration. New project names default
to DeltaDocs; text, code, and diagram fonts default to JetBrains Mono.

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
source in repository settings. The PyPI publishing workflow is not exported.

Theme styles, scripts, fonts, and templates are loaded from the installed
package and update with package upgrades. `custom_dir` is only needed for your
own template overrides. The optional theme export creates a separately maintained
copy. Fonts are downloaded on the first uncached build and served locally.
Custom font choices refer to Google Fonts family names.

## Choose a color scheme

Select a named palette directly in `deltadocs.toml`:

```toml
[theme.palette]
scheme = "catppuccin-mocha"
# Optional overrides:
primary = "blue"
accent = "light-purple"
```

Catppuccin offers `catppuccin-mocha`, `catppuccin-macchiato`,
`catppuccin-frappe`, and `catppuccin-latte`. Gruvbox is a single `gruvbox` scheme
and remains the default. There is no separate palette `variant` setting.
See [all schemes and palette tables](docs/themes/index.md) for exact identifiers.

Every scheme uses `dark-red`, `red`, `light-red` and the same pattern for other
hues and gray. Neutral scales are `dark-0`–`dark-6` and `light-0`–`light-6`;
`bg0`–`bg6` and `fg0`–`fg6` follow the display mode. Black and white are global
colors. The light/dark toggle keeps the selected scheme and uses its own native
dark and light neutrals. Only missing numbered levels are generated.

## Choose an icon set

Set the interface icon family in `deltadocs.toml`:

```toml
[theme]
icon_set = "remix"
```

Supported sets are `lucide` (default), `material`, `fontawesome`, `octicons`,
`tabler`, `hugeicons`, `phosphor`, and `remix`. Common interface icons are bundled,
including 202 SVGs across the four added sets, so switching sets needs no icon
downloads. Explicit per-icon settings still take priority.

Content uses explicit shortcodes such as `:tabler-star:`. Bundled icons work
offline; additional icons from the four added sets download on first use and
stay in `.cache/deltadocs/icon-theme/`. Preserve that cache for offline builds
and CI. Generated pages include the SVGs and need no icon API access in readers'
browsers. See [Icons and emoji](docs/components/icons-emojis.md) for all sets, examples,
overrides, and download troubleshooting.

## Migrate an existing configuration

```sh
uv run deltadocs migrate existing.toml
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
integration examples. See the [configuration reference](docs/reference/configuration.md) and [migration guide](docs/guides/migration.md)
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
For automation, use `deltadocs setup --non-interactive --agents codex,claude-code`
or skip integration with `--no-skill`. Existing config and Markdown are preserved.

The repository also supports optional skills CLI distribution via
`npx skills add aasmpro/deltadocs --skill deltadocs` after publication. Local
skills CLI discovery/installation is verified; the public listing must be checked
separately. See [AI integration](docs/ai/index.md),
[implementation and validation](docs/contributing/ai-integration-report.md), and
[changelog](docs/reference/changelog.md).
