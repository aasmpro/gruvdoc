# Documentation architecture

Choose pages around audience and user journeys. Apply Diátaxis pragmatically:
tutorials teach through a complete learning experience; how-to guides solve a
specific task; reference records exact facts; explanation develops understanding.
Do not mix a long conceptual essay into the middle of a procedure.

A small library can use index.md, getting-started.md, usage.md and reference.md.
A complex system may need tutorials/, guides/, reference/, concepts/,
architecture/, troubleshooting/ and changelog.md. Create sections only when
there is content and a maintenance owner; avoid deep nesting and duplicate facts.

Inventory current pages, inbound links and navigation before moving anything.
Keep stable filenames where possible. Update relative Markdown links, snippets,
images and nav entries together. Use verified redirect mappings when preserving
published URLs matters; test generated routes. Do not move generated HTML.

Navigation is optional and automatic when omitted. Explicit navigation:

```toml
[nav]
items = [{ Home = "index.md" }, { Guides = [{ Install = "guides/install.md" }] }]
```

Paths are relative to docs_dir. `nav.exclude` controls navigation visibility,
not confidentiality. `project.exclude_docs` and `draft_docs` control output;
verify production exclusion before publishing sensitive material. Prefer keeping
private material outside published sources entirely.

Preserve repository conventions when a different structure already serves its
readers. Explain proposed moves in terms of user tasks and maintenance cost.
Build strictly and inspect previous/next links, mobile navigation and search.
