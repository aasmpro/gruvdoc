---
icon: lucide/sliders-horizontal
---

# Playground

Choose a scheme and adjust its colors and typography to preview the docs. Your choices stay
in this browser as you explore other pages. Use the header’s light/dark toggle
to check both appearances, or reset to restore the site defaults.

<div class="deltadocs-preview-colors deltadocs-playground" data-theme-playground></div>

## Appearance

Choose translucent or opaque surfaces. Adjust background and foreground color
strength from 0 to 100%. These overrides apply to both light and dark modes.

<div class="deltadocs-preview-colors deltadocs-playground" data-playground-settings="appearance"></div>

## Borders

Set the width, color, and corner radius for site surfaces with
`theme.style.border`. Leave the color at site default to follow the site's border color.

<div class="deltadocs-preview-colors deltadocs-playground" data-playground-settings="borders"></div>

## Code colors

Choose a separate syntax color scheme with `theme.palette.code`, or choose
`inherit` to follow the page scheme.

<div class="deltadocs-preview-colors deltadocs-playground" data-playground-settings="code"></div>

## Typography

Text and code fonts update the docs using `theme.font.text` and
`theme.font.code`. The listed fonts are loaded by this docs site.

<div class="deltadocs-preview-colors deltadocs-playground" data-playground-settings="typography"></div>

## Diagrams

Choose the shared diagram font with `theme.font.diagram`, colors with
`theme.palette.diagram`, and the color mode with `theme.palette.diagram_mode`.
Toggle any number of color buttons, then choose **Apply diagram colors** to
reload the preview. Choose **Inherit primary and accent** to clear the selection.
Font and color mode changes reload the page immediately. Your choices also apply
to the [diagram examples](../authoring/components/diagrams.md).

<div class="deltadocs-preview-colors deltadocs-playground" data-playground-settings="diagrams"></div>

## Icons

Choose a supported `theme.icon_set` value to change the docs’ interface icons
immediately. Your selection stays active while browsing.

<div class="deltadocs-preview-colors deltadocs-playground" data-playground-settings="icons"></div>

## Live examples

Check your choices on common documentation components. Switch the header's
light/dark toggle to compare appearances.

[Primary button](#live-examples){ .md-button .md-button--primary }
[Outline button](#live-examples){ .md-button .md-button--outline }

!!! note "A note"
    Colors, fonts, and borders update as you adjust the controls above.

!!! warning "A warning"
    Check that text remains readable at your chosen tint levels.

=== "Python"

    ```python
    def greet(name: str) -> str:
        # A small syntax highlighting sample
        return f"Hello, {name}!"

    print(greet("DeltaDocs"))
    ```

=== "TOML"

    ```toml
    [theme.palette]
    scheme = "gruvbox"
    colored_bg_tint = 15
    ```

| Component | What to check |
| --- | --- |
| Text and links | Readability against the background |
| Surfaces | Tint strength and border appearance |
| Code | Syntax colors in both display modes |

```mermaid
flowchart LR
    A[Choose a scheme] --> B[Adjust the theme]
    B --> C[Copy TOML]
```

## Use your settings

Copy these settings into the matching sections of your `deltadocs.toml`.
The code includes every playground option, including inherited site defaults.
Colors and tint values reflect the current light or dark appearance.
Diagram choices apply after a page reload. Reset everything to clear all
playground choices, including the scheme, fonts, diagrams, and icons.

<div class="deltadocs-playground-export">
  <div class="highlight"><pre><code class="language-toml" tabindex="0" aria-label="Theme configuration TOML" data-playground-toml></code></pre></div>
  <button type="button" class="md-button" data-playground-reset-all>Reset everything</button>
</div>
