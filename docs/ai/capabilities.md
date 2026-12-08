# Skill capabilities

| Workflow | Guidance |
| --- | --- |
| Initialization | Inspect repositories, select a suitable page structure, reuse setup and preserve files. |
| Configuration | Discover defaults/options from the installed package, use verified keys and merge rules. |
| Architecture | Apply tutorials, how-to guides, reference and explanation pragmatically. |
| Migration | Import supported configuration and inventory unsupported markup/integrations. |
| Themes and palettes | Prefer local configuration, minimal CSS and template overrides; preserve native components. |
| Authoring | Write guides, API/CLI/configuration references, explanations and changelogs from implementation. |
| Maintenance | Compare documentation with changed source, identify drift and preserve useful conventions. |
| Quality assurance | Check links, builds, examples, responsive layouts and accessibility. |
| Publishing | Prepare strict builds and the existing Pages workflow; inspect LLM outputs. |

The bundle includes nine adaptable templates: homepage, tutorial, how-to,
reference, explanation, API, configuration, troubleshooting and changelog.
They contain author instructions and must be completed before publication.

The references describe DeltaDocs 2.0.0 and pinned Zensical 0.1.5. They do not
implement AI services, an API generator, a new theme engine, an MCP server,
automated drift detection or agent orchestration. Forwarding plugin options
does not guarantee that the engine executes them. There is no configuration
schema/validation command in this initial integration; strict builds remain the
primary project validation tool.

Accessibility guidance targets WCAG 2.2 AA, including contrast and keyboard
checks. It does not certify conformance. See the [evaluation scenarios](../contributing/skill-evaluations.md)
for the distinction between automated tests and model assessments.
