---
icon: lucide/smile
---

# Icons & emojis

---
title: Icons and emoji
---

Use colon-delimited names to insert emoji or SVG icons. DeltaDocs includes support
for these shortcodes by default. Apply color classes to SVG icons to use palette
colors. Eight icon sets are supported for the interface and content, with
Lucide selected by default. Common interface icons are available offline; extra
content icons from Tabler, HugeIcons, Phosphor, and Remix load on demand.

## Using emoji
=== "Preview"

    :smile:

=== "Code"

    ``` markdown
    :smile:
    ```

## Using icons

Icon shortcodes combine the icon set and file name with hyphens. For example,
`:lucide-heart:` loads `.icons/lucide/heart.svg`. The examples below cover all
eight supported sets and use locally available SVGs.

=== "Preview"

    - :lucide-heart: – `.icons/lucide/heart.svg`
    - :material-account-circle: – `.icons/material/account-circle.svg`
    - :fontawesome-regular-laugh-wink: – `.icons/fontawesome/regular/laugh-wink.svg`
    - :octicons-repo-push-24: – `.icons/octicons/repo-push-24.svg`
    - :tabler-star: – `.icons/tabler/star.svg`
    - :hugeicons-sun-01: – `.icons/hugeicons/sun-01.svg`
    - :phosphor-star: – `.icons/phosphor/star.svg`
    - :remix-close-line: – `.icons/remix/close-line.svg`

=== "Code"

    ``` markdown
    - :lucide-heart: – `.icons/lucide/heart.svg`
    - :material-account-circle: – `.icons/material/account-circle.svg`
    - :fontawesome-regular-laugh-wink: – `.icons/fontawesome/regular/laugh-wink.svg`
    - :octicons-repo-push-24: – `.icons/octicons/repo-push-24.svg`
    - :tabler-star: – `.icons/tabler/star.svg`
    - :hugeicons-sun-01: – `.icons/hugeicons/sun-01.svg`
    - :phosphor-star: – `.icons/phosphor/star.svg`
    - :remix-close-line: – `.icons/remix/close-line.svg`
    ```

### With colors

Add an attribute such as `{ .color-dark-blue }` directly after the icon shortcode.
See [Colors](../../themes/colors.md) for available palette names.

=== "Preview"

    - :lucide-heart:{ .color-red } – Heart
    - :fontawesome-brands-medium:{ .color-dark-aqua } – Medium
    - :fontawesome-brands-twitter:{ .color-blue } – Twitter
    - :fontawesome-brands-facebook:{ .color-dark-blue } – Facebook

=== "Code"

    ``` markdown
    - :lucide-heart:{ .color-red } – Heart
    - :fontawesome-brands-medium:{ .color-dark-aqua } – Medium
    - :fontawesome-brands-twitter:{ .color-blue } – Twitter
    - :fontawesome-brands-facebook:{ .color-dark-blue } – Facebook
    ```

## Default icon set

Select the set for theme interface icons in `deltadocs.toml`:

```toml
[theme]
icon_set = "lucide"
```

Supported values are `lucide` (the default), `material`, `fontawesome`, `octicons`,
`tabler`, `hugeicons`, `phosphor`, and `remix`. The selection covers header and
page actions, the sun/moon theme selector, navigation arrows, repository
metadata, code controls, task lists, table sorting, tags, blog metadata,
annotations, and admonitions.
Your configured logo image and footer/social icons keep their explicit values.

Override individual icons with full paths, including paths from another set:

```toml
[theme.icon]
search = "material/magnify"

[theme.icon.admonition]
note = "octicons/pencil-24"
```

An explicit `icon` in `[theme.admonitions]` also takes priority. Markdown
shortcodes always include the set prefix, such as `:lucide-heart:`; `icon_set`
does not rewrite icons in your content.

## Bundled interface icons

All eight sets include the icons required by the interface. The engine provides
Lucide, Material, Font Awesome, and Octicons. DeltaDocs bundles a focused subset
for the other four sets:

| Set | Config value | Interface style | Bundled SVGs | Content example |
| --- | --- | --- | --- | --- |
| Tabler Icons | `tabler` | Outline | 51 | :tabler-star: `:tabler-star:` |
| HugeIcons | `hugeicons` | Free stroke | 49 | :hugeicons-sun-01: `:hugeicons-sun-01:` |
| Phosphor Icons | `phosphor` | Regular | 51 | :phosphor-star: `:phosphor-star:` |
| Remix Icon | `remix` | Line | 51 | :remix-close-line: `:remix-close-line:` |

