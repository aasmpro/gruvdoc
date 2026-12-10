---
icon: lucide/arrow-right-left
---

# Migration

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

Use DeltaDocs build/serve for the converted layout. Native Zensical TOML settings
are also accepted by the loader; the migration command emits short sections.


For YAML import and configuration discovery, see [setup](setup-wizard.md#existing-configurations).

See [configuration compatibility](compatibility.md) for the complete native-to-DeltaDocs
setting map and supported native layouts.
