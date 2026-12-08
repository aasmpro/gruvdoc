# Install the skill

## During setup

```sh
uv run deltadocs setup
```

The AI integration step offers the skill by default. Choose agents; setup shows
the destination paths before its final write confirmation. Decline to skip it.
Setup detects project configuration directories, not all globally installed apps.

For automation:

```sh
uv run deltadocs setup --non-interactive --agents codex,claude-code
uv run deltadocs setup --non-interactive --no-skill
```

Without agent choices, non-interactive setup selects detected project agents or
Codex. Existing config and Markdown are preserved. Optional installation failures
are reported on stderr while documentation setup succeeds. If the skill is
required in CI, run its install command separately and check the exit code.

## Existing projects

```sh
uv run deltadocs skill install
uv run deltadocs skill install --agent claude-code --agent opencode
uv run deltadocs skill install --all --copy
uv run deltadocs skill status --json
```

The default install selects Codex's shared directory. `--all` selects all five
supported targets. Shared readers need no duplicate directories. Use `--directory`
to select a project root explicitly. Run from the desired project root; commands
do not search parent repositories or change global skill installations.

## Through the skills CLI

After this change is published to the public repository:

```sh
npx skills add aasmpro/deltadocs --list
npx skills add aasmpro/deltadocs --skill deltadocs
```

This optional distribution channel requires Node.js and network access. The
Python installer does not. The repository's `skills.sh.json` points discovery to
the single packaged skill directory. Discovery and complete installation are
tested locally with skills CLI 1.10.1; the public repository command and listing
must be verified after publication. No public listing or badge is claimed here.

Use the installer that created an installation to update it. DeltaDocs refuses
to adopt an unmanaged or skills CLI installation, even with `--force`.
