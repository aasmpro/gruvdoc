Write tables with pipes and a header separator. GruvDoc adds sorting controls to column headers.

See the [Material reference](https://squidfunk.github.io/mkdocs-material/reference/data-tables/) for configuration and syntax.

### Using data tables

Select **Method** or **Description** to sort by that column. With a keyboard, Tab to the column's sort button and press Enter or Space. Activate the same column again to reverse the order.

=== "Preview"

    | Method   | Description                          |
    | -------- | ------------------------------------ |
    | `GET`    | :material-check:     Fetch resource  |
    | `PUT`    | :material-check-all: Update resource |
    | `DELETE` | :material-close:     Delete resource |

=== "Code"

    ``` markdown
    | Method   | Description                          |
    | -------- | ------------------------------------ |
    | `GET`    | :material-check:     Fetch resource  |
    | `PUT`    | :material-check-all: Update resource |
    | `DELETE` | :material-close:     Delete resource |
    ```



### Column alignment
=== "Preview"

    === "Left"

        | Method   | Description                          |
        | :------- | :----------------------------------- |
        | `GET`    | :material-check:     Fetch resource  |
        | `PUT`    | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

    === "Center"

        |  Method  |             Description              |
        | :------: | :----------------------------------: |
        |  `GET`   | :material-check:     Fetch resource  |
        |  `PUT`   | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

    === "Right"

        |   Method |                          Description |
        | -------: | -----------------------------------: |
        |    `GET` |  :material-check:     Fetch resource |
        |    `PUT` | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

=== "Code"

    ``` markdown
    === "Left"

        | Method   | Description                          |
        | :------- | :----------------------------------- |
        | `GET`    | :material-check:     Fetch resource  |
        | `PUT`    | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

    === "Center"

        |  Method  |             Description              |
        | :------: | :----------------------------------: |
        |  `GET`   | :material-check:     Fetch resource  |
        |  `PUT`   | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |

    === "Right"

        |   Method |                          Description |
        | -------: | -----------------------------------: |
        |    `GET` |  :material-check:     Fetch resource |
        |    `PUT` | :material-check-all: Update resource |
        | `DELETE` | :material-close:     Delete resource |
    ```
