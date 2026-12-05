Use admonitions for notes, warnings, and other callouts. Indent the content beneath `!!!`.

See the [Material reference](https://squidfunk.github.io/mkdocs-material/reference/admonitions/) for configuration and syntax.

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
