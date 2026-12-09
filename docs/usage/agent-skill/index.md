---
icon: lucide/bot
---

# Usage

The optional `deltadocs` skill guides your agent through setup, configuration,
authoring, themes, migration, and documentation review. [Install the skill](../../setup/agent-skill.md) first.

Start the agent in the documentation project's root after installation. Reload
or restart the client if it does not refresh skill discovery automatically.
Invoke `deltadocs` explicitly using the client's skill selector or ask a task
that matches its description.

Example requests:

- Initialize DeltaDocs for this project and use the repository metadata.
- Configure DeltaDocs based on my existing documentation and CI.
- Create a custom DeltaDocs theme using my project branding.
- Generate API documentation for this Python library from its public exports.
- Review this documentation and fix inaccuracies against the source.
- Reorganize the documentation using Diátaxis while preserving published links.
- Update the documentation to reflect recent code changes.
- Validate the documentation and fix build errors.
- Prepare this documentation for GitHub Pages.

The skill asks the agent to inspect source, project conventions and the installed
DeltaDocs version, read relevant references, make targeted changes and execute
validation. It does not grant deployment permission. Review the agent's diff and
reported checks as you would other code changes.

For older versions without `deltadocs --version`, read
`importlib.metadata.version("deltadocs")` in the project environment. When package
and skill versions differ, verify implementation before following newer examples.

## Templates and checks

The bundle includes templates for homepages, tutorials, how-to guides, references,
explanations, APIs, configuration, troubleshooting, and changelogs. The agent
should adapt them to your source and run a strict build. Review its diff and
reported checks before publishing.

See [commands](cli.md), [updates and removal](updates.md), and
[troubleshooting](troubleshooting.md).
