---
icon: lucide/pencil
---

# Writing pages

Use this workflow after [setup](../setup/setup-wizard.md) to add a page and check its links before publishing. Examples assume the default `docs/` source
directory and `site/` output directory; see [configuration](../setup/configs.md)
if your project uses different paths.

## Add a page

Create `docs/guide.md` with a descriptive title, prerequisites, and the steps
needed to complete one task:

````markdown
# Project guide

Explain what the reader will accomplish and what they need before starting.

## Complete the task

Describe the steps and the expected result.
````

If your config declares navigation, add the page to the existing `[nav]` items.
For example, a small site's complete navigation could be:

```toml
[nav]
items = [{ Home = "index.md" }, { Guide = "guide.md" }]
```

Paths in navigation are relative to the documentation directory. Preserve other
entries when editing an existing site. Without explicit `items`, navigation is
generated automatically. See [navigation settings](../usage/features.md#navigation-and-search).

## Choose content components

Start with headings, paragraphs, and numbered steps. Choose components for the content you need:

| Reader need | Components |
| --- | --- |
| Follow instructions | [Lists](components/lists.md), [code blocks](components/code-blocks.md), [buttons](components/buttons.md) |
| Notice context or a warning | [Admonitions](components/admonitions.md), [formatting](components/formatting.md) |
| Choose or compare | [Content tabs](components/content-tabs.md), [data tables](components/data-tables.md) |
| Understand relationships | [Diagrams](components/diagrams.md), [images](components/images.md) |
| Browse related pages | [Grids and linked cards](components/grids.md) |
| Add supporting detail | [Abbreviations](components/abbreviations.md), [footnotes](components/footnotes.md), [icons and emoji](components/icons-and-emojis.md) |

These examples assume inherited DeltaDocs defaults. Projects using
`defaults = false` must explicitly enable the extensions they need; see
[defaults and overrides](../setup/configs.md#defaults-and-overrides).

## Preview and publish

Use [draft previews](preview-drafts.md) while a page is unfinished. Before publishing,
[validate links and review the output](../usage/validation.md), then follow the
[publishing guide](../usage/publishing.md).

## Optional features

Math rendering needs `"pymdownx.arithmatex" = { generic = true }` under
`[markdown_extensions]` plus a MathJax or KaTeX initialization script. The
script must also handle instant navigation. No math renderer is enabled by
default.

A tags index needs explicit configuration and verification against the pinned
engine. Passing `[plugins.tags]` through the loader does not establish that all
upstream tags features work. Comment-based integrations also need compatible
extension settings because `pymdownx.striphtml` removes ordinary comments.
See [integration compatibility](../usage/compatibility.md#bundled-integrations-and-outputs)
before adding optional plugins.
