# Build your first site

Install Python 3.11 or newer and [uv](https://docs.astral.sh/uv/), then open a terminal in your project directory.

## Install and configure

```sh
uv add deltadocs
uv run deltadocs setup
```

Enter your project details and accept the defaults to start with the bundled theme. Setup writes `deltadocs.toml` and creates a starter page for a new site. Optional AI integration and workflow installation are offered during setup. Read the final file summary before confirming.

Already have documentation? See [migration](../guides/migration.md) and [existing configuration discovery](../reference/setup.md#existing-configurations).

## Preview

```sh
uv run deltadocs serve
```

Open `http://localhost:8000/`. Edit `docs/index.md` and save to see the preview rebuild. Stop the server with Ctrl-C.

## Build

```sh
uv run deltadocs build --strict
```

A successful build produces the site in `site/`. Resolve any warnings before publishing.

Continue with [writing pages](../guides/writing-pages.md), explore the [components](../components/index.md), or [publish to GitHub Pages](../guides/publishing.md). The [setup reference](../reference/setup.md) describes all wizard options.
