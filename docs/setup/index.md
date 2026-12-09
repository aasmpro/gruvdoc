---
icon: lucide/rocket
---

# Installation

## Build with your AI assistant

Install using [skills.sh](https://www.skills.sh/aasmpro/deltadocs)
```
npx skills add aasmpro/deltadocs
```

or simply prompt your agent:

```text
Set up DeltaDocs and its official Agent Skill for this project, preserving existing docs and configuration. check https://deltadocs.amiri.cc for instructions.
```

then use it:

```text
Use deltadocs to write a getting-started guide from this project's source, add it to navigation, and run a strict build. Report the changes and checks.
```

Review the generated pages, configuration, and validation results before
publishing. See [skill installation](https://deltadocs.amiri.cc/ai/installation/)
for agent-specific options and [example requests](https://deltadocs.amiri.cc/ai/usage/)
for writing, theming, and maintenance tasks.

## Take the terminal route

Install [DeltaDocs from PyPI](https://pypi.org/project/deltadocs/) in your project:

```sh
uv add deltadocs
```

Configure a site interactively:

```sh
uv run deltadocs setup
```

**Setup** follows 7 steps: project, repository, theme, palette, fonts, AI integration, and workflow configs. It detects existing DeltaDocs, Zensical or
MkDocs configs and prefills their values.

Choose Basic for common settings plus your choices, or Full for explicit
defaults and commented optional examples. Imported settings are preserved in
both modes.

Serve or build your docs:
```sh
uv run deltadocs serve
uv run deltadocs build --strict
```

Read the [setup guide](https://deltadocs.amiri.cc/reference/setup/) for the full wizard, color-grid
controls, and existing-config behavior.

Export individual resources without running setup:

```sh
uv run deltadocs export config       # choose basic/full interactively
uv run deltadocs export config basic
uv run deltadocs export config full
uv run deltadocs export theme overrides
uv run deltadocs export workflow
```

Config export writes `deltadocs.toml` and asks before replacing it. In a script,
specify basic/full explicitly; an existing config is never replaced without an
interactive confirmation. Theme export requires a new destination directory.
Workflow export creates `.github/workflows/deltadocs.yml` and refuses to replace
an existing file. Neither export creates documentation pages.

The workflow builds with `deltadocs build --strict` and deploys to GitHub Pages.
Commit `pyproject.toml` and `uv.lock`, and select **GitHub Actions** as the Pages
source in repository settings.
