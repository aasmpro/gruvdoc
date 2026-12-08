# Command line

Run commands from the site project directory. `uv run` uses that project's installed DeltaDocs version.

| Command | Behavior |
| --- | --- |
| `uv run deltadocs setup` | Interactive six-step configuration wizard. |
| `uv run deltadocs serve` | Build and preview locally. |
| `uv run deltadocs build --strict` | Produce the publishable site; fail on warnings. |
| `uv run deltadocs export config basic` | Write common appearance settings. |
| `uv run deltadocs export config full` | Write defaults and commented optional settings. |
| `uv run deltadocs export theme overrides` | Copy packaged theme into a new directory. |
| `uv run deltadocs export workflow` | Write the GitHub Pages workflow. |
| `uv run deltadocs migrate existing.toml` | Convert TOML beside its source. |

## Build options

`-f` / `--config-file PATH` selects a config, `-c` / `--clean` clears the build cache, and `-s` / `--strict` fails on warnings. `--help` lists options.

## Preview options

Use `-f` / `--config-file PATH`, `-a` / `--dev-addr IP:PORT`, or `-o` / `--open`. The default address is `localhost:8000`. Repeat `--external-origin HTTP(S)://HOST[:PORT]` to allow multiple preview proxy origins. Preview's `-s` / `--strict` is currently unsupported; use a strict production build for validation.

## Export and migration rules

Setup requires an interactive terminal. Config export without a mode asks interactively; scripts must supply `basic` or `full`. Replacing a config requires confirmation. Theme export needs a new directory; workflow export refuses an existing file. Exports do not create Markdown pages.

Migration accepts TOML, preserves the source, and writes `deltadocs.toml` beside it. `-o` / `--output` changes the filename but must stay in the same directory. It cannot replace its own source. Setup can import MkDocs YAML; the migrate command cannot.

Cancelled interactive commands exit with status 130. Handled file/configuration errors exit with status 1. Noninteractive commands cannot confirm replacement.

See [setup](../docs/setup.md), [configuration](../docs/configuration.md), and [drafts and validation](../docs/authoring.md).
