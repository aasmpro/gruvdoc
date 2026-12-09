---
icon: lucide/scan-eye
---

# Palette sources

All 55 schemes were checked individually against the pinned source files linked
below. Native dark and light neutral colors are kept exact; missing numbered
levels are interpolated between native anchors, using only the selected
palette. No scheme borrows a different named palette’s light colors.

## What native means

A dark UI theme can include both dark backgrounds and pale text colors.
Both belong to its native palette. We use those colors for its dark and
light scales, regardless of whether its author also supplies a light UI theme.
The two neutral scales stay unchanged when switching display mode.

Each scale has seven levels. Native anchors keep their exact source RGB
values. When a scale supplies fewer than seven distinct anchors, only the
missing levels are interpolated and marked **generated** in its palette table.
If a source has more than seven eligible neutrals, seven native anchors
are selected across the range. Source-defined HSL and HSV expressions are
evaluated to RGB; they are source colors, not invented replacement ramps.

## Scheme-by-scheme results

| Scheme | Native dark anchors | Native light anchors | Generated levels | Pinned sources |
| --- | --- | --- | --- | --- |
| [gruvbox](../themes/gruvbox.md#gruvbox) | 7 | 7 | 0 | [Source 1](https://raw.githubusercontent.com/morhetz/gruvbox/ef8864bb42bf244f0295d1c5a403b27e3d139695/colors/gruvbox.vim) |
| [catppuccin-mocha](../themes/catppuccin.md#catppuccin-mocha) | 6 | 6 | 2 | [Source 1](https://raw.githubusercontent.com/catppuccin/palette/07d02aa110ef9eb7e7427afca5c73ba9cf7f8ebd/palette.json) |
| [catppuccin-macchiato](../themes/catppuccin.md#catppuccin-macchiato) | 6 | 6 | 2 | [Source 1](https://raw.githubusercontent.com/catppuccin/palette/07d02aa110ef9eb7e7427afca5c73ba9cf7f8ebd/palette.json) |
| [catppuccin-frappe](../themes/catppuccin.md#catppuccin-frappe) | 6 | 6 | 2 | [Source 1](https://raw.githubusercontent.com/catppuccin/palette/07d02aa110ef9eb7e7427afca5c73ba9cf7f8ebd/palette.json) |
| [catppuccin-latte](../themes/catppuccin.md#catppuccin-latte) | 6 | 6 | 2 | [Source 1](https://raw.githubusercontent.com/catppuccin/palette/07d02aa110ef9eb7e7427afca5c73ba9cf7f8ebd/palette.json) |
| [tokyo-night](../themes/tokyo-night.md#tokyo-night) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/lua/tokyonight/colors/night.lua) · [Source 2](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/lua/tokyonight/colors/storm.lua) |
| [tokyo-night-storm](../themes/tokyo-night.md#tokyo-night-storm) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/lua/tokyonight/colors/storm.lua) |
| [tokyo-night-moon](../themes/tokyo-night.md#tokyo-night-moon) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/lua/tokyonight/colors/moon.lua) |
| [tokyo-night-day](../themes/tokyo-night.md#tokyo-night-day) | 3 | 4 | 7 | [Source 1](https://raw.githubusercontent.com/folke/tokyonight.nvim/d8e9ca64c0b8e574051f14bf1486ecd12b81de89/extras/vim/colors/tokyonight-day.vim) |
| [dracula](../themes/dracula.md#dracula) | 7 | 2 | 5 | [Source 1](https://raw.githubusercontent.com/dracula/vim/c689958744a93851b870e17ede7e9cbd28bc7cf8/autoload/dracula.vim) |
| [nord-dark](../themes/nord.md#nord-dark) | 4 | 3 | 7 | [Source 1](https://raw.githubusercontent.com/nordtheme/nord/1cef71605416a222e57225b544540ce0fcec18d4/src/nord.scss) |
| [nord-light](../themes/nord.md#nord-light) | 4 | 3 | 7 | [Source 1](https://raw.githubusercontent.com/nordtheme/nord/1cef71605416a222e57225b544540ce0fcec18d4/src/nord.scss) |
| [one-dark](../themes/one-dark.md#one-dark) | 2 | 2 | 10 | [Source 1](https://raw.githubusercontent.com/atom/one-dark-syntax/9c96f4454362267ac45322063e193ccf9d2debb1/styles/colors.less) |
| [one-light](../themes/one-dark.md#one-light) | 2 | 2 | 10 | [Source 1](https://raw.githubusercontent.com/atom/one-light-syntax/d84579027410c576086dfca14d934c4bd74b0438/styles/colors.less) |
| [monokai](../themes/monokai.md#monokai) | 7 | 5 | 2 | [Source 1](https://raw.githubusercontent.com/microsoft/vscode/adcc50d216ccd36156049fa025a1b4ed0b2d0bba/extensions/theme-monokai/themes/monokai-color-theme.json) |
| [solarized-dark](../themes/solarized.md#solarized-dark) | 4 | 4 | 6 | [Source 1](https://raw.githubusercontent.com/altercation/solarized/62f656a02f93c5190a8753159e34b385588d5ff3/vim-colors-solarized/colors/solarized.vim) |
| [solarized-light](../themes/solarized.md#solarized-light) | 4 | 4 | 6 | [Source 1](https://raw.githubusercontent.com/altercation/solarized/62f656a02f93c5190a8753159e34b385588d5ff3/vim-colors-solarized/colors/solarized.vim) |
| [rose-pine-main](../themes/rose-pine.md#rose-pine-main) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/rose-pine/neovim/ff483051a47e27d84bdef47703538df1ed9f4a47/lua/rose-pine/palette.lua) |
| [rose-pine-moon](../themes/rose-pine.md#rose-pine-moon) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/rose-pine/neovim/ff483051a47e27d84bdef47703538df1ed9f4a47/lua/rose-pine/palette.lua) |
| [rose-pine-dawn](../themes/rose-pine.md#rose-pine-dawn) | 3 | 7 | 4 | [Source 1](https://raw.githubusercontent.com/rose-pine/neovim/ff483051a47e27d84bdef47703538df1ed9f4a47/lua/rose-pine/palette.lua) |
| [everforest-medium](../themes/everforest.md#everforest-medium) | 7 | 6 | 1 | [Source 1](https://raw.githubusercontent.com/sainnhe/everforest/85a86eb62409e3ec88713bff3d1b9d7374e112e4/autoload/everforest.vim) |
| [everforest-hard](../themes/everforest.md#everforest-hard) | 7 | 6 | 1 | [Source 1](https://raw.githubusercontent.com/sainnhe/everforest/85a86eb62409e3ec88713bff3d1b9d7374e112e4/autoload/everforest.vim) |
| [everforest-soft](../themes/everforest.md#everforest-soft) | 7 | 6 | 1 | [Source 1](https://raw.githubusercontent.com/sainnhe/everforest/85a86eb62409e3ec88713bff3d1b9d7374e112e4/autoload/everforest.vim) |
| [ayu-dark](../themes/ayu.md#ayu-dark) | 5 | 3 | 6 | [Source 1](https://raw.githubusercontent.com/ayu-theme/ayu-vim/01faacb4cb76e8cf72ad9858c581d80876260ab3/colors/ayu.vim) |
| [ayu-mirage](../themes/ayu.md#ayu-mirage) | 5 | 3 | 6 | [Source 1](https://raw.githubusercontent.com/ayu-theme/ayu-vim/01faacb4cb76e8cf72ad9858c581d80876260ab3/colors/ayu.vim) |
| [ayu-light](../themes/ayu.md#ayu-light) | 3 | 5 | 6 | [Source 1](https://raw.githubusercontent.com/ayu-theme/ayu-vim/01faacb4cb76e8cf72ad9858c581d80876260ab3/colors/ayu.vim) |
| [kanagawa-wave](../themes/kanagawa.md#kanagawa-wave) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/rebelot/kanagawa.nvim/bb85e4bfc8d89b0e62c8fa53ccdd13d12e2f77b3/lua/kanagawa/colors.lua) |
| [kanagawa-dragon](../themes/kanagawa.md#kanagawa-dragon) | 7 | 4 | 3 | [Source 1](https://raw.githubusercontent.com/rebelot/kanagawa.nvim/bb85e4bfc8d89b0e62c8fa53ccdd13d12e2f77b3/lua/kanagawa/colors.lua) |
| [kanagawa-lotus](../themes/kanagawa.md#kanagawa-lotus) | 4 | 7 | 3 | [Source 1](https://raw.githubusercontent.com/rebelot/kanagawa.nvim/bb85e4bfc8d89b0e62c8fa53ccdd13d12e2f77b3/lua/kanagawa/colors.lua) |
| [github-dark](../themes/github.md#github-dark) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/projekt0n/github-nvim-theme/c106c9472154d6b2c74b74565616b877ae8ed31d/lua/github-theme/palette/primitives/dark.lua) |
| [github-light](../themes/github.md#github-light) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/projekt0n/github-nvim-theme/c106c9472154d6b2c74b74565616b877ae8ed31d/lua/github-theme/palette/primitives/light.lua) |
| [github-dimmed](../themes/github.md#github-dimmed) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/projekt0n/github-nvim-theme/c106c9472154d6b2c74b74565616b877ae8ed31d/lua/github-theme/palette/primitives/dark_dimmed.lua) |
| [material](../themes/material-theme.md#material) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/marko-cerovac/material.nvim/92f7366a9315cd386bc4fa4d716fde375dda210f/lua/material/colors/init.lua) |
| [material-darker](../themes/material-theme.md#material-darker) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/marko-cerovac/material.nvim/92f7366a9315cd386bc4fa4d716fde375dda210f/lua/material/colors/init.lua) |
| [material-palenight](../themes/material-theme.md#material-palenight) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/marko-cerovac/material.nvim/92f7366a9315cd386bc4fa4d716fde375dda210f/lua/material/colors/init.lua) |
| [material-lighter](../themes/material-theme.md#material-lighter) | 3 | 7 | 4 | [Source 1](https://raw.githubusercontent.com/marko-cerovac/material.nvim/92f7366a9315cd386bc4fa4d716fde375dda210f/lua/material/colors/init.lua) |
| [material-ocean](../themes/material-theme.md#material-ocean) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/marko-cerovac/material.nvim/92f7366a9315cd386bc4fa4d716fde375dda210f/lua/material/colors/init.lua) |
| [palenight](../themes/palenight.md#palenight) | 7 | 3 | 4 | [Source 1](https://raw.githubusercontent.com/marko-cerovac/material.nvim/92f7366a9315cd386bc4fa4d716fde375dda210f/lua/material/colors/init.lua) |
| [horizon-dark](../themes/horizon.md#horizon-dark) | 7 | 2 | 5 | [Source 1](https://raw.githubusercontent.com/jolaleye/horizon-theme-vscode/5ae91b6d49bf291e0a34c0a1cb277d9738aadd90/src/dark/globals.json) |
| [horizon-light](../themes/horizon.md#horizon-light) | 4 | 5 | 5 | [Source 1](https://raw.githubusercontent.com/jolaleye/horizon-theme-vscode/5ae91b6d49bf291e0a34c0a1cb277d9738aadd90/src/bright/globals.json) |
| [tomorrow-night](../themes/tomorrow.md#tomorrow-night) | 3 | 2 | 9 | [Source 1](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow-Night.vim) |
| [tomorrow-night-eighties](../themes/tomorrow.md#tomorrow-night-eighties) | 3 | 2 | 9 | [Source 1](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow-Night-Eighties.vim) |
| [tomorrow-light](../themes/tomorrow.md#tomorrow-light) | 3 | 2 | 9 | [Source 1](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow.vim) |
| [tomorrow-night-blue](../themes/tomorrow.md#tomorrow-night-blue) | 3 | 2 | 9 | [Source 1](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow-Night-Blue.vim) |
| [tomorrow-night-bright](../themes/tomorrow.md#tomorrow-night-bright) | 3 | 2 | 9 | [Source 1](https://raw.githubusercontent.com/chriskempson/tomorrow-theme/ccf6666d888198d341b26b3a99d0bc96500ad503/vim/colors/Tomorrow-Night-Bright.vim) |
| [nightfox](../themes/nightfox.md#nightfox) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/nightfox.lua) |
| [duskfox](../themes/nightfox.md#duskfox) | 5 | 4 | 5 | [Source 1](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/duskfox.lua) |
| [nordfox](../themes/nightfox.md#nordfox) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/nordfox.lua) |
| [terafox](../themes/nightfox.md#terafox) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/terafox.lua) |
| [carbonfox](../themes/nightfox.md#carbonfox) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/carbonfox.lua) |
| [dayfox](../themes/nightfox.md#dayfox) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/dayfox.lua) |
| [dawnfox](../themes/nightfox.md#dawnfox) | 5 | 5 | 4 | [Source 1](https://raw.githubusercontent.com/EdenEast/nightfox.nvim/4dacd3f0185a2227bdf3b6c0975a8f0bf87cac9a/lua/nightfox/palette/dawnfox.lua) |
| [doom-one](../themes/doom-one.md#doom-one) | 7 | 7 | 0 | [Source 1](https://raw.githubusercontent.com/doomemacs/themes/0177f6cb960f347dc354f83780e8328a2c03f5a5/themes/doom-one-theme.el) · [Source 2](https://raw.githubusercontent.com/doomemacs/themes/0177f6cb960f347dc354f83780e8328a2c03f5a5/themes/doom-one-light-theme.el) |
| [synthwave-84](../themes/synthwave-84.md#synthwave-84) | 4 | 2 | 8 | [Source 1](https://raw.githubusercontent.com/robb0wen/synthwave-vscode/ecfa2fe1279f7233663fa3f98a96e6756000567b/themes/synthwave-color-theme.json) |
| [night-owl](../themes/night-owl.md#night-owl) | 7 | 7 | 0 | [Source 1](https://raw.githubusercontent.com/sdras/night-owl-vscode-theme/cc291eba7976b20d7c66bde6883c27b902196b07/themes/Night%20Owl-color-theme.json) · [Source 2](https://raw.githubusercontent.com/sdras/night-owl-vscode-theme/cc291eba7976b20d7c66bde6883c27b902196b07/themes/Night%20Owl-Light-color-theme.json) |

## Mapping details

- **gruvbox**: Native Gruvbox dark and light background ramps; every level is source-defined.
- **catppuccin-mocha**: All twelve official non-accent neutral colors; darkest and lightest halves form the two scales.
- **catppuccin-macchiato**: All twelve official non-accent neutral colors; darkest and lightest halves form the two scales.
- **catppuccin-frappe**: All twelve official non-accent neutral colors; darkest and lightest halves form the two scales.
- **catppuccin-latte**: All twelve official non-accent neutral colors; darkest and lightest halves form the two scales.
- **tokyo-night**: Explicit upstream background, foreground, gutter and comment roles; accents are excluded from neutral scales.
- **tokyo-night-storm**: Explicit upstream background, foreground, gutter and comment roles; accents are excluded from neutral scales.
- **tokyo-night-moon**: Explicit upstream background, foreground, gutter and comment roles; accents are excluded from neutral scales.
- **tokyo-night-day**: Explicit upstream background, foreground, gutter and comment roles; accents are excluded from neutral scales.
- **dracula**: Native background ladder, selection and comment; native foreground and ANSI bright white form light anchors.
- **nord-dark**: Official Polar Night (nord0–3) and Snow Storm (nord4–6); Frost colors are accents, not neutrals.
- **nord-light**: Official Polar Night (nord0–3) and Snow Storm (nord4–6); Frost colors are accents, not neutrals.
- **one-dark**: Official HSL monochrome constants evaluated to sRGB; source-native values, not DeltaDocs ramps.
- **one-light**: Official HSL monochrome constants evaluated to sRGB; source-native values, not DeltaDocs ramps.
- **monokai**: Native Monokai editor/chrome background and foreground roles from the Microsoft port of the original Monokai palette.
- **solarized-dark**: Original Solarized base03/base02/base01/base00 and base0/base1/base2/base3 neutrals; all eight source colors are preserved.
- **solarized-light**: Original Solarized base03/base02/base01/base00 and base0/base1/base2/base3 neutrals; all eight source colors are preserved.
- **rose-pine-main**: Official base, surface, overlay, highlight, text, subtle and muted colors.
- **rose-pine-moon**: Official base, surface, overlay, highlight, text, subtle and muted colors.
- **rose-pine-dawn**: Official base, surface, overlay, highlight, text, subtle and muted colors.
- **everforest-medium**: Official seven background roles for the selected contrast in dark and light mode; foreground and gray roles retained for text.
- **everforest-hard**: Official seven background roles for the selected contrast in dark and light mode; foreground and gray roles retained for text.
- **everforest-soft**: Official seven background roles for the selected contrast in dark and light mode; foreground and gray roles retained for text.
- **ayu-dark**: Native Ayu Vim per-style background, panel, guide, line, selection, text, idle text and comment colors; no cross-style substitution.
- **ayu-mirage**: Native Ayu Vim per-style background, panel, guide, line, selection, text, idle text and comment colors; no cross-style substitution.
- **ayu-light**: Native Ayu Vim per-style background, panel, guide, line, selection, text, idle text and comment colors; no cross-style substitution.
- **kanagawa-wave**: Native Sumi Ink/Fuji, Dragon Black/White/Gray, or Lotus Ink/White neutral roles, without colored accent slots.
- **kanagawa-dragon**: Native Sumi Ink/Fuji, Dragon Black/White/Gray, or Lotus Ink/White neutral roles, without colored accent slots.
- **kanagawa-lotus**: Native Sumi Ink/Fuji, Dragon Black/White/Gray, or Lotus Ink/White neutral roles, without colored accent slots.
- **github-dark**: All ten official GitHub gray primitives, split into darkest and lightest halves. Dimmed uses its own primitive set.
- **github-light**: All ten official GitHub gray primitives, split into darkest and lightest halves. Dimmed uses its own primitive set.
- **github-dimmed**: All ten official GitHub gray primitives, split into darkest and lightest halves. Dimmed uses its own primitive set.
- **material**: Native Material oceanic editor roles and shared neutral endpoints. No neutral values are borrowed from other styles.
- **material-darker**: Native Material darker editor roles and shared neutral endpoints. No neutral values are borrowed from other styles.
- **material-palenight**: Native Material palenight editor roles and shared neutral endpoints. No neutral values are borrowed from other styles.
- **material-lighter**: Native Material lighter editor roles and shared neutral endpoints. No neutral values are borrowed from other styles.
- **material-ocean**: Native Material deep ocean editor roles and shared neutral endpoints. No neutral values are borrowed from other styles.
- **palenight**: Native Material palenight editor roles and shared neutral endpoints. No neutral values are borrowed from other styles.
- **horizon-dark**: Native Horizon UI shadow, border, surface, accent-neutral, darkText and lightText roles, plus syntax gray/black, from the selected style’s own globals.
- **horizon-light**: Native Horizon UI shadow, border, surface, accent-neutral, darkText and lightText roles, plus syntax gray/black, from the selected style’s own globals.
- **tomorrow-night**: Native Tomorrow background, current line, selection, comment and foreground from the exact selected style.
- **tomorrow-night-eighties**: Native Tomorrow background, current line, selection, comment and foreground from the exact selected style.
- **tomorrow-light**: Native Tomorrow background, current line, selection, comment and foreground from the exact selected style.
- **tomorrow-night-blue**: Native Tomorrow background, current line, selection, comment and foreground from the exact selected style.
- **tomorrow-night-bright**: Native Tomorrow background, current line, selection, comment and foreground from the exact selected style.
- **nightfox**: All native Nightfox bg0–4 and fg0–3 roles, plus palette white. Carbonfox evaluates upstream HSV brighten and RGB blend formulas.
- **duskfox**: All native Nightfox bg0–4 and fg0–3 roles, plus palette white. Carbonfox evaluates upstream HSV brighten and RGB blend formulas.
- **nordfox**: All native Nightfox bg0–4 and fg0–3 roles, plus palette white. Carbonfox evaluates upstream HSV brighten and RGB blend formulas.
- **terafox**: All native Nightfox bg0–4 and fg0–3 roles, plus palette white. Carbonfox evaluates upstream HSV brighten and RGB blend formulas.
- **carbonfox**: All native Nightfox bg0–4 and fg0–3 roles, plus palette white. Carbonfox evaluates upstream HSV brighten and RGB blend formulas.
- **dayfox**: All native Nightfox bg0–4 and fg0–3 roles, plus palette white. Carbonfox evaluates upstream HSV brighten and RGB blend formulas.
- **dawnfox**: All native Nightfox bg0–4 and fg0–3 roles, plus palette white. Carbonfox evaluates upstream HSV brighten and RGB blend formulas.
- **doom-one**: Native Doom base0–8 and fg/bg/alternate roles in both modes; ordered by luminance.
- **synthwave-84**: Exact native editor/chrome neutral roles. Parsing is confined to the top-level colors object; syntax foreground tokens cannot overwrite editor colors.
- **night-owl**: Exact native editor/chrome neutral roles. Parsing is confined to the top-level colors object; syntax foreground tokens cannot overwrite editor colors.

## Corrections from the audit

- Material Ocean uses Deep Ocean’s own surfaces and text colors, including `#090b10`, `#0f111a`, `#a6accd`, and `#eeffff`. The default Material neutrals are no longer mixed into it.
- Catppuccin uses its twelve non-accent neutral colors. Rosewater and lavender no longer occupy neutral slots.
- Nord uses Polar Night and Snow Storm neutrals; Frost accent colors are excluded.
- Tokyo Night, GitHub Dimmed, and Tomorrow Blue/Bright use their own style-specific source colors.
- Material Lighter is no longer silently attached as Palenight’s light palette.
- SynthWave and Night Owl read the source editor colors without allowing nested syntax tokens to overwrite them.

## Reproduce the checks

```sh
uv run python scripts/audit_palette_sources.py
uv run python scripts/audit_palette_sources.py --online
uv run python scripts/generate_theme_palettes.py --check
```

The offline audit checks native anchors and base colors against 39 pinned
source snapshots, verifies snapshot hashes, and confirms that the resolver
preserves every selected native neutral anchor. The online check also
compares the snapshots with their pinned upstream URLs.
