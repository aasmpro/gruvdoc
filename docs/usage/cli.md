---
icon: lucide/terminal
---

# CLI

Run commands from the site project directory. `uv run` uses that project's installed DeltaDocs version.

| Command | Behavior |
| --- | --- |
| `uv run deltadocs setup` | Interactive seven-step configuration wizard with optional Agent Skill installation. |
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

Setup uses an interactive terminal by default; `setup --non-interactive` uses predictable defaults and preserves existing config/pages. Config export without a mode asks interactively; scripts must supply `basic` or `full`. Replacing a config requires confirmation. Theme export needs a new directory; workflow export refuses an existing file. Exports do not create Markdown pages.

Migration accepts TOML, preserves the source, and writes `deltadocs.toml` beside it. `-o` / `--output` changes the filename but must stay in the same directory. It cannot replace its own source. Setup can import MkDocs YAML; the migrate command cannot.

Cancelled interactive commands exit with status 130. Handled file/configuration errors exit with status 1. Noninteractive commands cannot confirm replacement.

See [setup](../setup/setup-wizard.md), [configuration](../setup/configs.md), and [drafts and validation](../authoring/index.md).

## Automation and skills

```sh
uv run deltadocs --version
uv run deltadocs setup --non-interactive --no-skill
uv run deltadocs setup --non-interactive --agents codex,claude-code
uv run deltadocs export skill ./portable/deltadocs
uv run deltadocs skill install --agent claude-code
uv run deltadocs skill status --json
uv run deltadocs skill update --dry-run
uv run deltadocs skill remove
```

See the [skill CLI reference](agent-skill/cli.md) for selections, copy mode,
modification protection and exit behavior. Non-interactive setup supports
`--mode basic|full`, `--name`, `--site-url`, and `--workflow`; it never prompts.
Name/URL overrides cannot change an existing deltadocs.toml. The workflow flag
creates a missing workflow only. Optional skill failures are reported while
setup succeeds; use the standalone skill command for a required integration.
