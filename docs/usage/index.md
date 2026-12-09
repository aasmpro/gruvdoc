---
icon: lucide/book-open
---

# Overview

Preview your pages while editing, then build the publishable site:

```sh
uv run deltadocs serve
uv run deltadocs build --strict
```

The preview runs at `http://localhost:8000/`. The build writes to `site/` by default
and excludes drafts. Fix reported warnings before publishing.

| Task | Guide |
| --- | --- |
| Explore supported features | [Features](features.md) |
| Find commands and flags | [CLI reference](cli.md) |
| Check links and output | [Validation](validation.md) |
| Deploy to GitHub Pages | [Publishing](publishing.md) |
| Work with an agent | [Agent Skill](agent-skill/index.md) |
| Check engine and integration limits | [Compatibility](compatibility.md) |
| Diagnose a problem | [Troubleshooting](troubleshooting.md) |

For installation and configuration, start with [Setup](../setup/index.md).
To add content, see [Authoring](../authoring/index.md).
