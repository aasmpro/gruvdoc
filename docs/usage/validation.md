---
icon: lucide/check-check
---

# Validation

Link to the Markdown source with a relative path. DeltaDocs converts it to the correct page URL for the site, including when a fork uses a different base path.

```markdown
[Code annotations](../authoring/components/code-blocks.md#annotations-and-shareable-line-ranges)
```

The path is relative to the page containing the link, rather than the project
root. Use the heading's permalink to check the anchor. When renaming a page or
heading, update incoming links as well as navigation.

This next example intentionally uses a missing heading anchor. If you paste it into a page outside the code fence, DeltaDocs warns about the missing anchor and the strict build fails.

```markdown
[Code annotations](../authoring/components/code-blocks.md#missing-heading)
```

The inherited validation settings check missing pages and heading anchors:

```toml
[validation]
invalid_links = true
invalid_link_anchors = true
```

Run `uv run deltadocs build --strict` after editing. Fix the source page or
anchor named in a warning and rebuild. Do not use `serve --strict` for this
check: the pinned preview engine does not support strict mode.

## Review before publishing

- Run documented commands and compare their output with the explanation.
- Build with `uv run deltadocs build --strict` and resolve warnings.
- Open the generated page and follow its links, including heading links.
- Check tables, code blocks, and images at a narrow viewport. Check custom
  controls with the keyboard.
- Confirm drafts are excluded and the navigation includes published pages.
- Check external destinations separately; a successful build does not verify
  remote URLs or the technical accuracy of examples.

The [command reference](cli.md) lists build and preview options.
The [publishing guide](publishing.md) explains GitHub Pages configuration.
