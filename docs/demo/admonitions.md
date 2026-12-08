Use admonitions for notes, warnings, and other callouts. Indent the content beneath `!!!`.


## Configuration

Configure admonitions under `[theme.admonitions]`:

```toml
[theme.admonitions]
note = { color = "green", icon = "lucide/notebook-pen" }
warning = { color = "#fabd2f" }
idea = { color = "light-purple", icon = "lucide/lightbulb" }
```

Each key is an admonition type. `color` sets the border, icon, and a 10% tinted
background. Use a Gruvbox color name such as `dark-blue` or `light-aqua`, or a CSS color
such as `#8ec07c` or `rgb(142, 192, 124)`. Palette names such as `dark-blue`, `blue`, and `light-blue` select faded,
neutral, and bright shades respectively.
`icon` uses a bundled icon path,
such as `lucide/lightbulb` or `material/lightbulb`.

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
| `dark-red`, `dark-green`, `dark-yellow`, `dark-blue`, `dark-purple`, `dark-aqua`, `dark-orange`, `dark-gray` | Gruvbox shade `0`, such as `dark-blue`; these use the scheme palette rather than CSS named colors. |
| `dark-blue`, `blue`, `light-blue` | A specific shade; `dark-`, plain, and `light-` work for each color family above. |
| `light-blue`, `blue`, `dark-blue` (and other hues) | Exact upstream variants. |
| `bg0`–`bg6`, `fg0`–`fg6` | Follow the active display mode. |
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
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.

=== "Code"

    ``` markdown
    !!! note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.
    ```


### Change title
=== "Preview"

    !!! note "Phasellus posuere in sem ut cursus"
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.

=== "Code"

    ``` markdown
    !!! note "Phasellus posuere in sem ut cursus"
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.
    ```


### Remove title
=== "Preview"

    !!! note ""
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.

=== "Code"

    ``` markdown
    !!! note ""
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.
    ```


### Embedded content
=== "Preview"

    !!! note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.

        ``` python
        def bubble_sort(items):
            for i in range(len(items)):
                for j in range(len(items) - 1 - i):
                    if items[j] > items[j + 1]:
                        items[j], items[j + 1] = items[j + 1], items[j]
        ```

        Nunc eu odio eleifend, blandit leo a, volutpat sapien. Phasellus posuere in
        sem ut cursus. Nullam sit amet tincidunt ipsum, sit amet elementum turpis.
        Etiam ipsum quam, mattis in purus vitae, lacinia fermentum enim.

=== "Code"

    ```` markdown
    !!! note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.

        ``` python
        def bubble_sort(items):
            for i in range(len(items)):
                for j in range(len(items) - 1 - i):
                    if items[j] > items[j + 1]:
                        items[j], items[j + 1] = items[j + 1], items[j]
        ```

        Nunc eu odio eleifend, blandit leo a, volutpat sapien. Phasellus posuere in
        sem ut cursus. Nullam sit amet tincidunt ipsum, sit amet elementum turpis.
        Etiam ipsum quam, mattis in purus vitae, lacinia fermentum enim.
    ````



### Collapsible blocks
=== "Preview"

    ??? note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.

=== "Code"

    ``` markdown
    ??? note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.
    ```



Use `???+` to open the collapsible block on page load:

=== "Preview"

    ???+ note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa

=== "Code"

    ``` markdown
    ???+ note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa
    ```



### Supported types

`note`, `seealso`

=== "Preview"

    !!! note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! note
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`abstract`, `summary`, `tldr`

=== "Preview"

    !!! abstract
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! abstract
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`info`, `todo`

=== "Preview"

    !!! info
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! info
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`tip`, `hint`, `important`

=== "Preview"

    !!! tip
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! tip
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`success`, `check`, `done`

=== "Preview"

    !!! success
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! success
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`question`, `help`, `faq`

=== "Preview"

    !!! question
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! question
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`warning`, `caution`, `attention`

=== "Preview"

    !!! warning
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! warning
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`failure`, `fail`, `missing`

=== "Preview"

    !!! failure
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! failure
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`danger`, `error`

=== "Preview"

    !!! danger
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! danger
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`bug`

=== "Preview"

    !!! bug
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! bug
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`example`

=== "Preview"

    !!! example
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! example
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


`quote`, `cite`

=== "Preview"

    !!! quote
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    !!! quote
        Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```