These 202 SVGs cover every interface role, so selecting any of these sets works
without icon downloads on the first build. They also work in content offline.
The focused subset keeps the package small while supporting additional icons
when a page requests them.

## Additional content icons

Use a shortcode with the set prefix and the icon's name. These examples use icons
outside the bundled subset:

```markdown
:tabler-heart: :hugeicons-heart-add: :phosphor-heart: :remix-heart-line:
```

DeltaDocs fetches an additional icon only when Markdown renders its shortcode.
Repeating a shortcode reuses the same SVG. Shortcodes in inline code or fenced
examples do not trigger downloads. The full collections remain available by
name without shipping all their SVGs in the package.

Phosphor supports weight suffixes, such as `:phosphor-heart-bold:`. Tabler and
Remix also offer filled variants, such as `:tabler-heart-filled:` and
`:remix-heart-fill:`. Use the upstream icon name; names can differ between sets.
Changing `icon_set` does not rewrite explicit icons in content.

An explicit configuration path such as `tabler/heart` or `phosphor/heart-bold`
uses the same cache if the SVG is outside the bundled subset. Only paths for the
four sets in the table download automatically; other custom paths must exist
locally.

### Cache and offline builds

Downloads come from the [Iconify SVG API](https://iconify.design/docs/api/svg.html).
DeltaDocs stores each fetched SVG beside the configuration file:

```text
.cache/deltadocs/icon-theme/.icons/<set>/<icon>.svg
```

The first use of an icon outside the bundled subset needs an internet
connection. Later builds reuse the cached file, including offline builds.
Preserve `.cache/deltadocs/icon-theme/` between CI runs to avoid repeated
requests. If the cache is absent, only the extra icons actually used by the
build download again. Removing a cached SVG causes it to download on its next
use.

Generated pages include inline SVGs. Readers' browsers do not contact the icon
provider. Bundled interface SVGs and the DeltaDocs logo live under the installed
package's `deltadocs/overrides/.icons/`; the project cache is separate.

### Download errors and rate limits

Downloads share pacing across configuration and content. Temporary connection
failures and HTTP 429, 502, 503, and 504 responses retry up to five total attempts
with backoff. Rate limits respect `Retry-After` delays up to 60 seconds; longer
cooldowns stop the build with a message telling you when to retry.

If a build reports a rate limit, wait for the stated cooldown and rerun
`uv run deltadocs build`. Already downloaded icons remain cached. Bundled
interface icons require no provider requests, so changing `icon_set` cannot
trigger this download error by itself.

If an icon cannot be found, check the collection prefix and exact upstream name.
For an offline cache miss, connect once to fetch that extra icon or provide a
local SVG using the settings below.

## Local icons and custom Markdown settings

Template overrides can provide SVGs under their `.icons/` directory. For
example, `overrides/.icons/tabler/star.svg` overrides the packaged template icon
when `[theme].custom_dir = "overrides"`.

For content, register local icon directories with the emoji extension. This
example retains DeltaDocs' index and generator, including on-demand loading:

```toml
[markdown_extensions]
"pymdownx.emoji" = { emoji_index = "deltadocs.icons.twemoji", emoji_generator = "zensical.extensions.emoji.to_svg", options = { custom_icons = ["overrides/.icons"] } }
```

A file at `overrides/.icons/acme/rocket.svg` then becomes `:acme-rocket:`.
Registered local content icons take priority over packaged and remote icons.
Use the same index and generator when configuring the emoji extension with
`[project].defaults = false`. DeltaDocs also extends the original
`zensical.extensions.emoji.twemoji` index during build and serve, so older full
config exports gain the added sets. Other custom emoji indexes remain unchanged.

## Updating the bundled subset

License notices ship under `deltadocs/resources/icon-licenses/`. The selected
SVG names, pinned upstream snapshot, and source checksums are recorded in
`.icons/sources.json` in the packaged theme.

Maintainers can regenerate the interface SVGs with:

```sh
uv run scripts/bundle_icons.py
```

The script selects the SVG names referenced by the semantic mappings in
`src/deltadocs/icons.py`. When adding or changing a mapping, regenerate the
subset, retain its license notices, and run the icon and build checks. The
runtime continues to download extra content icons individually.
