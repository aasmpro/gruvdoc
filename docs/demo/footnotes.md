Add a reference such as `[^1]` in the text, then define the note with `[^1]:`.

See the [Material reference](https://squidfunk.github.io/mkdocs-material/reference/footnotes/) for configuration and syntax.

### Adding footnote references
=== "Preview"

    Lorem ipsum[^1] dolor sit amet, consectetur adipiscing elit.[^2]

=== "Code"

    ``` markdown
    Lorem ipsum[^1] dolor sit amet, consectetur adipiscing elit.[^2]
    ```


#### Single line
=== "Preview"

    A sentence with a single-line footnote.[^1]

    [^1]: Lorem ipsum dolor sit amet, consectetur adipiscing elit.

=== "Code"

    ``` markdown
    [^1]: Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    ```


#### Multiple lines
=== "Preview"

    A sentence with a multiple-line footnote.[^2]

    [^2]:
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.

=== "Code"

    ``` markdown
    [^2]:
        Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nulla et euismod
        nulla. Curabitur feugiat, tortor non consequat finibus, justo purus auctor
        massa, nec semper lorem quam in massa.
    ```

