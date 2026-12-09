---
icon: lucide/file-clock
---

# Preview drafts

DeltaDocs marks matching Markdown pages as drafts. This site keeps its sample in
`docs/authoring/drafts/`. The pattern in `deltadocs.toml` is relative to the documentation directory.

```toml
[project]
draft_docs = "/authoring/drafts/"
```

Run `uv run deltadocs serve` and append `authoring/drafts/preview-example/` to the preview address to open the sample draft. The local preview shows a draft banner. The production build excludes draft pages from the site and search index. Move a draft into its publication folder and update any links when it is ready.

```sh
uv run deltadocs build --strict
```

To inspect the publishable output, serve the generated directory separately:

```sh
uv run python -m http.server 8001 --directory site
```

Open `http://localhost:8001/`. Draft pages should be absent from this build.
Stop this server with Ctrl-C. Keep generated output separate from your source
pages; make corrections in `docs/` and rebuild.
