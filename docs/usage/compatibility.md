---
icon: lucide/blocks
---

# Compatibility

DeltaDocs requires Python 3.11 or newer and pins its core engine, [Zensical](https://zensical.org/), to version 0.1.5. The diagram adapter loads Mermaid 12.4.1. Upstream documentation may describe settings unavailable in these versions.

Use the [configuration reference](../setup/configs.md) for accepted settings and inheritance, and the [CLI reference](cli.md) for commands and flags.

## Bundled integrations and outputs

Search builds the site's search data. Privacy downloads Google Fonts on an uncached build and serves those files from the generated site. Font downloads need network access. Mermaid imports its runtime from unpkg in the reader's browser, so diagrams require that origin to be reachable.

Common interface icons are bundled for all eight supported sets. Additional
content icons from Tabler, HugeIcons, Phosphor, and Remix download from Iconify
on first use and stay in `.cache/deltadocs/icon-theme/` beside the config.
Preserve that cache for offline builds and CI. See
[icon downloads and troubleshooting](../authoring/components/icons-and-emojis.md#additional-content-icons).

LLM text output uses the configured site URL. Inherited defaults generate `llms.txt` and `llms-full.txt` through the existing llmstxt integration. With inherited defaults and no URL, DeltaDocs disables it unless explicitly configured otherwise. Set `[project].url` to the published address before relying on generated links or LLM output.

Minification reduces generated HTML and configured scripts. `pymdownx.striphtml` removes ordinary comments; integrations using comment markers need compatible extension settings. Redirects require explicit source/target mappings. Drafts are available during preview and excluded from production output.

Plugin and extension values can pass through the loader. That does not guarantee execution: the pinned engine implements a compatibility subset and ignores some recognized options, including some search, tags, and image-lightbox options. Check the pinned engine before adopting an integration. Optional examples in full config exports are disabled comments.



## Configuration imports

See [configuration compatibility](../setup/compatibility.md) for native-to-DeltaDocs
setting mappings and supported native layouts.

Setup recognizes `zensical.toml` after `deltadocs.toml` and before MkDocs YAML files. This is a compatibility filename; normal DeltaDocs projects use `deltadocs.toml`.

