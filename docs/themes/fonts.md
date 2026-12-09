---
icon: lucide/type
---

# Fonts

DeltaDocs defaults to JetBrains Mono for text, code, and diagrams. Override the font settings
in `deltadocs.toml`:

```toml
[theme.font]
text = "JetBrains Mono"
code = "JetBrains Mono"
diagram = "JetBrains Mono"
```

The privacy plugin downloads the font files on the first uncached build and
publishes them with the site.
