---
icon: lucide/bot
---

# Agent Skill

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

You can also install the skill with the skills CLI:

```sh
npx skills add aasmpro/deltadocs --list
npx skills add aasmpro/deltadocs --skill deltadocs
```

This optional distribution channel requires Node.js and network access. The
Python installer does not. The repository's `skills.sh.json` points discovery to
the single packaged skill directory.

Use the installer that created an installation to update it. DeltaDocs refuses
to adopt an unmanaged or skills CLI installation, even with `--force`.

## Supported agents

All locations are project-local. One shared copy is installed under
`.agents/skills/deltadocs/`.

| Agent selection | Discovery path used by DeltaDocs |
| --- | --- |
| `codex` | `.agents/skills/deltadocs/` |
| `cursor` | `.agents/skills/deltadocs/` |
| `gemini-cli` | `.agents/skills/deltadocs/` |
| `claude-code` | `.claude/skills/deltadocs/` |
| `opencode` | `.opencode/skills/deltadocs/` |

Claude Code and OpenCode receive relative symbolic links to the shared copy.
If creating links fails, DeltaDocs installs managed copies. `--copy` requests
copies explicitly, useful for systems where symlinks are unavailable.

These paths are verified against the skills CLI registry and official agent
references: [Codex](https://learn.chatgpt.com/docs/build-skills),
[Claude Code](https://code.claude.com/docs/en/skills),
[Cursor](https://cursor.com/docs/context/skills),
[Gemini CLI](https://geminicli.com/docs/cli/skills/), and
[OpenCode](https://opencode.ai/docs/skills/).
The installer uses OpenCode's native directory to avoid relying on compatibility
aliases across versions. Agent discovery support does not establish that every
model/client version has passed task evaluations. Client policies, trust settings,
and reload behavior can affect discovery.

Codex, Cursor and Gemini share one path: removing that shared installation affects
all three. A shared copy remains while an unselected Claude/OpenCode symlink needs
it. Removing only an agent-specific alias leaves the shared copy in place.

No global directories, client settings or unrelated agent instructions are edited.
