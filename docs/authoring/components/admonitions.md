---
icon: lucide/message-square
---

# Admonitions

Use admonitions for notes, warnings, and other callouts. Indent the content beneath `!!!`.

## Configuration

Configure admonitions under `[theme.admonitions]`:

```toml
[theme.admonitions]
note = { color = "green", icon = "lucide/notebook-pen" }
warning = { color = "#fabd2f" }
idea = { color = "light-purple", icon = "lucide/lightbulb" }
```

Each key is an admonition type. `color` chooses the background hue. Its
strength comes from `theme.palette.colored_bg_tint`, or 10% when omitted. Use a palette color name such as `dark-blue` or `light-aqua`, or a CSS color
such as `#8ec07c` or `rgb(142, 192, 124)`. The selected scheme supplies the values for `dark-blue`, `blue`, and `light-blue`.
`icon` chooses a bundled shape, such as `lucide/lightbulb` or `material/lightbulb`.
Icons and collapse arrows inherit the title text color rather than the
background hue. Border size, color, and radius come from
[`theme.style.border`](../../themes/customization.md#set-site-borders); an
omitted border color follows active text. These rules also apply to custom
and collapsible admonitions.

To give all admonitions one color, set `color` directly under the table:

```toml
[theme.admonitions]
color = "dark-blue"
warning = { color = "light-yellow" }
```

This example makes all admonitions dark-blue except warnings, which use `light-yellow`.
The shared color applies to built-in and custom types, including collapsible
blocks. Per-type colors override it. Omit the shared `color` to keep each type's
default color. The key `color` is reserved for this setting.

Shared and per-type colors accept the same values:

| Value | Meaning |
| --- | --- |
| `dark-blue`, `blue`, `light-blue` | A specific shade; `dark-`, plain, and `light-` work for each color family above. |
| `dark-0`–`dark-6`, `light-0`–`light-6` | Numbered neutral scales from the selected scheme. |
| `black`, `white` | Global colors available with every scheme. |
| `primary`, `accent` | Follow the site's configured primary or accent color. |
| `#8ec07c`, `rgb(142, 192, 124)` | A CSS color value. |

Both fields are optional. Omitted icons on built-in types retain their defaults.
Omitted colors use the shared color when set, otherwise the type's default.
Configure aliases such as `hint` and `tip` separately. New types use the base
note styling for fields you omit, with the shared color applied when set.

Use the configured name in Markdown, including collapsible blocks:

```markdown
!!! idea "An idea"
    Try a different approach.

??? idea "More ideas"
    Expand for details.
```

Use names starting with a lowercase letter, followed by lowercase letters,
digits, or hyphens. An unavailable icon path causes the site build to fail.

## Examples

### Default
=== "Preview"

    !!! note
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! note
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

### Change title
=== "Preview"

    !!! note "Before publishing"
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! note "Before publishing"
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

### Remove title
=== "Preview"

    !!! note ""
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! note ""
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

### Embedded content
=== "Preview"

    !!! note
        Check the configuration, preview the page, and run a strict build before publishing.

        ``` python
        def bubble_sort(items):
            for i in range(len(items)):
                for j in range(len(items) - 1 - i):
                    if items[j] > items[j + 1]:
                        items[j], items[j + 1] = items[j + 1], items[j]
        ```

        This code sorts the items in place.

=== "Code"

    ```` markdown
    !!! note
        Check the configuration, preview the page, and run a strict build before publishing.

        ``` python
        def bubble_sort(items):
            for i in range(len(items)):
                for j in range(len(items) - 1 - i):
                    if items[j] > items[j + 1]:
                        items[j], items[j + 1] = items[j + 1], items[j]
        ```

        This code sorts the items in place.
    ````


### Collapsible blocks
=== "Preview"

    ??? note
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    ??? note
        Check the configuration, preview the page, and run a strict build before publishing.
    ```


Use `???+` to open the collapsible block on page load:

=== "Preview"

    ???+ note
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    ???+ note
        Check the configuration, preview the page, and run a strict build before publishing.
    ```


### Supported types

`note`, `seealso`

=== "Preview"

    !!! note
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! note
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`abstract`, `summary`, `tldr`

=== "Preview"

    !!! abstract
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! abstract
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`info`, `todo`

=== "Preview"

    !!! info
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! info
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`tip`, `hint`, `important`

=== "Preview"

    !!! tip
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! tip
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`success`, `check`, `done`

=== "Preview"

    !!! success
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! success
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`question`, `help`, `faq`

=== "Preview"

    !!! question
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! question
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`warning`, `caution`, `attention`

=== "Preview"

    !!! warning
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! warning
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`failure`, `fail`, `missing`

=== "Preview"

    !!! failure
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! failure
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`danger`, `error`

=== "Preview"

    !!! danger
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! danger
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`bug`

=== "Preview"

    !!! bug
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! bug
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`example`

=== "Preview"

    !!! example
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! example
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

`quote`, `cite`

=== "Preview"

    !!! quote
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    !!! quote
        Check the configuration, preview the page, and run a strict build before publishing.
    ```
