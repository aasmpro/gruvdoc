---
icon: lucide/panel-bottom
---

# Footer

## Footer text

Set `note` under `[footer]` to a list of items, in display order.
Each item requires `text` and can include an `icon` and a `url`.
Icons use the same names as social links.

```toml
[footer]
note = [
  {text = "DeltaDocs"},
  {text = "MIT", icon = "fontawesome/solid/scale-balanced", url = "https://github.com/aasmpro/deltadocs/blob/master/LICENSE"},
  {text = "Made with DeltaDocs", url = "https://github.com/aasmpro/deltadocs"},
]
```

Only listed items appear. Remove an item to hide it; items with empty or
whitespace-only text are skipped. Dividers (`|`) appear only between visible
items. Text is escaped, so use `url` and `icon` instead of HTML.
Set `note = []` under `[footer]` to hide the note row. Native copyright HTML
and explicit generator visibility can also be supplied as `copyright` and
`generator` under `[footer]`; the converter preserves those settings.

## Repository link

The repository link appears in the header by default. To move it to the footer,
set `position` under `[repo]`:

```toml
[repo]
position = "footer"
```

With `"footer"`, the repository link appears only in the footer and is removed
from the header and hamburger navigation menu.

Use `"header"` or omit the setting to show it in the header and hamburger menu. The link requires
`url` under `[repo]`; `name` sets its label. When the repository
is in the header, footer social links appear on the right. With the repository
in the footer, social links stay with the footer text on the left.

## Social links

Add icon links through the `social` list under `[footer]`.

```toml
[footer]
social = [{ icon = "fontawesome/brands/github", url = "https://github.com/aasmpro/deltadocs" }]
```

