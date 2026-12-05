Add a language name after the opening code fence to enable syntax highlighting. The examples below show line numbers, highlights, annotations, and line selection.

See the [Material reference](https://squidfunk.github.io/mkdocs-material/reference/code-blocks/) for configuration and syntax.

### Specifying the language
=== "Preview"

    ```python
    import tensorflow as tf
    ```

=== "Code"

    ```` markdown
    ```python
    import tensorflow as tf
    ```
    ````


### Showcases
#### python

=== "Preview"

    ```python
    from People import Person as PersonClass

    # a random comment!
    class MyPersonClass(PersonClass):
        """
        simple class to represent a person
        """
        name = "some default name"
        age = 20
        data = [1, 2.3, (4,), {"key": "value"}]

        def __init__(self):
            super().__init__()
        
        @property
        def in_10_years(self):
            return self.age + 10
    ```

=== "Code"

    ```` markdown
    ```python
    from People import Person as PersonClass

    # a random comment!
    class MyPersonClass(PersonClass):
        """
        simple class to represent a person
        """
        name = "some default name"
        age = 20
        data = [1, 2.3, (4,), {"key": "value"}]

        def __init__(self):
            super().__init__()
        
        @property
        def in_10_years(self):
            return self.age + 10
    ```
    ````

#### javascript

=== "Preview"

    ```javascript
    import React from "react";
    import ReactDOM from "react-dom";

    import { BrowserRouter } from "react-router-dom";

    // Redux
    import Store from "./store";
    import { Provider } from "react-redux";

    // App
    import App from "./App";

    // CSS
    import "./assets/css/main.min.css";

    ReactDOM.render(
      <BrowserRouter>
        <Provider store={Store}>
          <App />
        </Provider>
      </BrowserRouter>,
      document.getElementById("root")
    );
    ```

=== "Code"

    ```` markdown
    ```javascript
    import React from "react";
    import ReactDOM from "react-dom";

    import { BrowserRouter } from "react-router-dom";

    // Redux
    import Store from "./store";
    import { Provider } from "react-redux";

    // App
    import App from "./App";

    // CSS
    import "./assets/css/main.min.css";

    ReactDOM.render(
      <BrowserRouter>
        <Provider store={Store}>
          <App />
        </Provider>
      </BrowserRouter>,
      document.getElementById("root")
    );
    ```
    ````

#### css

=== "Preview"

    ```css
    [data-md-color-accent="orange"] {
      --md-accent-fg-color: var(--color-orange0);
      --md-accent-fg-color--transparent: var(--color-orange0-rgba01);
      --md-accent-bg-color: var(--color-orange0-rgba09);
      --md-accent-bg-color--light: var(--color-orange0-rgba05);
    }

    #id .class {
        color: red;
    }
    ```

=== "Code"

    ```` markdown
    ```css
    [data-md-color-accent="orange"] {
      --md-accent-fg-color: var(--color-orange0);
      --md-accent-fg-color--transparent: var(--color-orange0-rgba01);
      --md-accent-bg-color: var(--color-orange0-rgba09);
      --md-accent-bg-color--light: var(--color-orange0-rgba05);
    }

    #id .class {
        color: red;
    }
    ```
    ````

#### html

=== "Preview"

    ```html
    <head>
        <title>Page Title</title>
    </head>
    <body>
        <h1>Hello World!</h1>
        <p id="anId" class="text-red">
            we still here... :):
        </p>
    </body>
    ```

=== "Code"

    ```` markdown
    ```html
    <head>
        <title>Page Title</title>
    </head>
    <body>
        <h1>Hello World!</h1>
        <p id="anId" class="text-red">
            we still here... :):
        </p>
    </body>
    ```
    ````

#### yaml

=== "Preview"

    ```yaml
    ## Theme settings
    theme:
      name: material
      favicon: assets/images/favicon.png
      features:
        - navigation.tabs
      palette:
        scheme: gruvbox
        primary: green
        accent: green
      icon:
        logo: assets/images/favicon.svg
      logo: assets/images/favicon.svg
    ```

=== "Code"

    ```` markdown
    ```yaml
    ## Theme settings
    theme:
      name: material
      favicon: assets/images/favicon.png
      features:
        - navigation.tabs
      palette:
        scheme: gruvbox
        primary: green
        accent: green
      icon:
        logo: assets/images/favicon.svg
      logo: assets/images/favicon.svg
    ```
    ````

#### json

=== "Preview"

    ```json
    {
        "name": "random name",
        "age": 123,
        "data": [
            {
                "title": "random title"
            }
        ]
    }
    ```

=== "Code"

    ```` markdown
    ```json
    {
        "name": "random name",
        "age": 123,
        "data": [
            {
                "title": "random title"
            }
        ]
    }
    ```
    ````


### Line numbers
=== "Preview"

    ```python linenums="1"
    def bubble_sort(items):
        for i in range(len(items)):
            for j in range(len(items) - 1 - i):
                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]
    ```

=== "Code"

    ```` markdown
    ```python linenums="1"
    def bubble_sort(items):
        for i in range(len(items)):
            for j in range(len(items) - 1 - i):
                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]
    ```
    ````


### Highlighting specific lines
=== "Preview"

    ```python hl_lines="2 3"
    def bubble_sort(items):
        for i in range(len(items)):
            for j in range(len(items) - 1 - i):
                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]
    ```

=== "Code"

    ```` markdown
    ```python hl_lines="2 3"
    def bubble_sort(items):
        for i in range(len(items)):
            for j in range(len(items) - 1 - i):
                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]
    ```
    ````

Use a range such as `2-5` to highlight consecutive lines.
=== "Preview"

    ```python hl_lines="2-5"
    def bubble_sort(items):
        for i in range(len(items)):
            for j in range(len(items) - 1 - i):
                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]
    ```

=== "Code"

    ```` markdown
    ```python hl_lines="2-5"
    def bubble_sort(items):
        for i in range(len(items)):
            for j in range(len(items) - 1 - i):
                if items[j] > items[j + 1]:
                    items[j], items[j + 1] = items[j + 1], items[j]
    ```
    ````


### Highlighting inline code blocks
=== "Preview"

    The `#!python range()` function generates a sequence of numbers.

=== "Code"

    ``` markdown
    The `#!python range()` function generates a sequence of numbers.
    ```


### Adding keyboard keys
=== "Preview"

    ++ctrl+alt+del++

=== "Code"

    ``` markdown
    ++ctrl+alt+del++
    ```


### Annotations and shareable line ranges

Open the annotation beside the comment for more detail. To share a range, activate the line-selection button next to **Copy to clipboard**, click the first line of code, then Shift-click the last line of code. Copy the resulting URL from the address bar.

=== "Preview"

    ``` { .python .annotate .select #slugify linenums="1" title="slug.py" }
    def slugify(title):
        words = title.lower().split()  # (1)
        return "-".join(words)


    print(slugify("Hello GruvDoc"))
    ```

    1.  Calling `split()` without an argument collapses runs of whitespace.

=== "Code"

    ```` markdown
    ``` { .python .annotate .select #slugify linenums="1" title="slug.py" }
    def slugify(title):
        words = title.lower().split()  # (1)
        return "-".join(words)


    print(slugify("Hello GruvDoc"))
    ```

    1.  Calling `split()` without an argument collapses runs of whitespace.
    ````

The `.annotate` and `.select` classes enable these controls for this block. Give the snippet its own ID, such as `#slugify`, so shared line links survive changes to the order of code blocks on the page. [Material code blocks reference](https://squidfunk.github.io/mkdocs-material/reference/code-blocks/#code-selection-button)
