# Write documentation from evidence

Identify audience, task and document type, then inspect implementation and public
contracts. Record exact prerequisites, versions, inputs, outputs, errors and
limitations before drafting. Choose a [template](../assets/templates/index.md)
only when it fits. A small project does not need every document type.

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
template sections. Read [best practices](best-practices.md), then run examples
and a [strict build](validation.md). Report any claim you could not verify.
