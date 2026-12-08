# Supported agent locations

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
