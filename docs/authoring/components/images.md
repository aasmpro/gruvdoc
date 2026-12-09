---
icon: lucide/image
---

# Images

Use HTML figures for image captions and the `loading="lazy"` attribute to defer image loading.

### Image captions
=== "Preview"

    <figure markdown>
      ![White outline of an upright triangle](../../assets/images/favicon.svg){ width="96" }
      <figcaption>The DeltaDocs mark</figcaption>
    </figure>

=== "Code"

    ``` markdown
    <figure markdown>
      ![White outline of an upright triangle](../../assets/images/favicon.svg){ width="96" }
      <figcaption>The DeltaDocs mark</figcaption>
    </figure>
    ```

### Image lazy-loading
=== "Preview"

    ![White outline of an upright triangle](../../assets/images/favicon.svg){ loading="lazy" width="96" }

=== "Code"

    ``` markdown
    ![White outline of an upright triangle](../../assets/images/favicon.svg){ loading="lazy" width="96" }
    ```

