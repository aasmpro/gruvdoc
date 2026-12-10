---
icon: lucide/history
---

# Changelog

## v2.3.0

### Added

- update documents and logo ([074aa88b](https://github.com/aasmpro/deltadocs/commit/074aa88bba58f53885fa58a8a05141921c19199e))

- release script ([c2670c8b](https://github.com/aasmpro/deltadocs/commit/c2670c8be097917c65aa16837ca7a1fde75a3d02))


### Fixed

- release script checks ([55f08db0](https://github.com/aasmpro/deltadocs/commit/55f08db0ffdae234b0c90ae983cc49fdff3b2019))

- release scirpt messages ([f7422c29](https://github.com/aasmpro/deltadocs/commit/f7422c29df9eb84bcf3acd0bc30920ebee8b1173))

## v2.2.1

### Added

- `theme.mode = "auto" | "dark" | "light"` for the initial display mode, with
  `auto` following system preference by default. `theme.switchable = false` hides
  the light/dark toggle and ignores saved visitor choices; switching defaults to enabled.

- Mode-specific site schemes with
  `theme.palette.scheme = { dark = "catppuccin-mocha", light = "catppuccin-latte" }`.
  Both keys are required; a single scheme name still applies to both modes.
- Mode-aware palette tint settings: `colored_bg_tint`, `colored_fg_tint`,
  `diagram_colored_bg_tint`, and `diagram_colored_fg_tint`. Diagram overrides
  inherit their general setting when omitted; base text and page colors stay unchanged.
- `theme.style.border` for site border size, optional color, and radius, plus
  `theme.style.diagram_border` with field-by-field inheritance and per-type overrides.
- One versioned, self-contained DeltaDocs Agent Skill with workflow references
  and reusable documentation templates, included in Python distributions.
- Offline project-local skill install, update, status, removal and export commands;
  verified agent discovery paths, relative aliases and a copy fallback.
- Managed-file hashes, conflict reporting, modification protection, dry runs,
  JSON results and staged update rollback.
- An optional setup wizard integration and deterministic non-interactive setup
  that preserves existing configuration and pages.
- Supported skills CLI discovery configuration, AI integration documentation,
  lifecycle/security tests and evaluation scenarios.
- `deltadocs --version` for package-version discovery.

### Changed

- Surface transparency moves from `theme.mode` to `theme.surface_mode`, retaining
  `"translucent"` (default) and `"opaque"`.

- Tint settings live under `theme.palette`. The earlier development names
  `background_tint`, `colors_tint`, `color_tint`, `diagram_background_tint`, and
  `diagram_color_tint` are replaced by the final colored-background/foreground names.
- Shared diagram borders move from `theme.diagrams.border` to
  `theme.style.diagram_border`; the older location remains a compatibility fallback.
  Omitted border colors follow active text. Explicit `color = "foreground"` is rejected.
- Borders apply to colored surfaces, tab content panels, and data-table grids.
  The header uses only a bottom border and square corners.
- Tab content has side and bottom borders, clipped bottom corners, flush code,
  and side spacing for other content. Nested fenced code has no border or radius.
- Data tables have rounded outer borders and single-width internal separators;
  code line-number tables retain their separate layout.
- Selected text keeps its foreground color. Admonition icons and collapse arrows
  match title text. Diagram comments and notes use active text color in italics.
- Setup groups related color schemes in keyboard-selectable columns by family,
  wrapping long families to fit the terminal width.
- The setup wizard has seven steps, including optional AI integration.
- Default LLM output now includes `llms-full.txt` through the pinned engine's
  existing `full_output` option, alongside `llms.txt` when output is enabled.

### Fixed

- Theme switches refresh Mermaid diagrams in place instead of reloading the
  page, preventing the page flash and preserving scroll position. Existing
  diagrams stay visible until their replacements are ready, and rapid switches
  discard outdated renders.
- Independent raw palette colors prevent background and foreground tint percentages
  from being applied twice. Playground palettes inherit the configured tints.
- Tooltip, code, footer, navigation, and form-control radius coverage now reaches
  their visible surfaces. Tab code remains within the panel without side padding.
- Invalid legacy resolved border colors no longer suppress entire border rules.
  Git commits, pie slices, mindmap roots, and Venn outlines honor diagram borders
  instead of retaining hard-coded or suppressed widths.
