---
icon: lucide/superscript
---

# Footnotes

Add a reference such as `[^1]` in the text, then define the note with `[^1]:`.

### Adding footnote references
=== "Preview"

    Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    Check the configuration, preview the page, and run a strict build before publishing.
    ```

#### Single line
=== "Preview"

    A sentence with a single-line footnote.[^1]

    [^1]: Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    [^1]: Check the configuration, preview the page, and run a strict build before publishing.
    ```

#### Multiple lines
=== "Preview"

    A sentence with a multiple-line footnote.[^2]

    [^2]:
        Check the configuration, preview the page, and run a strict build before publishing.

=== "Code"

    ``` markdown
    [^2]:
        Check the configuration, preview the page, and run a strict build before publishing.
    ```

