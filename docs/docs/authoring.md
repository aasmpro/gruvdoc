# Authoring

## Preview drafts

DeltaDocs marks Markdown pages in `docs/drafts/` as drafts. The pattern in `deltadocs.toml` is relative to the documentation directory.

```toml
[project]
draft_docs = "/drafts/"
```

Run `uv run deltadocs serve` and append `drafts/preview-example/` to the preview address to open the sample draft. The local preview shows a draft banner. The production build excludes draft pages from the site and search index. Move a draft into its publication folder and update any links when it is ready.

```sh
uv run deltadocs build --strict
```

Serve the generated `site/` directory with a static server to preview the publishable output.

## Validate links before publishing

Link to the Markdown source with a relative path. DeltaDocs converts it to the correct page URL for the site, including when a fork uses a different base path.

```markdown
[Code annotations](../demo/code-blocks.md#annotations-and-shareable-line-ranges)
```

This example intentionally uses a missing heading anchor. If you paste it into a page outside the code fence, DeltaDocs warns about the missing anchor and the strict build fails.

```markdown
[Code annotations](../demo/code-blocks.md#missing-heading)
```



## Optional features

- **Math rendering.** Add `pymdownx.arithmatex` with `generic: true` to `markdown_extensions` and choose either MathJax or KaTeX. Use the core engine's initialization script so formulas render after instant navigation as well as on the initial page load.
- **Tags index.** Add `tags` to `[plugins.tags]`, set `tags: [Guide]` in a page's YAML front matter, and put `<!-- material/tags -->` on the index page. Remove the `"pymdownx.striphtml"` entry so the tags plugin can read the marker.
