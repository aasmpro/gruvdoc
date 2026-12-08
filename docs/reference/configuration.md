# Configuration

<span id="configuration-and-migration"></span>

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
Explicit `[theme.icon]` paths override it; see [Icons and emoji](../components/icons-emojis.md#default-icon-set).
Palette `primary`, `accent`, `background`, and `text` accept shared colors or
`{ dark = "…", light = "…" }` tables; `diagram` accepts shared lists or mode
tables of lists. See [colors](../guides/customization/colors.md) for examples and defaults.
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
engine. See the [compatibility reference](compatibility.md) for engine requirements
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

See the [setup guide](setup.md) for all seven wizard steps, config discovery,
keyboard controls, default choices, and overwrite behavior. Navigation and footer
settings are managed in the file; setup preserves them. For further examples,
see [colors and diagrams](../guides/customization/colors.md), [fonts](fonts.md),
[footer settings](../guides/customization/footer.md), and [navigation](../get-started/features.md#navigation-and-search).

## Migrate an existing configuration

See the [migration guide](../guides/migration.md).

## Configuration and agent skills

The bundled skill reads installed defaults/options rather than defining a
separate configuration engine. See [AI capabilities](../ai/capabilities.md).
Skill settings are CLI installation choices, not new deltadocs.toml tables.
No `config schema` or `config validate` command is included in this release.

Inherited `llmstxt` defaults now set `full_output = "llms-full.txt"` in addition
to the existing index output. A site URL is required for enabled output. To
configure it explicitly, use the existing plugin options:

```toml
[plugins.llmstxt]
full_output = "llms-full.txt"
sections = { Pages = ["*.md", "**/*.md"] }
```

Inspect generated production files for correct titles, URLs and exclusions.
