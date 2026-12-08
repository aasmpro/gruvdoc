# AI integration implementation report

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

## Files and interfaces

Created:

- `src/deltadocs/skills.py`: offline installation, version/status inspection,
  update, removal, export and safe path handling.
- `src/deltadocs/resources/skills/deltadocs/`: SKILL.md, thirteen focused
  references, nine templates and the MIT license.
- `skills.sh.json`: supported canonical discovery path and verified schema URL.
- `tests/test_skills.py`: structure, filesystem safety, lifecycle and setup tests.
- `docs/ai/`: overview, installation, agents, usage, capabilities, CLI,
  updating/removal and troubleshooting.
- This report, [evaluation scenarios](skill-evaluations.md) and
  [changelog](../reference/changelog.md).

Modified:

- `cli.py`: skill commands, export, package version, seventh wizard step,
  non-interactive options and shared setup operations.
- `resources/defaults.toml`: existing llmstxt full_output option enabled.
- `pyproject.toml`: include discovery configuration in source distributions;
  the existing wheel resource packaging already includes the skill.
- Setup/CLI tests and wheel smoke checks: new prompts, offline resource
  lifecycle, non-interactive setup and LLM output/draft checks.
- README, navigation, setup/configuration/command/compatibility documentation.

Pre-existing homepage and landing CSS edits were preserved.

New commands: `deltadocs --version`, `export skill DIRECTORY`, and
`skill install|update|status|remove`. Agent selection, copy fallback, dry runs,
structured successful results and force behavior are documented in
[the CLI reference](../ai/cli.md). Setup adds `--non-interactive`, `--skill`,
`--no-skill`, `--agents`, `--mode`, `--name`, `--site-url` and `--workflow`.

Codex, Cursor and Gemini CLI use `.agents/skills/deltadocs`. Claude Code and
OpenCode receive relative aliases under their own skills directories, with
managed copy fallback. This is path compatibility verified from official
references and the current skills CLI, not a model performance certification.

## Research and sources

Reviewed the source architecture, configuration defaults/options, palette
registry/resolver, templates/assets, setup/import/migration, runtime adapter,
tests, packaging/release workflows and local documentation. Reviewed the live
site's llms.txt and its 48 linked Markdown documents. The published full-text
output returned 404 before this change; the pinned engine implements an existing
`full_output` setting, now enabled by default when LLM output is active.

External sources reviewed on 8 December 2026:

- [Agent Skills specification](https://agentskills.io/specification): YAML
  metadata, portable directory resources and progressive disclosure.
- [skills CLI source](https://github.com/vercel-labs/skills/tree/1c51a11654c2a8eded1b2ab21f48c76d18795ab2/src):
  discovery, skills.sh.json paths, complete-directory copying and agent registry.
- [Repository discovery schema](https://skills.sh/schemas/skills.sh.schema.json):
  verified HTTP 200 and paths definition; no speculative configuration used.
- [Agent discovery references](../ai/agents.md): native/shared project paths.
- [Published DeltaDocs docs](https://gh.amiri.cc/deltadocs/): checked against
  implementation; source and installed behavior remain authoritative.
- [Google style](https://developers.google.com/style),
  [Microsoft style](https://learn.microsoft.com/en-us/style-guide/welcome/),
  [Diátaxis](https://diataxis.fr/) and [WCAG 2.2](https://www.w3.org/TR/WCAG22/):
  concise technical writing, audience-oriented organization and accessibility.
- [Anthropic doc coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring)
  and [frontend design](https://github.com/anthropics/skills/tree/main/skills/frontend-design),
  plus installed skill-authoring, documentation, Python and frontend guidance:
  informed focused references, source verification, reader checks and deliberate
  visual choices. References/templates use original wording; no unrelated skill
  or third-party text was bundled.

## Validation

| Check | Result |
| --- | --- |
| Development test suite | 106 tests passed on Python 3.15.2. |
| Installed-wheel test suite | 106 tests passed on Python 3.11.18. |
| Strict documentation build | Passed with no issues reported. |
| Wheel and source build | Passed with uv build --no-sources; wheel built from sdist. |
| Archive inventory | All 24 canonical skill files match in wheel and sdist; discovery config is in sdist. |
| Isolated wheel smoke | Passed: basic/full builds, fonts, exports, preview reload, migration, MkDocs import, offline skill lifecycle, setup and LLM output. |
| Offline skill operations | Passed with socket creation blocked; no source checkout required by installed resources. |
| External skills CLI | 1.10.1 discovered exactly one skill; installed all 24 files unchanged into an isolated project with telemetry disabled. |
| Resource structure | YAML frontmatter, release metadata, thirteen references, nine templates and relative resource links checked. Zip Traversable reading passed. |
| Filesystem lifecycle | Modification/conflict protection, copies/relative links, fallback, missing resources, rollback, permissions, traversal, removal and unrelated-content preservation checked. |
| Setup | Interactive selections/opt-out/cancellation and non-interactive preservation/repeated runs/failures checked. |
| LLM production output | Index/full outputs generated; canonical index URLs and draft exclusion verified. |
| Diff whitespace | git diff --check passed. |

The local skill-creator quick validator predates the official specification's
`compatibility` field and rejects it. The field is retained because it is valid
in the official specification. Automated structure tests check the complete
shipped frontmatter; the older helper also passed against a temporary copy with
only that unsupported field omitted. No shipped metadata was removed to satisfy
the older helper.

External CLI commands used for verification (outside routine automated tests):

```sh
DISABLE_TELEMETRY=1 npx --yes skills@1.10.1 add . --list
# In a fresh temporary project, with the checkout supplied as a local source:
DISABLE_TELEMETRY=1 npx --yes skills@1.10.1 add /path/to/checkout --skill deltadocs -a codex -y --copy
```

The installed external tree was compared byte for byte with every canonical
resource. Both archives were inspected directly. Wheel smoke checks ran outside
the source directory using an isolated Python 3.11 environment.
Automated checks are separate from the model/human evaluation protocol. No paired
model runs or full accessibility certification are claimed.

## Limits and optional follow-up

- Public remote discovery and the skills.sh listing require the change to be
  published first; no public listing/badge is claimed and no deployment was made.
- Global installation, schema generation/editor autocomplete and additional
  agent targets remain optional enhancements outside the initial integration.
- No model-based benchmark results are claimed. The twelve paired evaluation
  scenarios are ready for controlled runs with and without the skill.
- Managed-file modifications or deletions are protected by default. Force does
  not repair unexpected file types or adopt unmanaged installations.
- Operations assume a trusted local project filesystem without concurrent
  hostile mutation; path checks are not a defense against filesystem races.
  Removal is preflighted but is not a multi-file transaction; interrupted removal
  can leave an incomplete installation requiring inspection.
- The pinned engine puts canonical page links in llms.txt; llms-full.txt contains
  consolidated prose without per-page source URLs.
- Skill reading/installation is offline. Fresh site builds and reader-side
  diagrams retain their documented asset/runtime network requirements.
- References describe DeltaDocs 2.0.0/Zensical 0.1.5 and instruct agents to inspect
  installed versions before using differing release behavior.
