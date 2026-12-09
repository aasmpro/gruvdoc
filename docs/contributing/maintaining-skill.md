---
icon: lucide/bot
---

# Maintaining skill

The canonical skill is `src/deltadocs/resources/skills/deltadocs/`. Keep it and
its version metadata aligned with changes to CLI, defaults, palettes, renderer
behavior and Python requirements. Do not copy the skill into a second maintained
source tree. `skills.sh.json` declares its container for external discovery;
Hatch includes the resources in wheels and source distributions.

Before release, run the skill structure/lifecycle tests, isolated wheel smoke
checks and strict documentation build. Repeat optional skills CLI discovery and
complete-resource installation checks when changing distribution layout. Use
[the evaluation scenarios](skill-evaluations.md) for behavioral assessment and
record model runs separately from automated tests. The
[implementation report](maintaining-skill.md) records architecture and limits.

## Architecture

The single canonical skill lives in `src/deltadocs/resources/skills/deltadocs/`.
Hatch packages it with the existing Python resource tree. `importlib.resources`
reads its Traversable resources without assuming source-checkout paths.
`skills.sh.json` declares the containing directory for external discovery.
No runtime dependency or provider integration was added.

`skills.py` handles project-local filesystem operations. It stages install/update
replacements and restores prior targets on failed commits. Each managed copy has
a format-versioned manifest containing skill/package versions, source identity
and per-file SHA-256 hashes. Updated references are supplied by the installed
package, with no network version check. Local modifications require explicit
force; unmanaged installations, unexpected symlinks, invalid manifests and
collisions with unrelated files remain protected. Removal deletes only managed
files and selected aliases; unrelated content and parent directories remain.

Setup keeps prompt handling in the existing CLI and shares its final filesystem
operations across both modes. Existing configuration generation/import functions
are reused. Non-interactive setup preserves an existing config and pages, never
prompts and creates a workflow only on request. Optional skill failures are
reported without losing documentation setup. Standalone skill commands fail
nonzero when installation cannot complete.
