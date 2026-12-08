# Project themes

Inspect existing branding, audience and overrides first. Establish readable type,
content width, hierarchy, spacing and semantic colors before decoration. Choose
a [bundled palette](palettes.md) and native font/icon settings before writing CSS.
Keep effects, gradients, shadows and animation proportional to a reader's task.

`theme.mode = "opaque"|"translucent"` controls surface transparency, not light
or dark display. Use palette mode tables or media/toggle entries for colors.
Default text/code/diagram fonts are JetBrains Mono. `theme.font = false` disables
font loading; custom families may be downloaded by privacy at build time.
Use a project logo/favicon under docs assets and explicit icon paths when needed.

Add a small stylesheet under docs/assets/ and reference it with
`[project].extra_css = ["assets/custom.css"]`. Reuse `--color-*`,
`--md-primary-fg-color`, `--md-accent-fg-color`, `--md-default-bg-color` and
`--md-default-fg-color` after inspecting shipped styles. Variables follow palette
and display mode. Avoid hardcoded colors that break one mode or syntax contrast.

For template changes use `[theme].custom_dir = "overrides"` (config-relative).
Override only changed templates and extend the installed base where appropriate.
`deltadocs export theme overrides` copies the whole theme to a new directory for
inspection; full copies require manual comparison after upgrades. Never patch
site/ output or an installed Python package for a project-specific design.
Do not add another theme engine.

Scripts in extra_javascript must handle instant navigation as well as initial
load. Preserve search/nav/toggle behavior and keyboard semantics. Validate
representative components using [accessibility](accessibility.md), compare mobile
and desktop layouts, and inspect both modes before calling a theme complete.
