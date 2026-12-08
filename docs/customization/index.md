# Customization

Choose an [included theme](../themes/index.md), then customize its
[colors and diagrams](../docs/colors.md), [fonts](../docs/fonts.md),
[footer](../docs/utils.md), [icon set](../demo/icons-emojis.md#default-icon-set),
or [admonitions](../demo/admonitions.md).
These settings do not require copying the theme.

For changes beyond those settings, add assets or override templates below.

## Choose a scheme

```toml
[theme.palette]
scheme = "catppuccin-mocha"
```

Select a standalone identifier from [themes](../themes/index.md). Each named
palette is a scheme; no palette `variant` field is needed. Omit primary and
accent to use its defaults, or override them with shared color names such as
`blue` and `light-purple`. The light/dark toggle keeps the chosen scheme.

## Add CSS and JavaScript

Paths are relative to the documentation directory. Create the files before adding them to the config:

```toml
[project]
extra_css = ["assets/custom.css"]
extra_javascript = ["assets/custom.js"]
```

Use the palette's `--color-*` variables and documented `color-*` / `bg-color-*` classes. Scripts that attach page controls must also handle instant navigation, rather than running only on the first page load.

## Override templates

```toml
[theme]
custom_dir = "overrides"
```

This path is relative to the config. Put only your changed templates there. The installed package continues supplying other templates and assets. Packaged overrides include the header, navigation, search, logo, footer, copyright, admonition styling, and surface mode.

Run `uv run deltadocs export theme overrides` to inspect or maintain a full copy in a new directory. An exported copy does not receive package updates automatically. Compare it with the package after upgrades. Keep icon files under `.icons/` in your override directory and refer to them without the `.svg` suffix.

