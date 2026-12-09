---
icon: lucide/refresh-cw
---

# Updates

```sh
uv run deltadocs skill status --json
uv run deltadocs skill update --dry-run
uv run deltadocs skill update
```

The installed package supplies the update; no network request checks for newer
releases. Upgrade DeltaDocs through your package manager when appropriate, then
update the project skill. Skill version and bundled package version are recorded
separately. A status comparison uses both metadata and file hashes.

Each managed copy contains `.deltadocs-skill.json` with format version, skill
name/version, package version, installation source and managed file hashes.
It contains no credentials or user paths. Missing or changed managed files are
reported as modified. Unknown manifest formats and unmanaged installations are
conflicts; DeltaDocs preserves them.

Keep custom project instructions outside the bundled skill where practical.
If you edited managed files, compare and merge your changes before updating.
`skill update --force` explicitly replaces those managed edits. Unrelated extra
files survive; collisions with newly introduced resources are refused.

```sh
uv run deltadocs skill remove --dry-run
uv run deltadocs skill remove
uv run deltadocs skill remove --agent claude-code
```

Removal preserves modified files unless forced and never deletes unrelated files.
Only empty directories inside the skill are cleaned up; parent agent directories
are retained. Agent-specific links are unlinked without deleting their target.
Shared content remains while another unselected alias depends on it. See
[shared-agent behavior](../../setup/agent-skill.md) before selecting a shared reader for removal.

For a skills CLI-managed installation, use that CLI to update/remove it.
Do not delete its lockfile metadata or expect DeltaDocs to take ownership.
