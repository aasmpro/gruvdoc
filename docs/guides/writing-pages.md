# Writing pages

<span id="authoring"></span>

Use this workflow after [setup](../reference/setup.md) to add a page, preview it, and check
its links before publishing. Examples assume the default `docs/` source
directory and `site/` output directory; see [configuration](../reference/configuration.md)
if your project uses different paths.

## Add a page

Create `docs/guide.md` with a descriptive title, prerequisites, and the steps
needed to complete one task:

````markdown
# Project guide

Explain what the reader will accomplish and what they need before starting.

## Preview the documentation

Run this command from the project root:

```sh
uv run deltadocs serve
```

Open `http://localhost:8000/guide/` to read this page.
````

Run the preview command from the directory containing `deltadocs.toml`. With
`use_directory_urls = true` (the default), `guide.md` becomes `guide/`.
The preview rebuilds when you save changes. Stop the server with Ctrl-C.

If your config declares navigation, add the page to the existing `[nav]` items.
For example, a small site's complete navigation could be:

```toml
[nav]
items = [{ Home = "index.md" }, { Guide = "guide.md" }]
```

Paths in navigation are relative to the documentation directory. Preserve other
entries when editing an existing site. Without explicit `items`, navigation is
generated automatically. See [navigation settings](../get-started/features.md#navigation-and-search).

## Choose content components

Start with headings, paragraphs, and numbered steps. Use the
[component overview](../components/index.md) to choose code blocks, callouts,
tabs, tables, diagrams, and other examples for your page.

These examples assume inherited DeltaDocs defaults. Projects using
`defaults = false` must explicitly enable the extensions they need; see
[defaults and overrides](../reference/configuration.md#defaults-and-overrides).

## Preview drafts

See [Preview drafts](drafts.md).

## Validate links before publishing

See [Validate links](validation.md).

## Review before publishing

Follow the [validation checklist](validation.md#review-before-publishing),
then [publish your site](publishing.md).

## Optional features

Math rendering needs `"pymdownx.arithmatex" = { generic = true }` under
`[markdown_extensions]` plus a MathJax or KaTeX initialization script. The
script must also handle instant navigation. No math renderer is enabled by
default.

A tags index needs explicit configuration and verification against the pinned
engine. Passing `[plugins.tags]` through the loader does not establish that all
upstream tags features work. Comment-based integrations also need compatible
extension settings because `pymdownx.striphtml` removes ordinary comments.
See [integration compatibility](../reference/compatibility.md#bundled-integrations-and-outputs)
before adding optional plugins.
