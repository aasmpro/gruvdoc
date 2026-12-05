# Fonts

GruvDoc uses [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) for text and code, with eight weights from `100` to `800` in normal and italic styles.

The font files are in `docs/assets/fonts/JBM/`, and their `@font-face` declarations are in `docs/assets/stylesheets/fonts.css`.

GruvDoc tries Google-hosted JetBrains Mono files first. Each `@font-face` lists the bundled WOFF2 and TTF files as fallback sources, so the browser only downloads a local file if the preceding sources fail. This works without JavaScript. `font-display: swap` keeps text visible while fonts load. Remove `assets/stylesheets/fonts.css` from `extra_css` to use system fonts. The `font: false` setting under `theme` disables Material's separate Google Fonts requests; GruvDoc's Google-hosted sources are defined in `fonts.css`.
