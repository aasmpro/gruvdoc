# Authoring

## Preview drafts

GruvDoc marks Markdown pages in `docs/drafts/` as drafts. The pattern in `mkdocs.yml` is relative to the documentation directory.

```yaml
draft_docs: /drafts/
```

Run `mkdocs serve` and append `drafts/preview-example/` to the preview address to open the sample draft. The local preview shows a draft banner. The production build excludes draft pages from the site and search index. Move a draft into its publication folder and update any links when it is ready.

```sh
mkdocs build --strict
```

Run `mkdocs serve --clean` to preview the publishable site in your browser. Use `exclude_docs` for files such as theme overrides that should also stay out of the local preview. [MkDocs draft configuration](https://www.mkdocs.org/user-guide/configuration/#draft_docs)

## Validate links before publishing

Link to the Markdown source with a relative path. MkDocs converts it to the correct page URL for the site, including when a fork uses a different base path.

```markdown
[Code annotations](../demo/code-blocks.md#annotations-and-shareable-line-ranges)
```

This example intentionally uses a missing heading anchor. If you paste it into a page outside the code fence, MkDocs warns about the missing anchor and the strict build fails.

```markdown
[Code annotations](../demo/code-blocks.md#missing-heading)
```

GruvDoc also warns about absolute paths and unrecognized link formats. [MkDocs link validation](https://www.mkdocs.org/user-guide/configuration/#validation)

## Optional features

- **Math rendering.** Add `pymdownx.arithmatex` with `generic: true` to `markdown_extensions` and choose either MathJax or KaTeX. Use Material's initialization script so formulas render after instant navigation as well as on the initial page load. [Material math setup](https://squidfunk.github.io/mkdocs-material/reference/math/#configuration)
- **Tags index.** Add `tags` to the existing `plugins` list, set `tags: [Guide]` in a page's YAML front matter, and put `<!-- material/tags -->` on the index page. [Material tags setup](https://squidfunk.github.io/mkdocs-material/setup/setting-up-tags/#adding-a-tags-index)
