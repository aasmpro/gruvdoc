# Configuration and migration

DeltaDocs uses `deltadocs.toml` with short section names. Its loader translates
these sections before the core engine validates and builds the site. Native engine
settings and arbitrary extension/plugin options are preserved.

## Sections

| Native setting | DeltaDocs setting |
| --- | --- |
| `project.site_name` | `project.name` |
| `project.site_url` | `project.url` |
| `project.site_author` | `project.author` |
| `project.site_description` | `project.description` |
| `project.repo_name`, `project.repo_url` | `repo.name`, `repo.url` |
| `project.edit_uri`, `project.edit_uri_template` | `repo.edit_uri`, `repo.edit_uri_template` |
| `project.remote_branch`, `project.remote_name` | `repo.remote_branch`, `repo.remote_name` |
| `project.nav` | `nav.items` |
| `project.not_in_nav` | `nav.exclude` |
| Navigation and TOC flags in `project.theme.features` | `nav.features` |
| Other `project.theme` settings | `theme` |
| `project.extra.social` | `footer.social` |
| Custom footer notes | `footer.note` |
| `project.copyright` | `footer.copyright` |
| `project.extra.generator` | `footer.generator` |
| Remaining `project.extra` settings | `extra` |
| `project.validation` | `validation` |
| `project.markdown_extensions` | `markdown_extensions` |
| `project.plugins` | `plugins` |

Footer/social entries use `url` instead of `link`. Navigation feature names omit
`navigation.`; TOC flags retain their `toc.` prefix. Unknown custom values under
`extra` and theme options are forwarded unchanged.

Other core settings remain under `[project]`: `docs_dir`, `site_dir`,
`dev_addr`, `watch`, `strict`, `use_directory_urls`, `exclude_docs`, `draft_docs`,
`extra_css`, `extra_javascript`, and `extra_templates`. Compatibility fields such
as `hooks` and `google_analytics` are also forwarded, with behavior determined
by the core engine. Engine-internal normalized fields are not user configuration.

`theme` supports the engine's language, direction, logo, favicon, icons,
`custom_dir`, `static_templates`, the renderer layout variant, and feature flags. DeltaDocs' own
appearance and diagram settings remain available in addition to those fields.
Set `icon_set = "lucide"` in `[theme]` to select the global interface icon set.
Supported sets are `lucide` (default), `material`, `fontawesome`, `octicons`,
`tabler`, `hugeicons`, `phosphor`, and `remix`.
Their common interface icons are bundled; additional content icons download on first use.
The selection applies to navigation, code toolbar controls, task lists, table sorting,
admonitions, tags, and source metadata as well as header and page actions.
Custom logos, content emoji, and explicitly configured social icons keep their own assets.
Explicit `[theme.icon]` paths override it; see [Icons and emoji](../demo/icons-emojis.md#default-icon-set).
Palette `primary`, `accent`, `background`, and `text` accept shared colors or
`{ dark = "…", light = "…" }` tables; `diagram` accepts shared lists or mode
tables of lists. See [colors](colors.md) for examples and defaults.
Use `font = false` in `[theme]` to disable theme font loading, or `[theme.font]`
for individual font choices. A palette may be one `[theme.palette]` table or
multiple `[[theme.palette]]` entries with media queries and toggles. Color schemes
must be provided by the selected theme. DeltaDocs includes the families and
standalone schemes listed in [themes](../themes/index.md). Select a named palette
with `theme.palette.scheme`; there is no separate palette `variant` setting.

## Basic and full exports

```sh
uv run deltadocs export config basic
uv run deltadocs export config full
```

Basic exports project details and appearance settings. Full exports the shared
settings plus build paths, assets, branding, locale, and all validation flags.
It also includes commented examples of optional engine capabilities and plugin
integrations. Optional integrations stay disabled until configured. Repeated
plugin instances and list-style extension configuration are supported as well
as grouped inline tables.

All options supported by the pinned core engine version can be passed through;
DeltaDocs does not add implementations of plugins or options absent from that
engine. See the [compatibility reference](../reference/index.md) for engine requirements
and integration limits. The full export shows their placement in DeltaDocs.

## Defaults and overrides

Use DeltaDocs commands to load the customized structure:

```sh
uv run deltadocs serve
uv run deltadocs build --strict
uv run deltadocs build --config-file other.toml --strict
```

The loader merges packaged defaults with your settings. Nested tables merge;
explicit scalars and lists replace their defaults. For example,
`nav.features = []` disables default navigation features, and `footer.note = []`
hides default footer notes. Setting `theme.font = false` disables theme font
loading. Unknown plugin/extension options and custom `extra` values are preserved
and passed to the pinned engine.

```toml
[project]
name = "My documentation"
url = "https://example.com/docs/"

[repo]
url = "https://github.com/example/project"
position = "header"

[theme]
name = "deltadocs"
mode = "translucent"

[theme.palette]
scheme = "gruvbox"
primary = "dark-blue"
accent = "dark-green"
diagram = ["dark-blue", "dark-green"]
diagram_mode = "strict"

[theme.font]
text = "JetBrains Mono"
code = "JetBrains Mono"
diagram = "JetBrains Mono"
```

The defaults supply navigation, footer, validation, Markdown extensions, and
plugins not shown here. Set `defaults = false` under `[project]` to use only your
explicit settings plus the core engine's native defaults. This is the default for
migrated/imported native sites and prevents unrelated DeltaDocs features from
being enabled. Required native settings still need to be supplied.

Full exports contain optional settings as comments, so they do not enable every
plugin. Uncomment the relevant entries in their matching section, preserving
TOML's rule that a table is declared only once. Extension names with dots must
remain quoted:

```toml
[markdown_extensions]
"pymdownx.keys" = {}
"pymdownx.tabbed" = { alternate_style = true }

[plugins]
search = {}
```

See the [setup guide](setup.md) for all six wizard steps, config discovery,
keyboard controls, default choices, and overwrite behavior. Navigation and footer
settings are managed in the file; setup preserves them. For further examples,
see [colors and diagrams](colors.md), [fonts](fonts.md),
[footer settings](utils.md), and [navigation](features.md#navigation-and-search).

## Migrate an existing configuration

```sh
uv run deltadocs migrate existing.toml
uv run deltadocs build --strict
```

The migration command writes `deltadocs.toml` beside the source. It preserves the source
file and asks before replacing an existing output. Noninteractive runs refuse
to replace existing files. An alternate filename is available with
`--output converted.toml`; keep it in the source directory so relative paths to
Markdown, assets, overrides, and extension files keep their meaning. Build that
file with `deltadocs build --config-file converted.toml`.

Conversion preserves the original theme, plugin options, and list/table forms.
It changes the configuration layout, not the chosen site design. It does not
copy source Markdown or assets. TOML comments and original formatting are not
retained in the generated file. The migration command accepts native TOML; YAML
configuration should first be migrated to native TOML.

Converted files include:

```toml
[project]
name = "Existing project"
defaults = false
```

This preserves native engine defaults for omitted settings instead of adding
DeltaDocs' plugins, fonts, palette, footer credits, or navigation features.
Remove this flag or set it to `true` to opt into DeltaDocs defaults. Set
`name = "deltadocs"` under `[theme]` when adopting the DeltaDocs theme; adjust
its palette to a supported scheme at the same time.

Use DeltaDocs build/serve for the new layout. Older nested TOML settings are
still accepted by the loader, but the migration command always emits short sections.
