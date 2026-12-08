# Reference and compatibility

DeltaDocs 2.0.0 requires Python 3.11 or newer and pins its core engine, [Zensical](https://zensical.org/), to version 0.1.5. The diagram adapter loads Mermaid 12.4.1. Upstream documentation may describe settings unavailable in these versions.

Use the [configuration reference](../docs/configuration.md) for section mappings and inheritance, and the [CLI reference](../usage/index.md) for commands and flags.

## Bundled integrations and outputs

Search builds the site's search data. Privacy downloads Google Fonts on an uncached build and serves those files from the generated site. Font downloads need network access. Mermaid imports its runtime from unpkg in the reader's browser, so diagrams require that origin to be reachable.

Common interface icons are bundled for all eight supported sets. Additional
content icons from Tabler, HugeIcons, Phosphor, and Remix download from Iconify
on first use and stay in `.cache/deltadocs/icon-theme/` beside the config.
Preserve that cache for offline builds and CI. See
[icon downloads and troubleshooting](../demo/icons-emojis.md#additional-content-icons).

LLM text output uses the configured site URL. With inherited defaults and no URL, DeltaDocs disables it unless explicitly configured otherwise. Set `[project].url` to the published address before relying on generated links or LLM output.

Minification reduces generated HTML and configured scripts. `pymdownx.striphtml` removes ordinary comments; integrations using comment markers need compatible extension settings. Redirects require explicit source/target mappings. Drafts are available during preview and excluded from production output.

Plugin and extension values can pass through the loader. That does not guarantee execution: the pinned engine implements a compatibility subset and ignores some recognized options, including some search, tags, and image-lightbox options. Check the pinned engine before adopting an integration. Optional examples in full config exports are disabled comments.

## Development and releases

From the repository root:

```sh
uv sync --locked
uv run python -m unittest discover -s tests -v
uv run deltadocs build --strict
uv build --no-sources
```

Run `tests/smoke_wheel.py` with the Python interpreter of an isolated environment containing the built wheel. It checks packaged resources and builds sites outside the source checkout.

The Pages workflow checks Python 3.11 and 3.14, builds pull requests, and deploys the default branch. Commit the project and lockfile, select GitHub Actions as the Pages source, and configure the published URL.

The repository-only publishing workflow runs on a published GitHub Release. Its tag must equal `v` plus the package version. Configure PyPI Trusted Publishing for the repository, `publish.yml`, and the `pypi` environment. Configure required environment reviewers if release approval is needed. The workflow tests, builds the site and distributions, smoke-tests the wheel, and uploads through Trusted Publishing. It is not included in workflow exports.

## Adding an included theme

Add a dedicated page under [Themes](../themes/index.md) and a catalog entry.
Document the exact theme/scheme names, complete palette from source, defaults,
supported modes, examples, and limitations. Verify the examples and swatches
against the shipped assets before adding the theme to navigation.

## Troubleshooting

If setup refuses input, run it in an interactive terminal. If a config is preserved, inspect the existing file instead of expecting a forced overwrite. If fonts fail on a fresh build, check access to Google Fonts. If diagrams stay empty, inspect browser errors and access to unpkg. Missing custom icons fail the build; check the override path and icon name. For broken links, run the strict build and fix the reported source path or heading.

[Coverage inventory](coverage.md)

## Configuration imports

Setup recognizes `zensical.toml` after `deltadocs.toml` and before MkDocs YAML files. This is a compatibility filename; normal DeltaDocs projects use `deltadocs.toml`.
