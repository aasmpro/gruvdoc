# Markdown and components

Defaults enable the extensions listed in installed resources/defaults.toml.
With project.defaults=false, enable the extensions actually needed. TOML names
with dots must be quoted. Use components only when they help readers; inspect
rendered behavior because extension configuration can be forwarded without execution.

| Component | Minimal syntax / requirement | Use and common mistakes |
| --- | --- | --- |
| Headings/links | `## Install`, `[Usage](usage.md#example)` | Use ordered heading levels and relative source paths; avoid ambiguous link labels. |
| Code fences | Triple backticks followed by `python`, `sh`, etc. | Label language, verify runnable examples; do not include unexplained shell prompts. |
| Highlight/inline code | `python linenums="1" hl_lines="2"` on fence; inline `#!python len(x)` | highlight + inlinehilite + superfences; line references can drift. |
| Admonitions | `!!! note "Title"` then four-space-indented body | admonition; reserve warnings for actionable risk, do not hide required steps. |
| Details | `??? note "More"` / `???+ note "Open"` and indented body | pymdownx.details; keep essential content visible. |
| Tabs | `=== "Python"` then blank line and four-space-indented content | pymdownx.tabbed alternate_style; meaningful labels, no gratuitous tabs. |
| Tables | Header, separator row, data rows | Engine table support; keep headers descriptive, escape pipe characters. Sort controls are added by DeltaDocs. |
| Task lists | `- [ ] Pending` and `- [x] Done` | pymdownx.tasklist; state must be understandable without color. |
| Footnotes | `Text[^1]` and `[^1]: Detail` | footnotes; define every reference and check reading order. |
| Icons/emoji | `:lucide-book-open:` / `:material-check:` | Configured emoji index/generator; label semantic icons, extra sets may download. |
| Definition lists | Term followed by newline and `: Definition` | def_list; use for terms, not nested procedures. |
| Keyboard keys | `++ctrl+enter++` | pymdownx.keys; specify platform differences when relevant. |
| Abbreviations | `*[API]: Application programming interface` | abbr; expand important abbreviations in prose too. |
| Attributes | `[Label](usage.md){ .md-button }` | attr_list; retain meaningful link text and keyboard focus. |
| Formatting | `==marked==`, `~~removed~~`, `^^inserted^^`, `~sub~`, `^super^` | mark/tilde/caret; do not communicate meaning by appearance alone. |
| Markdown in HTML | `<div markdown="1">` and blank lines around body | md_in_html; preserve semantics and heading hierarchy. |
| Frontmatter | YAML between `---` lines at top | Page metadata is parsed; verify each metadata field in the theme/engine. |
| Snippets | `--8<-- "path/to/file"` | pymdownx.snippets; inspect included file contents and paths; never include secrets. |

## Admonition and tabs

```markdown
!!! note "Before you start"
    Install the project's declared dependencies.

=== "Python"

    Use the Python client.

=== "CLI"

    Use the command line.
```

## Component appearance

`theme.style.border` controls site borders; diagram_border inherits per field.
Tabs have joined label/content borders with no content top border. Code blocks
inside tabs (including filenames/gutters) have no border or radius and stay
flush; non-code content has side spacing. Data tables have an outer border,
single internal separators, and rounded outer cell corners. Their sorting
controls remain keyboard-accessible. Code line-number tables are excluded.
Admonition color selects the background hue, while icons and collapse arrows
match title text. Selection keeps the original text color.

## Code annotations

With the shipped theme, `.annotate` and `.select` enable per-block controls.
Give selectable blocks stable IDs so shared line ranges survive block reordering:

````markdown
``` { .python .annotate .select #greeting linenums="1" }
print("Hello")  # (1)
```

1. Prints a greeting.
````

## Mermaid

Use a mermaid fence; SuperFences' configured mermaid custom fence and the theme
provide rendering. Add a prose equivalent for accessibility. Diagrams require
reader access to the runtime origin, currently unpkg. Keep node labels concise.

````markdown
```mermaid
graph LR
    A[Source] --> B[Build]
```
````

For wide diagrams an optional `.deltadocs-diagram-scroll` HTML wrapper can use
`tabindex="0"` and `markdown="1"`; test keyboard scrolling and focus visibility.
See [palettes](palettes.md) for mode-aware diagram colors.

## Images, cards and buttons

Use `![Meaningful description](assets/example.png)`; use empty alt only for
pure decoration. Attribute lists can add loading="lazy". Figures can provide
captions. Avoid claiming an image-lightbox plugin works without engine evidence.
Cards use `<div class="grid cards" markdown>` containing Markdown list items;
keep each card's link meaningful. Buttons use `.md-button` and optionally
`.md-button--primary` on links; do not turn navigation links into fake form controls.

## Math and optional features

Math is not enabled by default. Configure `"pymdownx.arithmatex" = { generic = true }`
and MathJax or KaTeX initialization in extra_javascript, including instant
navigation handling. A tags index also needs explicit configuration; the
striphtml default removes ordinary comment markers. Do not add a renderer or
extension just to decorate a page. Verify optional syntax and assets in the
installed version and run a strict build plus a rendered preview.
