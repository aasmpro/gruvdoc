Use HTML figures for image captions and the `loading="lazy"` attribute to defer image loading.

See the [Material reference](https://squidfunk.github.io/mkdocs-material/reference/images/) for configuration and syntax.

### Image captions
=== "Preview"

    <figure markdown>
      ![White outline of an upright triangle](../assets/images/favicon.svg){ width="96" }
      <figcaption>The GruvDoc mark</figcaption>
    </figure>

=== "Code"

    ``` markdown
    <figure markdown>
      ![White outline of an upright triangle](../assets/images/favicon.svg){ width="96" }
      <figcaption>The GruvDoc mark</figcaption>
    </figure>
    ```


### Image lazy-loading
=== "Preview"

    ![White outline of an upright triangle](../assets/images/favicon.svg){ loading="lazy" width="96" }

=== "Code"

    ``` markdown
    ![White outline of an upright triangle](../assets/images/favicon.svg){ loading="lazy" width="96" }
    ```

