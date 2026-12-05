---
hide:
  - navigation
---
GruvDoc is a preconfigured [MkDocs](https://www.mkdocs.org/) project with Gruvbox colors, JetBrains Mono fonts, Markdown extensions, and publishing workflows. Fork, add your content, and push!

### Features

- [Gruvbox colors](docs/colors.md) and locally bundled [JetBrains Mono fonts](docs/fonts.md).
- Markdown extensions with [examples](demo/code-blocks.md) you can preview and copy.
- [GitHub](https://github.com/aasmpro/gruvdoc/blob/master/.github/workflows/gruvdoc.yml) and [GitLab](https://github.com/aasmpro/gruvdoc/blob/master/.gitlab-ci.yml) workflows for automatic publishing.

See [Features](docs/features.md) for the full overview, or [switch to Material’s default theme](#you-dont-want-tweaks).

### Usage
[Fork](https://github.com/aasmpro/gruvdoc/fork) the repository and clone your fork, or clone the main repository:
```
git clone https://github.com/aasmpro/gruvdoc.git
```

Create a virtual environment with Python 3.11 or newer and install the dependencies:
```
pip install -r requirements/gruvdoc.txt
```
Start the local preview and edit your content:
```
mkdocs serve
```
See the [authoring guide](docs/authoring.md) for previewing drafts and checking links before you publish.

See [Material’s publishing guide](https://squidfunk.github.io/mkdocs-material/publishing-your-site/) for deployment options.

#### In another repo
To add GruvDoc to an existing project, copy these files and folders:

- `docs` folder to your project
- `mkdocs.yml` file to your project
- `requirements` folder to your project
- `.github/workflows/gruvdoc.yml` or `.gitlab-ci.yml` for workflows
 

### Use Material’s default theme { #you-dont-want-tweaks }

Comment out the `extra_css` section in `mkdocs.yml`:
```yaml hl_lines="4-12"
## Extra css files
### comment these lines,
### if you want to use default material theme
extra_css:
  - assets/stylesheets/fonts.css
  - assets/stylesheets/vars.css
  - assets/stylesheets/scheme.css
  - assets/stylesheets/primary.css
  - assets/stylesheets/accent.css
  - assets/stylesheets/admonitions.css
  - assets/stylesheets/fixes.css
  - assets/stylesheets/styles.css
```
Then replace the Gruvbox palette with Material’s default scheme:
```yaml hl_lines="6-9"
## Theme settings
theme:
  name: material
  ### comment these lines,
  ### if you want to use default material theme
  palette:
    scheme: gruvbox
    primary: green
    accent: green
  ### uncomment to use default material theme
  # palette:
  #   scheme: default
```
Use `mkdocs.yml` to choose the theme, palette, extensions, and plugins.
