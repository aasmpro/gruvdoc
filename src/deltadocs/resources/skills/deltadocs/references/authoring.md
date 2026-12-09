# Write documentation from evidence

Identify audience, task and document type, then inspect implementation and public
contracts. Record exact prerequisites, versions, inputs, outputs, errors and
limitations before drafting. Choose a [template](../assets/templates/index.md)
only when it fits. A small project does not need every document type.

## Make the page useful immediately

Lead with a short explanation of what the reader can accomplish and why it
matters. Organize guides around reader actions, with headings such as “Get
started”, “Choose a color scheme”, or “Migrate to DeltaDocs”. Keep the voice
direct and approachable; a little personality can fit a project introduction.
Use the project's README as a style reference when available, while verifying
technical claims against implementation.

A useful default flow is: brief purpose → action or example → expected behavior
→ relevant options → deeper reference. Adapt it to the task; reference and
concept pages need their own structure. Do not turn each part into a mandatory
heading or add empty prerequisites, procedure, or summary sections.

Introduce a command or configuration example with one short sentence. Put any
prerequisites needed to use it before the example, then explain its result and
important choices immediately afterward. Use runnable commands, real paths,
exact keys, and supported values. Label code fences with the language. Keep
examples focused on a useful task rather than demonstrating every option.

Where there are distinct ways to accomplish a task, give each a clear route,
such as “Build with your AI assistant” and “Take the terminal route”. Keep each
route coherent and avoid making readers piece together scattered instructions.
Include alternatives only when they help the intended audience.

Explain concrete consequences where they matter: which files are created,
what is preserved, when replacement needs confirmation, and how to verify the
result. Keep necessary limitations specific and actionable. Move lengthy
compatibility details, validation methodology, and exhaustive mappings to their
maintained reference pages instead of crowding the main task with report prose.

Use descriptive links that say what the reader will find, such as “setup guide”
or “all schemes and palette tables”. Keep enough context for the current task
on the page, then link to advanced options and troubleshooting. Avoid vague
“click here” links, repeated conclusions, generic praise, and unneeded caveats.

## Match the document to the task

For getting started, installation and quickstarts, verify commands in a clean
or representative environment and show the first useful result. Tutorials teach
a complete sequence with checkpoints; how-to guides assume the needed concepts
and solve one task. Integration/deployment guides state both systems' requirements.

For API references inspect exported names, signatures, types, return values,
exceptions, side effects, async behavior, authentication and real examples.
For Python read public modules and docstrings; for JavaScript/TypeScript read
exports, types and package entrypoints. Do not invent HTTP endpoints from class
names or imply private helpers are supported APIs. Static Markdown is a valid
API reference. Automatic API plugins require verified pinned-engine execution.

For CLI references inspect `--help`, parser definitions, exits and filesystem
behavior. For configuration references derive keys, defaults and constraints
from authoritative definitions; document combinations and examples separately.
For architecture/concepts explain decisions and tradeoffs supported by source.
For troubleshooting pair an observed symptom with a diagnostic and remedy.
For migration and changelogs compare actual versions and classify compatibility
changes. Contribution guides use the repository's existing development commands.

Draft concise prose, add verified examples and descriptive cross-references,
then update navigation only when needed. Separate implemented, experimental,
deprecated, planned and unsupported behavior. Remove placeholders and irrelevant
template sections. Apply the [no-ai-slop review](best-practices.md#no-ai-slop-review) to the whole
draft and fix failed checks before delivery, then run examples
and a [strict build](validation.md). Report any claim you could not verify.
