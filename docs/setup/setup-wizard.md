---
icon: lucide/wand-2
---

# Setup wizard

Install DeltaDocs in your uv-managed project and run the wizard from its root:

```sh
uv add deltadocs
uv run deltadocs setup
```

Setup writes `deltadocs.toml`. Accept a displayed default with Enter, or change
it before continuing. Nothing is written until the final confirmations.
The wizard summarizes your settings and planned files. Choose **Preview generated
configuration?** to inspect the complete TOML before saving.

## Existing configurations

Setup checks the current directory in this order:

1. `deltadocs.toml`
2. `zensical.toml`
3. `mkdocs.yml`
4. `mkdocs.yaml`

It reports the selected source and uses its values as prompt defaults. Other
source files stay untouched. Invalid settings or unsupported YAML tags in the
selected file produce an error; setup does not silently select another file.

Existing settings outside the wizard are preserved in both config modes,
including navigation, footer notes, social links, plugins, assets, and diagram
overrides. Imported native configurations keep their theme and
`defaults = false`, which preserves native engine defaults. See
[configuration inheritance](configs.md#defaults-and-overrides).

MkDocs imports support `INHERIT`, `!ENV`, and `!!python/name:` callback names.
Inheritance and environment values are resolved when importing; Python objects
are not imported during setup. Callback names remain strings for the engine to
resolve at build time. Other custom tags or nested null values that cannot be
represented in TOML require an explicit value before importing.

## Wizard steps

### 1. Project

Choose **Config file mode**:

| Mode | Written configuration |
| --- | --- |
| Basic | Common settings and your setup choices; other values come from packaged defaults. |
| Full | Explicit default settings plus commented examples of optional engine settings and integrations. |

Both modes ask the same setup questions. Existing settings are preserved in
either mode, so a basic imported config can contain additional sections.
For native imports with `defaults = false`, Full mainly adds the commented
reference examples; it does not enable DeltaDocs defaults.

Then enter the project name, site URL, author, and description. The name defaults
to `DeltaDocs` for a new project; the other fields are optional. A supplied URL
must be an absolute HTTP/HTTPS URL.

### 2. Repository

Set the repository name, URL, and link position (`header` or `footer`). These
are written under `[repo]`. Leave the URL blank if the site has no repository.

Setup does not ask for `edit_uri`. The engine default applies unless an existing
config explicitly supplies one; existing values are preserved.

### 3. Theme

Choose a **Default display mode**: `auto` (system preference, the default),
`dark`, or `light`. A saved visitor choice takes precedence.

Choose **Allow display mode switching?** (enabled by default) to show the
header toggle. Disabling it hides the toggle and ignores saved visitor choices.

Choose the surface appearance under `[theme]`:

- `translucent` keeps translucent theme surfaces and is the default.
- `opaque` blends those surfaces with the page background.

Choose an **Icon set**: `lucide` (the default), `material`, `fontawesome`,
`octicons`, `tabler`, `hugeicons`, `phosphor`, or `remix`. Setup saves the choice
as `[theme].icon_set` and prefills an existing selection. Individual icon
overrides are preserved. See [icon sets](../authoring/components/icons-and-emojis.md#default-icon-set).

The wizard preserves an imported theme name. To adopt DeltaDocs after importing
another theme, change `[theme].name` and select a supported palette in the config.

### 4. Palette

Choose one of the 55 bundled schemes, then primary and accent colors. Gruvbox
is the default; named palettes such as `catppuccin-mocha` and `catppuccin-latte`
appear together in columns by theme family, with no separate variant questions.
Use arrow keys to move between schemes and Enter to choose. Long family rows
wrap to fit the terminal width. See
[themes](../themes/index.md) for all identifiers. Imported scheme names and
colors remain selectable. Existing palette arrays
have a **Keep existing palette list** option selected by default; keeping it
preserves the entries and skips individual color edits.

Primary and accent colors use a grid with no column headers. Each hue row contains
its dark shade, base color, and light shade, for example `dark-blue`, `blue`,
and `light-blue`. Neutral scales are numbered `0` through
`6`. Swatches preview the selected scheme's native colors. Use arrow keys to
move and Enter to select. Global black and white are available for both primary
and accent colors, and for diagrams.

Diagram colors use the same grid with multiple selection:

- Arrow keys move the cursor; **Space** toggles a color.
- **Enter** confirms a nonempty selection, preserving selection order.
- **inherit** uses the primary/accent colors and is the default.
- **custom** opens a text prompt for comma-separated names or hex values, such as
  `dark-blue, green, #8ec07c`. Existing custom values are prefilled.

`inherit` and `custom` are exclusive: choosing either clears individual color
selections, and choosing a color clears those options. Ctrl-C or Escape cancels
the color picker.

Choose a diagram palette mode:

| Mode | Behavior |
| --- | --- |
| `palette` | Selected colors first, then remaining palette colors; the default. |
| `strict` | Use only the selected colors. |
| `shades` | Selected colors plus lighter and darker variants. |

These choices are written as `diagram` and `diagram_mode` under
`[theme.palette]`. See the [color reference](../themes/colors.md#diagram-configuration)
for configuration examples.

Generated DeltaDocs configurations write supported palette values as explicit
dark/light pairs. A shared wizard choice initially applies to both modes; edit
either value independently afterward:

```toml
[theme.palette]
scheme = { dark = "gruvbox", light = "gruvbox" }
primary = { dark = "blue", light = "dark-blue" }
accent = { dark = "green", light = "dark-green" }
diagram = { dark = "inherit", light = "inherit" }
```

Existing mode-specific values are preserved. Native theme configurations retain
their original palette format.

### 5. Fonts

Choose text, code, and diagram fonts separately. All three default to JetBrains
Mono. Presets, discovered custom names, and a **Custom Google Font** option are
available. Imported `font = false` offers a keep-disabled choice first.

The choices are stored under `[theme.font]`. Diagram text inherits the site's
text size; setup does not assign a diagram font size. The default privacy plugin
serves downloaded fonts locally after the first uncached build.

### 6. AI integration

The official DeltaDocs skill helps coding agents configure, write, review and
maintain documentation. Installation defaults to Yes. Select supported agents;
existing project agent directories supply selection defaults, otherwise Codex
is selected. Setup shows intended skill paths before writing. Decline to skip
this optional integration. No network or Node.js is needed.

Existing managed edits and unmanaged skills are preserved. An installation
failure is reported separately after documentation setup; the config and pages
remain available. See [AI installation](agent-skill.md).

### 7. Workflow and save

Installing the GitHub Pages workflow defaults to **Yes**. Decline to omit it.
Setup copies `.github/workflows/deltadocs.yml`; it does not deploy the site or
change repository settings. Follow the [publishing guide](../usage/publishing.md)
for the site URL, repository settings, and deployment checks.

Setup summarizes the project, URLs, theme, palette, and fonts, then shows which
files will be created or preserved. An optional preview shows the exact generated
`deltadocs.toml`, including preserved settings and Full mode reference examples.
Replacing an existing
`deltadocs.toml` or workflow requires a separate confirmation, defaulting to No.
The final write confirmation defaults to Yes. Cancellation before writing leaves
files untouched.

A starter `index.md` is created only if missing, under the configured `docs_dir`
(`docs/` for a new project). Existing Markdown is never replaced.

## Preview and build

```sh
uv run deltadocs serve
uv run deltadocs build --strict
```

Use DeltaDocs commands for the customized config layout. Direct core engine commands
do not translate its short sections or apply DeltaDocs defaults.

Navigation, footer notes/social links, admonitions, and per-diagram overrides are
edited directly in [the configuration file](configs.md). They have no setup
step. To export a config without the wizard or migrate a native TOML file, see
[exports](configs.md#basic-and-full-exports) and
[migration](migration.md).

## Non-interactive setup

```sh
uv run deltadocs setup --non-interactive --name "Project docs" --site-url https://example.com/docs/
uv run deltadocs setup --non-interactive --agents codex,claude-code --workflow
uv run deltadocs setup --non-interactive --no-skill
```

No questions are asked. Basic mode, inherited defaults, a missing homepage and
optional skill installation are the defaults. Use `--mode full` for explicit
settings. The agent list defaults to detected project agents or Codex.
`--workflow` creates only a missing workflow. No deployment occurs.

An existing deltadocs.toml and Markdown pages remain byte-for-byte unchanged.
Explicit name/URL values that differ from an existing config fail; edit that
file directly. Existing supported native/MkDocs configs can be imported without
changing the source. Repeat runs preserve existing files. Optional skill failures
produce a warning while documentation setup succeeds; a separate skill install
command provides a required nonzero failure status.
