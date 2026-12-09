---
icon: lucide/panels-top-left
---

# Content tabs

Use `=== "Label"` to group code blocks or other content into tabs. Indent each tab’s content beneath its label.

## Borders and content layout

Tabs use [`theme.style.border`](../../themes/customization.md#set-site-borders).
The label strip has rounded top corners. The content panel has side and bottom
borders with no top border, avoiding a double line under the labels. Its bottom
corners use the configured radius and clip child backgrounds inside the panel.

Fenced code blocks inside tabs have no border or radius, including filename
bars and line-number gutters. They stay flush with the content panel, with
wide code scrolling inside its own viewport. Other direct tab content has
`0.8rem` spacing on each side. Inline code retains its normal styling.
These rules also apply to nested tab groups.

## Examples

### Grouping code blocks
=== "Preview"

    === "C"

        ``` c
        #include <stdio.h>

        int main(void) {
          printf("Hello world!\n");
          return 0;
        }
        ```

    === "C++"

        ``` c++
        #include <iostream>

        int main(void) {
          std::cout << "Hello world!" << std::endl;
          return 0;
        }
        ```

=== "Code"

    ```` markdown
    === "C"

        ``` c
        #include <stdio.h>

        int main(void) {
          printf("Hello world!\n");
          return 0;
        }
        ```

    === "C++"

        ``` c++
        #include <iostream>

        int main(void) {
          std::cout << "Hello world!" << std::endl;
          return 0;
        }
        ```
    ````

### Grouping other content
=== "Preview"

    === "Unordered list"

        * Sed sagittis eleifend rutrum
        * Donec vitae suscipit est
        * Nulla tempor lobortis orci

    === "Ordered list"

        1. Sed sagittis eleifend rutrum
        2. Donec vitae suscipit est
        3. Nulla tempor lobortis orci

=== "Code"

    ``` markdown
    === "Unordered list"

        * Sed sagittis eleifend rutrum
        * Donec vitae suscipit est
        * Nulla tempor lobortis orci

    === "Ordered list"

        1. Sed sagittis eleifend rutrum
        2. Donec vitae suscipit est
        3. Nulla tempor lobortis orci
    ```


### Embedded content
=== "Preview"

    !!! example

        === "Unordered List"

            _Example_:

            ``` markdown
            * Sed sagittis eleifend rutrum
            * Donec vitae suscipit est
            * Nulla tempor lobortis orci
            ```

            _Result_:

            * Sed sagittis eleifend rutrum
            * Donec vitae suscipit est
            * Nulla tempor lobortis orci

        === "Ordered List"

            _Example_:

            ``` markdown
            1. Sed sagittis eleifend rutrum
            2. Donec vitae suscipit est
            3. Nulla tempor lobortis orci
            ```

            _Result_:

            1. Sed sagittis eleifend rutrum
            2. Donec vitae suscipit est
            3. Nulla tempor lobortis orci

=== "Code"

    ```` markdown
    !!! example

        === "Unordered List"

            _Example_:

            ``` markdown
            * Sed sagittis eleifend rutrum
            * Donec vitae suscipit est
            * Nulla tempor lobortis orci
            ```

            _Result_:

            * Sed sagittis eleifend rutrum
            * Donec vitae suscipit est
            * Nulla tempor lobortis orci

        === "Ordered List"

            _Example_:

            ``` markdown
            1. Sed sagittis eleifend rutrum
            2. Donec vitae suscipit est
            3. Nulla tempor lobortis orci
            ```

            _Result_:

            1. Sed sagittis eleifend rutrum
            2. Donec vitae suscipit est
            3. Nulla tempor lobortis orci
    ````

