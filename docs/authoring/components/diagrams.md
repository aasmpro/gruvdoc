---
icon: lucide/workflow
---

# Diagrams

DeltaDocs renders Mermaid diagrams from fenced Markdown code blocks. Each example has a tab named after its diagram and a Code tab with its copyable source. Scroll wide diagrams horizontally on narrow screens.  [Mermaid documentation](https://mermaid.js.org/)

## Diagram configuration

Choose shared diagram colors under the theme palette:

```toml
[theme.palette]
scheme = "gruvbox"
primary = "dark-green"
accent = "dark-green"
diagram = "inherit"
# or
# diagram = { dark = ["blue", "light-green", "aqua"], light = ["dark-blue", "dark-green", "dark-yellow"] }
diagram_mode = "palette"
```

`diagram = "inherit"` (the default) starts with primary and accent colors.
Alternatively, use an explicit list such as `diagram = ["dark-blue", "dark-green"]`.
Lists accept all supported palette names and hex colors (`#RGB` or `#RRGGBB`).

- `palette` (default): use configured colors first, then remaining palette colors.
- `strict`: cycle only through configured colors.
- `shades`: use configured colors and their 20% lighter and darker variants.

With inheritance, strict and shades modes use the inherited primary/accent pair.
Duplicate colors are removed. A custom list must contain at least one color.
Use DeltaDocs build/serve to apply these settings.

Set shared borders under `theme.style`:

```toml
[theme.style]
border = { size = "0", radius = "0.2rem" }
# diagram_border = { size = "0.5px" }
```

`theme.style.diagram_border` inherits omitted size/color/radius fields from
`theme.style.border`. Per-type border overrides take precedence. See
[site borders](../../themes/customization.md#set-site-borders).

The shared font is `diagram` under `[theme.font]`. Diagram text inherits
the site text size by default. Per-diagram font overrides remain supported.

## Diagram settings

Set diagram defaults in `deltadocs.toml`. These settings apply through the shared
adapter to all exported DeltaDocs themes:

```toml
[theme.style]
border = { size = "0", radius = "0.2rem" }
# diagram_border = { size = "0.5px" }

[theme.diagrams]
font = { family = "JetBrains Mono, monospace", size = 16 }
```

All settings are optional. Without them, diagrams inherit the theme font and
primary/accent colors. Fill strength follows `diagram_colored_bg_tint`, then
`colored_bg_tint`, with the existing diagram defaults when both are omitted
(usually 15%). Border fields inherit `theme.style.border`, whose default size
is `"0"`. The canvas stays transparent. Titles remain centered above the SVG at
section-heading size.

| Setting | Behavior |
| --- | --- |
| `palette.colors` | Ordered list of [theme palette names](../../themes/colors.md), such as `dark-blue`, `green`, or `light-orange`, and hex colors (`#RGB` or `#RRGGBB`). Duplicates are removed. |
| `palette.strict` | With `false`, remaining theme colors follow the list. With `true`, only listed colors and permitted generated shades are used, cycling when needed. A strict palette needs at least one color. |
| `palette.shades` | With a strict palette, `true` adds 20% lighter variants and then 20% darker variants of the configured colors. Defaults to `false`; ignored when strict mode is off. |
| `theme.style.diagram_border.size` | Non-negative CSS length string, such as `"0"`, `"0.5px"`, or `"0.025rem"`. Inherits the site border size, default `"0"`. |
| `theme.style.diagram_border.color` | Theme palette name, hex color, `"primary"`, `"accent"`, `"background"`, or omit it to follow the active text color. Diagram overrides inherit the global border color when omitted. |
| `theme.style.diagram_border.radius` | Corner radius for rectangular main elements, such as `"0.2rem"`, `"4px"`, or `"0"`. Inherits the site radius, default `"0.2rem"`. |
| `font.family` | CSS font-family string. The font must already be loaded by the site or installed on the reader's system. Omit to inherit the theme font. |
| `font.size` | Positive number in pixels. Omit to inherit the site body size. |

The first palette color supplies primary fills and the second supplies accent
fills; with one configured color, both use it. For example,
`palette = { colors = ["#444"], strict = true, shades = true }` cycles through
`#444444`, `#696969`, and `#363636` without adding unrelated theme colors.

Border settings affect main elements such as nodes, actors, fields, and data
shapes. Connection lines, axes, section boundaries, and title panels keep their
own styling. Swimlane sections retain dashed boundaries. Git commits, pie
slices, and mindmap roots use the configured diagram border rather than fixed
widths. Packet bit numbers remain 13px.

### Diagram tints and comment text

Set `diagram_colored_bg_tint` and `diagram_colored_fg_tint` under
`[theme.palette]` to override diagram fills and foreground accents independently.
Each accepts a percentage or a complete dark/light table. Omitted values
inherit `colored_bg_tint` and `colored_fg_tint`; an explicit `0` is an override.
See [tint settings](../../themes/colors.md#background-and-foreground-tints).

Diagram labels retain the active text color. Comments, notes, and Wardley
annotations use the same text color in italics. Their fills follow diagram
background tint. When border color is omitted throughout the inheritance
chain, shape outlines follow the active text color unchanged. An explicit
border color follows diagram foreground tint. Native `themeVariables` remain
explicit overrides.

### Override a diagram type

Add a table named exactly after the Mermaid keyword used in the code:

```toml
[theme.diagrams.flowchart]
border = { size = "0.5px", color = "dark-blue" }

[theme.diagrams.sequenceDiagram]
font = "Roboto Mono"

[theme.diagrams.stateDiagram-v2]
palette = ["#444"]
palette_mode = "shades"
```

Per-type `palette` accepts a nonempty color list, `"inherit"`, or a dark/light
mode table. `palette_mode` accepts `palette`, `strict`, or `shades`.

Each table accepts `palette`, `palette_mode`, `border`, `font`, `themeVariables`, and `options`. Use a color list for `palette` and a font-family name string for per-type `font`.
Unspecified fields inherit global settings; a supplied `palette.colors` list
replaces the global list. The flowchart example therefore inherits the global
font, palette, and border radius.

Keywords are exact: `graph` and `flowchart` have separate overrides, as do
`stateDiagram` and `stateDiagram-v2`. Use `swimlane-beta` for code starting with
that keyword. Front matter and leading Mermaid comments are skipped when finding
the keyword. These overrides apply to every diagram of that type on the site.

### Native Mermaid settings

Use `themeVariables` for explicit native theme values and `options` for Mermaid
initialization settings:

```toml
[theme.diagrams.themeVariables]
actorBkg = "#282828"
lineColor = "#a89984"

[theme.diagrams.options.sequence]
actorMargin = 60

[theme.diagrams.sequenceDiagram.themeVariables]
actorBkg = "#333333"
```

The palette supplies defaults; explicit native settings take precedence.
Global and per-type settings merge first, then values are applied in this order:

1. Generated theme and palette defaults.
2. Explicit `themeVariables`.
3. Explicit `options.themeVariables`.

Other `options` fields override generated initialization defaults. Native color
variables take hex colors, rather than DeltaDocs palette names. Options use
Mermaid's configuration keys, such as `sequence`; per-type DeltaDocs tables use
source keywords, such as `sequenceDiagram`.

See the [Mermaid theming guide](https://mermaid.js.org/config/theming.html) for
native variable names. See [diagram configuration](#diagram-configuration)
for shared palette settings.

## Examples

??? info "standard shapes guide"

    === "Standard shapes guide"

        <div class="deltadocs-diagram-scroll" role="region" aria-label="Standard shapes guide preview" tabindex="0" markdown>

        ``` mermaid
        ---
        config:
          layout: grid
          grid:
            columnGap: 40
            rowGap: 40
          flowchart:
            useMaxWidth: false
        ---
        flowchart TB
          shape_bang@{ shape: bang, label: "Bang<br/>bang", row: 1, column: 1 }
          shape_browser@{ shape: browser, label: "Browser<br/>browser", row: 1, column: 2 }
          shape_bucket@{ shape: bucket, label: "Bucket<br/>bucket", row: 1, column: 3 }
          shape_notch_rect@{ shape: notch-rect, label: "Card<br/>notch-rect", row: 2, column: 1 }
          shape_cloud@{ shape: cloud, label: "Cloud<br/>cloud", row: 2, column: 2 }
          shape_hourglass@{ shape: hourglass, label: "Collate<br/>hourglass", row: 2, column: 3 }
          shape_bolt@{ shape: bolt, label: "Communication link<br/>bolt", row: 3, column: 1 }
          shape_brace@{ shape: brace, label: "Comment left<br/>brace", row: 3, column: 2 }
          shape_brace_r@{ shape: brace-r, label: "Comment right<br/>brace-r", row: 3, column: 3 }
          shape_braces@{ shape: braces, label: "Comment both sides<br/>braces", row: 4, column: 1 }
          shape_console@{ shape: console, label: "Console<br/>console", row: 4, column: 2 }
          shape_lean_r@{ shape: lean-r, label: "Input / output<br/>lean-r", row: 4, column: 3 }
          shape_lean_l@{ shape: lean-l, label: "Output / input<br/>lean-l", row: 5, column: 1 }
          shape_datastore@{ shape: datastore, label: "Data Store<br/>datastore", row: 5, column: 2 }
          shape_cyl@{ shape: cyl, label: "Database<br/>cyl", row: 5, column: 3 }
          shape_diam@{ shape: diam, label: "Decision<br/>diam", row: 6, column: 1 }
          shape_delay@{ shape: delay, label: "Delay<br/>delay", row: 6, column: 2 }
          shape_h_cyl@{ shape: h-cyl, label: "Direct access storage<br/>h-cyl", row: 6, column: 3 }
          shape_lin_cyl@{ shape: lin-cyl, label: "Disk storage<br/>lin-cyl", row: 7, column: 1 }
          shape_curv_trap@{ shape: curv-trap, label: "Display<br/>curv-trap", row: 7, column: 2 }
          shape_div_rect@{ shape: div-rect, label: "Divided process<br/>div-rect", row: 7, column: 3 }
          shape_doc@{ shape: doc, label: "Document<br/>doc", row: 8, column: 1 }
          shape_rounded@{ shape: rounded, label: "Event<br/>rounded", row: 8, column: 2 }
          shape_tri@{ shape: tri, label: "Extract<br/>tri", row: 8, column: 3 }
          shape_folder@{ shape: folder, label: "Folder<br/>folder", row: 9, column: 1 }
          shape_fork@{ shape: fork, label: "Fork / join<br/>fork", row: 9, column: 2 }
          shape_win_pane@{ shape: win-pane, label: "Internal storage<br/>win-pane", row: 9, column: 3 }
          shape_f_circ@{ shape: f-circ, label: "Junction<br/>f-circ", row: 10, column: 1 }
          shape_lin_doc@{ shape: lin-doc, label: "Lined document<br/>lin-doc", row: 10, column: 2 }
          shape_lin_rect@{ shape: lin-rect, label: "Lined process<br/>lin-rect", row: 10, column: 3 }
          shape_notch_pent@{ shape: notch-pent, label: "Loop limit<br/>notch-pent", row: 11, column: 1 }
          shape_flip_tri@{ shape: flip-tri, label: "Manual file<br/>flip-tri", row: 11, column: 2 }
          shape_sl_rect@{ shape: sl-rect, label: "Manual input<br/>sl-rect", row: 11, column: 3 }
          shape_trap_t@{ shape: trap-t, label: "Manual operation<br/>trap-t", row: 12, column: 1 }
          shape_docs@{ shape: docs, label: "Multiple documents<br/>docs", row: 12, column: 2 }
          shape_st_rect@{ shape: st-rect, label: "Multiple processes<br/>st-rect", row: 12, column: 3 }
          shape_odd@{ shape: odd, label: "Odd<br/>odd", row: 13, column: 1 }
          shape_flag@{ shape: flag, label: "Paper tape<br/>flag", row: 13, column: 2 }
          shape_person@{ shape: person, label: "Person<br/>person", row: 13, column: 3 }
          shape_hex@{ shape: hex, label: "Prepare<br/>hex", row: 14, column: 1 }
          shape_trap_b@{ shape: trap-b, label: "Priority action<br/>trap-b", row: 14, column: 2 }
          shape_rect@{ shape: rect, label: "Process<br/>rect", row: 14, column: 3 }
          shape_circle@{ shape: circle, label: "Circle<br/>circle", row: 15, column: 1 }
          shape_sm_circ@{ shape: sm-circ, label: "Small circle<br/>sm-circ", row: 15, column: 2 }
          shape_dbl_circ@{ shape: dbl-circ, label: "Double circle<br/>dbl-circ", row: 15, column: 3 }
          shape_fr_circ@{ shape: fr-circ, label: "Stop<br/>fr-circ", row: 16, column: 1 }
          shape_bow_rect@{ shape: bow-rect, label: "Stored data<br/>bow-rect", row: 16, column: 2 }
          shape_fr_rect@{ shape: fr-rect, label: "Subprocess<br/>fr-rect", row: 16, column: 3 }
          shape_cross_circ@{ shape: cross-circ, label: "Summary<br/>cross-circ", row: 17, column: 1 }
          shape_tag_doc@{ shape: tag-doc, label: "Tagged document<br/>tag-doc", row: 17, column: 2 }
          shape_tag_rect@{ shape: tag-rect, label: "Tagged process<br/>tag-rect", row: 17, column: 3 }
          shape_stadium@{ shape: stadium, label: "Terminal<br/>stadium", row: 18, column: 1 }
          shape_text@{ shape: text, label: "Text block<br/>text", row: 18, column: 2 }
          icon_none@{ icon: "deltadocs:triangle", label: "Icon: none", h: 48, row: 18, column: 3 }
          icon_square@{ icon: "deltadocs:triangle", form: "square", label: "Icon: square", h: 48, row: 19, column: 1 }
          icon_circle@{ icon: "deltadocs:triangle", form: "circle", label: "Icon: circle", h: 48, row: 19, column: 2 }
          icon_rounded@{ icon: "deltadocs:triangle", form: "rounded", label: "Icon: rounded", h: 48, row: 19, column: 3 }
          image_node@{ img: "../../../assets/images/favicon.svg", label: "Image", w: 48, h: 48, constraint: "on", row: 20, column: 1 }
          class shape_brace,shape_brace_r,shape_braces deltadocs-comment
        ```

        </div>

    === "Code"

        ```` markdown
        ``` mermaid
        ---
        config:
          layout: grid
          grid:
            columnGap: 40
            rowGap: 40
          flowchart:
            useMaxWidth: false
        ---
        flowchart TB
          shape_bang@{ shape: bang, label: "Bang<br/>bang", row: 1, column: 1 }
          shape_browser@{ shape: browser, label: "Browser<br/>browser", row: 1, column: 2 }
          shape_bucket@{ shape: bucket, label: "Bucket<br/>bucket", row: 1, column: 3 }
          shape_notch_rect@{ shape: notch-rect, label: "Card<br/>notch-rect", row: 2, column: 1 }
          shape_cloud@{ shape: cloud, label: "Cloud<br/>cloud", row: 2, column: 2 }
          shape_hourglass@{ shape: hourglass, label: "Collate<br/>hourglass", row: 2, column: 3 }
          shape_bolt@{ shape: bolt, label: "Communication link<br/>bolt", row: 3, column: 1 }
          shape_brace@{ shape: brace, label: "Comment left<br/>brace", row: 3, column: 2 }
          shape_brace_r@{ shape: brace-r, label: "Comment right<br/>brace-r", row: 3, column: 3 }
          shape_braces@{ shape: braces, label: "Comment both sides<br/>braces", row: 4, column: 1 }
          shape_console@{ shape: console, label: "Console<br/>console", row: 4, column: 2 }
          shape_lean_r@{ shape: lean-r, label: "Input / output<br/>lean-r", row: 4, column: 3 }
          shape_lean_l@{ shape: lean-l, label: "Output / input<br/>lean-l", row: 5, column: 1 }
          shape_datastore@{ shape: datastore, label: "Data Store<br/>datastore", row: 5, column: 2 }
          shape_cyl@{ shape: cyl, label: "Database<br/>cyl", row: 5, column: 3 }
          shape_diam@{ shape: diam, label: "Decision<br/>diam", row: 6, column: 1 }
          shape_delay@{ shape: delay, label: "Delay<br/>delay", row: 6, column: 2 }
          shape_h_cyl@{ shape: h-cyl, label: "Direct access storage<br/>h-cyl", row: 6, column: 3 }
          shape_lin_cyl@{ shape: lin-cyl, label: "Disk storage<br/>lin-cyl", row: 7, column: 1 }
          shape_curv_trap@{ shape: curv-trap, label: "Display<br/>curv-trap", row: 7, column: 2 }
          shape_div_rect@{ shape: div-rect, label: "Divided process<br/>div-rect", row: 7, column: 3 }
          shape_doc@{ shape: doc, label: "Document<br/>doc", row: 8, column: 1 }
          shape_rounded@{ shape: rounded, label: "Event<br/>rounded", row: 8, column: 2 }
          shape_tri@{ shape: tri, label: "Extract<br/>tri", row: 8, column: 3 }
          shape_folder@{ shape: folder, label: "Folder<br/>folder", row: 9, column: 1 }
          shape_fork@{ shape: fork, label: "Fork / join<br/>fork", row: 9, column: 2 }
          shape_win_pane@{ shape: win-pane, label: "Internal storage<br/>win-pane", row: 9, column: 3 }
          shape_f_circ@{ shape: f-circ, label: "Junction<br/>f-circ", row: 10, column: 1 }
          shape_lin_doc@{ shape: lin-doc, label: "Lined document<br/>lin-doc", row: 10, column: 2 }
          shape_lin_rect@{ shape: lin-rect, label: "Lined process<br/>lin-rect", row: 10, column: 3 }
          shape_notch_pent@{ shape: notch-pent, label: "Loop limit<br/>notch-pent", row: 11, column: 1 }
          shape_flip_tri@{ shape: flip-tri, label: "Manual file<br/>flip-tri", row: 11, column: 2 }
          shape_sl_rect@{ shape: sl-rect, label: "Manual input<br/>sl-rect", row: 11, column: 3 }
          shape_trap_t@{ shape: trap-t, label: "Manual operation<br/>trap-t", row: 12, column: 1 }
          shape_docs@{ shape: docs, label: "Multiple documents<br/>docs", row: 12, column: 2 }
          shape_st_rect@{ shape: st-rect, label: "Multiple processes<br/>st-rect", row: 12, column: 3 }
          shape_odd@{ shape: odd, label: "Odd<br/>odd", row: 13, column: 1 }
          shape_flag@{ shape: flag, label: "Paper tape<br/>flag", row: 13, column: 2 }
          shape_person@{ shape: person, label: "Person<br/>person", row: 13, column: 3 }
          shape_hex@{ shape: hex, label: "Prepare<br/>hex", row: 14, column: 1 }
          shape_trap_b@{ shape: trap-b, label: "Priority action<br/>trap-b", row: 14, column: 2 }
          shape_rect@{ shape: rect, label: "Process<br/>rect", row: 14, column: 3 }
          shape_circle@{ shape: circle, label: "Circle<br/>circle", row: 15, column: 1 }
          shape_sm_circ@{ shape: sm-circ, label: "Small circle<br/>sm-circ", row: 15, column: 2 }
          shape_dbl_circ@{ shape: dbl-circ, label: "Double circle<br/>dbl-circ", row: 15, column: 3 }
          shape_fr_circ@{ shape: fr-circ, label: "Stop<br/>fr-circ", row: 16, column: 1 }
          shape_bow_rect@{ shape: bow-rect, label: "Stored data<br/>bow-rect", row: 16, column: 2 }
          shape_fr_rect@{ shape: fr-rect, label: "Subprocess<br/>fr-rect", row: 16, column: 3 }
          shape_cross_circ@{ shape: cross-circ, label: "Summary<br/>cross-circ", row: 17, column: 1 }
          shape_tag_doc@{ shape: tag-doc, label: "Tagged document<br/>tag-doc", row: 17, column: 2 }
          shape_tag_rect@{ shape: tag-rect, label: "Tagged process<br/>tag-rect", row: 17, column: 3 }
          shape_stadium@{ shape: stadium, label: "Terminal<br/>stadium", row: 18, column: 1 }
          shape_text@{ shape: text, label: "Text block<br/>text", row: 18, column: 2 }
          icon_none@{ icon: "deltadocs:triangle", label: "Icon: none", h: 48, row: 18, column: 3 }
          icon_square@{ icon: "deltadocs:triangle", form: "square", label: "Icon: square", h: 48, row: 19, column: 1 }
          icon_circle@{ icon: "deltadocs:triangle", form: "circle", label: "Icon: circle", h: 48, row: 19, column: 2 }
          icon_rounded@{ icon: "deltadocs:triangle", form: "rounded", label: "Icon: rounded", h: 48, row: 19, column: 3 }
          image_node@{ img: "../../../assets/images/favicon.svg", label: "Image", w: 48, h: 48, constraint: "on", row: 20, column: 1 }
          class shape_brace,shape_brace_r,shape_braces deltadocs-comment
        ```
        ````

<div></div>

=== "Flowchart"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Flowchart preview" tabindex="0" markdown>

    ``` mermaid
    graph LR
      A[Start] --> B{Error?};
      B -->|Yes| C[Hmm...];
      C --> D[Debug];
      D --> B;
      B ---->|No| E[Yay!];
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    graph LR
      A[Start] --> B{Error?};
      B -->|Yes| C[Hmm...];
      C --> D[Debug];
      D --> B;
      B ---->|No| E[Yay!];
    ```
    ````

<div></div>

=== "Grid layout"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Grid layout preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      layout: grid
    ---
    flowchart TB
      Draft[Draft]@{ row: 1, column: 1 }
      Review[Review]@{ row: 1, column: 2 }
      Publish[Publish]@{ row: 2, column: 2 }
      Draft --> Review --> Publish
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      layout: grid
    ---
    flowchart TB
      Draft[Draft]@{ row: 1, column: 1 }
      Review[Review]@{ row: 1, column: 2 }
      Publish[Publish]@{ row: 2, column: 2 }
      Draft --> Review --> Publish
    ```
    ````

<div></div>

=== "Swimlanes diagram (Beta)"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Swimlanes diagram (Beta) preview" tabindex="0" markdown>

    ``` mermaid
    swimlane-beta LR
      subgraph Author
        Draft[Write guide]
        Revise[Revise draft]
      end
      subgraph Reviewer
        Review[Review guide]
        Approve[Approve]
      end
      Draft --> Review --> Revise --> Approve
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    swimlane-beta LR
      subgraph Author
        Draft[Write guide]
        Revise[Revise draft]
      end
      subgraph Reviewer
        Review[Review guide]
        Approve[Approve]
      end
      Draft --> Review --> Revise --> Approve
    ```
    ````

<div></div>

=== "Sequence diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Sequence diagram preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      sequence:
        width: 80
        height: 51
        wrapPadding: 30
        noteMargin: 30
    ---
    sequenceDiagram
      Alice->>John: Hello John, how are you?
      loop Healthcheck
          John->>John: Fight against hypochondria
      end
      Note right of John: Rational thoughts!
      John-->>Alice: Great!
      John->>Bob: How about you?
      Bob-->>John: Jolly good!
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      sequence:
        width: 80
        height: 51
        wrapPadding: 30
        noteMargin: 30
    ---
    sequenceDiagram
      Alice->>John: Hello John, how are you?
      loop Healthcheck
          John->>John: Fight against hypochondria
      end
      Note right of John: Rational thoughts!
      John-->>Alice: Great!
      John->>Bob: How about you?
      Bob-->>John: Jolly good!
    ```
    ````

<div></div>

=== "Class diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Class diagram preview" tabindex="0" markdown>

    ``` mermaid
    classDiagram
      Person <|-- Student
      Person <|-- Professor
      Person : +String name
      Person : +String phoneNumber
      Person : +String emailAddress
      Person: +purchaseParkingPass()
      Address "1" <-- "0..1" Person:lives at
      class Student{
        +int studentNumber
        +int averageMark
        +isEligibleToEnrol()
        +getSeminarsTaken()
      }
      class Professor{
        +int salary
      }
      class Address{
        +String street
        +String city
        +String state
        +int postalCode
        +String country
        -validate()
        +outputAsLabel()
      }
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    classDiagram
      Person <|-- Student
      Person <|-- Professor
      Person : +String name
      Person : +String phoneNumber
      Person : +String emailAddress
      Person: +purchaseParkingPass()
      Address "1" <-- "0..1" Person:lives at
      class Student{
        +int studentNumber
        +int averageMark
        +isEligibleToEnrol()
        +getSeminarsTaken()
      }
      class Professor{
        +int salary
      }
      class Address{
        +String street
        +String city
        +String state
        +int postalCode
        +String country
        -validate()
        +outputAsLabel()
      }
    ```
    ````

<div></div>

=== "State diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="State diagram preview" tabindex="0" markdown>

    ``` mermaid
    stateDiagram-v2
      state fork_state <<fork>>
        [*] --> fork_state
        fork_state --> State2
        fork_state --> State3

        state join_state <<join>>
        State2 --> join_state
        State3 --> join_state
        join_state --> State4
        State4 --> [*]
        note right of fork_state : fork_state
        note right of join_state : join_state
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    stateDiagram-v2
      state fork_state <<fork>>
        [*] --> fork_state
        fork_state --> State2
        fork_state --> State3

        state join_state <<join>>
        State2 --> join_state
        State3 --> join_state
        join_state --> State4
        State4 --> [*]
        note right of fork_state : fork_state
        note right of join_state : join_state
    ```
    ````

<div></div>

=== "Entity-relationship diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Entity-relationship diagram preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      er:
        diagramPadding: 10
        minEntityWidth: 0
    ---
    erDiagram
      CUSTOMER ||--o{ ORDER : places
      ORDER ||--|{ LINE-ITEM : contains
      CUSTOMER }|..|{ DELIVERY-ADDRESS : uses
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      er:
        diagramPadding: 10
        minEntityWidth: 0
    ---
    erDiagram
      CUSTOMER ||--o{ ORDER : places
      ORDER ||--|{ LINE-ITEM : contains
      CUSTOMER }|..|{ DELIVERY-ADDRESS : uses
    ```
    ````

<div></div>

=== "User journey"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="User journey preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      journey:
        taskMargin: 12
        diagramMarginX: 12
        leftMargin: 110
        width: 205
        height: 51
        taskFontSize: 16
        textPlacement: tspan
        useMaxWidth: false
    ---
    journey
        title First visit to the docs
        section Find a guide
            Search the docs: 4: Reader
            Open the guide: 5: Reader
        section Try an example
            Install<br>dependencies: 2: Reader
            Run the example: 5: Reader
            Check the output: 4: Editor
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      journey:
        taskMargin: 12
        diagramMarginX: 12
        leftMargin: 110
        width: 205
        height: 51
        taskFontSize: 16
        textPlacement: tspan
        useMaxWidth: false
    ---
    journey
        title First visit to the docs
        section Find a guide
            Search the docs: 4: Reader
            Open the guide: 5: Reader
        section Try an example
            Install<br>dependencies: 2: Reader
            Run the example: 5: Reader
            Check the output: 4: Editor
    ```
    ````

<div></div>

=== "Gantt chart"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Gantt chart preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      gantt:
        useWidth: 740
        fontSize: 15
        sectionFontSize: 15
        barHeight: 30
        barGap: 9
        leftPadding: 100
        useMaxWidth: false
    ---
    gantt
        title Documentation release schedule
        dateFormat YYYY-MM-DD
        axisFormat %b %d
        tickInterval 1day
        todayMarker off
        section Release
        Draft guide :draft, 2026-03-02, 2d
        Review changes :active, review, after draft, 2d
        Publish :milestone, after review, 0d
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      gantt:
        useWidth: 740
        fontSize: 15
        sectionFontSize: 15
        barHeight: 30
        barGap: 9
        leftPadding: 100
        useMaxWidth: false
    ---
    gantt
        title Documentation release schedule
        dateFormat YYYY-MM-DD
        axisFormat %b %d
        tickInterval 1day
        todayMarker off
        section Release
        Draft guide :draft, 2026-03-02, 2d
        Review changes :active, review, after draft, 2d
        Publish :milestone, after review, 0d
    ```
    ````

<div></div>

=== "Pie chart"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Pie chart preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      pie:
        legendPosition: bottom
        useMaxWidth: false
    ---
    pie showData
        title Documentation issues
        "Broken links" : 8
        "Outdated examples" : 5
        "Missing pages" : 3
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      pie:
        legendPosition: bottom
        useMaxWidth: false
    ---
    pie showData
        title Documentation issues
        "Broken links" : 8
        "Outdated examples" : 5
        "Missing pages" : 3
    ```
    ````

<div></div>

=== "Quadrant chart"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Quadrant chart preview" tabindex="0" markdown>

    ``` mermaid
    quadrantChart
      title Documentation priorities
      x-axis Low effort --> High effort
      y-axis Low impact --> High impact
      quadrant-1 Plan next
      quadrant-2 Quick wins
      quadrant-3 Later
      quadrant-4 Reconsider
      Fix links: [0.2, 0.7]
      New tutorial: [0.8, 0.9]
      Rename headings: [0.3, 0.2]
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    quadrantChart
      title Documentation priorities
      x-axis Low effort --> High effort
      y-axis Low impact --> High impact
      quadrant-1 Plan next
      quadrant-2 Quick wins
      quadrant-3 Later
      quadrant-4 Reconsider
      Fix links: [0.2, 0.7]
      New tutorial: [0.8, 0.9]
      Rename headings: [0.3, 0.2]
    ```
    ````

<div></div>

=== "Requirement diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Requirement diagram preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      requirement:
        useMaxWidth: false
    ---
    requirementDiagram
        requirement strict_build {
            id: 1
            text: "Pass strict build."
            risk: medium
            verifymethod: test
        }
        element ci_workflow {
            type: workflow
        }
        ci_workflow - satisfies -> strict_build
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      requirement:
        useMaxWidth: false
    ---
    requirementDiagram
        requirement strict_build {
            id: 1
            text: "Pass strict build."
            risk: medium
            verifymethod: test
        }
        element ci_workflow {
            type: workflow
        }
        ci_workflow - satisfies -> strict_build
    ```
    ````

<div></div>

=== "Use case diagram (Beta)"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Use case diagram (Beta) preview" tabindex="0" markdown>

    ``` mermaid
    usecase-beta
      direction LR
      actor Reader
      actor Author
      systemBoundary Documentation
        Browse("Read a guide")
        Search("Search the docs")
        Edit("Update a guide")
      end
      Reader --> Browse
      Reader --> Search
      Author --> Edit
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    usecase-beta
      direction LR
      actor Reader
      actor Author
      systemBoundary Documentation
        Browse("Read a guide")
        Search("Search the docs")
        Edit("Update a guide")
      end
      Reader --> Browse
      Reader --> Search
      Author --> Edit
    ```
    ````

<div></div>

=== "Git graph"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Git graph preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      gitGraph:
        rotateCommitLabel: false
        useMaxWidth: false
    ---
    gitGraph
        commit id: "Initial docs"
        branch docs
        checkout docs
        commit id: "Update guide"
        checkout main
        merge docs tag: "v1.1.0"
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      gitGraph:
        rotateCommitLabel: false
        useMaxWidth: false
    ---
    gitGraph
        commit id: "Initial docs"
        branch docs
        checkout docs
        commit id: "Update guide"
        checkout main
        merge docs tag: "v1.1.0"
    ```
    ````

<div></div>

=== "C4 diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="C4 diagram preview" tabindex="0" markdown>

    ``` mermaid
    C4Context
      title Documentation system
      Person(reader, "Reader", "Looks up a guide")
      System(docs, "Documentation", "Published guides and examples")
      System_Ext(repo, "Source repository", "Markdown and theme assets")
      Rel(reader, docs, "Reads")
      Rel(repo, docs, "Publishes")
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    C4Context
      title Documentation system
      Person(reader, "Reader", "Looks up a guide")
      System(docs, "Documentation", "Published guides and examples")
      System_Ext(repo, "Source repository", "Markdown and theme assets")
      Rel(reader, docs, "Reads")
      Rel(repo, docs, "Publishes")
    ```
    ````

<div></div>

=== "Mindmap"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Mindmap preview" tabindex="0" markdown>

    ``` mermaid
    mindmap
      root((Documentation))
        Guides
          Installation
          Authoring
        Examples
          Diagrams
          Code blocks
        Reference
          Colors
          Fonts
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    mindmap
      root((Documentation))
        Guides
          Installation
          Authoring
        Examples
          Diagrams
          Code blocks
        Reference
          Colors
          Fonts
    ```
    ````

<div></div>

=== "Release timeline"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Release timeline preview" tabindex="0" markdown>

    ``` mermaid
    ---
    config:
      timeline:
        useMaxWidth: false
    ---
    timeline
        title Example documentation release
        Draft : Write examples
        Preview : Review layout
        Publish : Ship the site
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    config:
      timeline:
        useMaxWidth: false
    ---
    timeline
        title Example documentation release
        Draft : Write examples
        Preview : Review layout
        Publish : Ship the site
    ```
    ````

<div></div>

=== "Sankey diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Sankey diagram preview" tabindex="0" markdown>

    ``` mermaid
    sankey

    Search,Guides,60
    Search,Reference,40
    Guides,Examples,35
    Guides,Exit,25
    Reference,Examples,20
    Reference,Exit,20
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    sankey

    Search,Guides,60
    Search,Reference,40
    Guides,Examples,35
    Guides,Exit,25
    Reference,Examples,20
    Reference,Exit,20
    ```
    ````

<div></div>

=== "XY chart"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="XY chart preview" tabindex="0" markdown>

    ``` mermaid
    xychart
      title "Published guides"
      x-axis [Jan, Feb, Mar, Apr, May]
      y-axis "Guides" 0 --> 20
      bar [4, 7, 10, 14, 18]
      line [4, 7, 10, 14, 18]
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    xychart
      title "Published guides"
      x-axis [Jan, Feb, Mar, Apr, May]
      y-axis "Guides" 0 --> 20
      bar [4, 7, 10, 14, 18]
      line [4, 7, 10, 14, 18]
    ```
    ````

<div></div>

=== "Block diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Block diagram preview" tabindex="0" markdown>

    ``` mermaid
    block
      columns 3
      source["Markdown"] build["Build"] site["Website"]
      source --> build
      build --> site
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    block
      columns 3
      source["Markdown"] build["Build"] site["Website"]
      source --> build
      build --> site
    ```
    ````

<div></div>

=== "Packet diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Packet diagram preview" tabindex="0" markdown>

    ``` mermaid
    packet
      0-7: "Version"
      8-15: "Flags"
      16-31: "Content length"
      32-63: "Document ID"
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    packet
      0-7: "Version"
      8-15: "Flags"
      16-31: "Content length"
      32-63: "Document ID"
    ```
    ````

<div></div>

=== "Kanban"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Kanban preview" tabindex="0" markdown>

    ``` mermaid
    kanban
      backlog[Backlog]
        install[Installation guide]
        api[API reference]
      writing[Writing]
        diagrams[Diagram examples]
      published[Published]
        intro[Introduction]
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    kanban
      backlog[Backlog]
        install[Installation guide]
        api[API reference]
      writing[Writing]
        diagrams[Diagram examples]
      published[Published]
        intro[Introduction]
    ```
    ````

<div></div>

=== "Architecture diagram (Beta)"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Architecture diagram (Beta) preview" tabindex="0" markdown>

    ``` mermaid
    architecture-beta
      group docs(cloud)[Documentation]
      service source(disk)[Markdown] in docs
      service build(server)[Builder] in docs
      service site(internet)[Website] in docs
      source:R -- L:build
      build:R -- L:site
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    architecture-beta
      group docs(cloud)[Documentation]
      service source(disk)[Markdown] in docs
      service build(server)[Builder] in docs
      service site(internet)[Website] in docs
      source:R -- L:build
      build:R -- L:site
    ```
    ````

<div></div>

=== "Radar chart (Beta)"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Radar chart (Beta) preview" tabindex="0" markdown>

    ``` mermaid
    ---
    title: Documentation review
    ---
    radar-beta
      axis clarity["Clarity"], coverage["Coverage"], accuracy["Accuracy"]
      axis examples["Examples"], navigation["Navigation"]
      curve before["Before"]{60, 50, 80, 40, 65}
      curve after["After"]{85, 80, 90, 85, 80}
      min 0
      max 100
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ---
    title: Documentation review
    ---
    radar-beta
      axis clarity["Clarity"], coverage["Coverage"], accuracy["Accuracy"]
      axis examples["Examples"], navigation["Navigation"]
      curve before["Before"]{60, 50, 80, 40, 65}
      curve after["After"]{85, 80, 90, 85, 80}
      min 0
      max 100
    ```
    ````

<div></div>

=== "Event modeling"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Event modeling preview" tabindex="0" markdown>

    ``` mermaid
    eventmodeling

    tf 01 ui GuideEditor
    tf 02 cmd PublishGuide
    tf 03 evt GuidePublished
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    eventmodeling

    tf 01 ui GuideEditor
    tf 02 cmd PublishGuide
    tf 03 evt GuidePublished
    ```
    ````

<div></div>

=== "Treemap"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Treemap preview" tabindex="0" markdown>

    ``` mermaid
    treemap-beta
    "Guides"
      "Getting started": 12
      "Authoring": 18
    "Reference"
      "Configuration": 15
      "Theme colors": 9
    "Examples"
      "Diagrams": 24
      "Code blocks": 10
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    treemap-beta
    "Guides"
      "Getting started": 12
      "Authoring": 18
    "Reference"
      "Configuration": 15
      "Theme colors": 9
    "Examples"
      "Diagrams": 24
      "Code blocks": 10
    ```
    ````

<div></div>

=== "Venn diagram (Beta)"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Venn diagram (Beta) preview" tabindex="0" markdown>

    ``` mermaid
    venn-beta
      title Useful documentation
      set Clear
      set Accurate
      set Complete
      union Clear,Accurate["Trustworthy"]
      union Clear,Complete["Approachable"]
      union Accurate,Complete["Thorough"]
      union Clear,Accurate,Complete["Ready to publish"]
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    venn-beta
      title Useful documentation
      set Clear
      set Accurate
      set Complete
      union Clear,Accurate["Trustworthy"]
      union Clear,Complete["Approachable"]
      union Accurate,Complete["Thorough"]
      union Clear,Accurate,Complete["Ready to publish"]
    ```
    ````

<div></div>

=== "Ishikawa diagram"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Ishikawa diagram preview" tabindex="0" markdown>

    ``` mermaid
    ishikawa-beta
      Failed documentation build
      Content
        Broken link
        Invalid diagram
      Configuration
        Missing extension
        Incorrect asset path
      Environment
        Missing dependency
        Network unavailable
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    ishikawa-beta
      Failed documentation build
      Content
        Broken link
        Invalid diagram
      Configuration
        Missing extension
        Incorrect asset path
      Environment
        Missing dependency
        Network unavailable
    ```
    ````

<div></div>

=== "Wardley map (Beta)"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Wardley map (Beta) preview" tabindex="0" markdown>

    ``` mermaid
    wardley-beta
      title Documentation value chain
      anchor Reader [0.95, 0.7]
      component Guides [0.8, 0.5]
      component Site builder [0.5, 0.7]
      component Hosting [0.2, 0.9]
      Reader -> Guides
      Guides -> Site builder
      Site builder -> Hosting
      evolve Site builder 0.85
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    wardley-beta
      title Documentation value chain
      anchor Reader [0.95, 0.7]
      component Guides [0.8, 0.5]
      component Site builder [0.5, 0.7]
      component Hosting [0.2, 0.9]
      Reader -> Guides
      Guides -> Site builder
      Site builder -> Hosting
      evolve Site builder 0.85
    ```
    ````

<div></div>

=== "Cynefin diagram (Beta)"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Cynefin diagram (Beta) preview" tabindex="0" markdown>

    ``` mermaid
    cynefin-beta
      title Documentation decisions
      complex
        "Explore a new tutorial format"
      complicated
        "Investigate build performance"
      clear
        "Fix a broken link"
      chaotic
        "Restore an unavailable site"
      confusion
        "Triage an unclear report"
      confusion --> complicated : "Identify the problem"
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    cynefin-beta
      title Documentation decisions
      complex
        "Explore a new tutorial format"
      complicated
        "Investigate build performance"
      clear
        "Fix a broken link"
      chaotic
        "Restore an unavailable site"
      confusion
        "Triage an unclear report"
      confusion --> complicated : "Identify the problem"
    ```
    ````

<div></div>

=== "TreeView diagram (Beta)"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="TreeView diagram (Beta) preview" tabindex="0" markdown>

    ``` mermaid
    treeView-beta
      docs/
        index.md
        guides/
          installation.md
          authoring.md
        examples/
          diagrams.md
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    treeView-beta
      docs/
        index.md
        guides/
          installation.md
          authoring.md
        examples/
          diagrams.md
    ```
    ````

<div></div>

=== "Agentflow"

    <div class="deltadocs-diagram-scroll" role="region" aria-label="Agentflow preview" tabindex="0" markdown>

    ``` mermaid
    agentflow TB
      flow reviewer["Documentation reviewer"]
        changes["Read changes"]@{ shape: input }
        review["Review content"]@{ shape: task }
        build["Check build"]@{ shape: tool }
        ready["Ready?"]@{ shape: decision }
        changes --> review --> build --> ready
      end
      publish["Publish docs"]@{ shape: action }
      ready --> publish
    ```

    </div>

=== "Code"

    ```` markdown
    ``` mermaid
    agentflow TB
      flow reviewer["Documentation reviewer"]
        changes["Read changes"]@{ shape: input }
        review["Review content"]@{ shape: task }
        build["Check build"]@{ shape: tool }
        ready["Ready?"]@{ shape: decision }
        changes --> review --> build --> ready
      end
      publish["Publish docs"]@{ shape: action }
      ready --> publish
    ```
    ````
