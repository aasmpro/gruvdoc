# Technical writing and maintenance

Use active voice, present tense, sentence-case descriptive headings, consistent
terms, short paragraphs and labeled code fences. State prerequisites before
commands and the expected result after them. Use descriptive link text; define
unfamiliar terms for the audience. Keep warnings specific and actionable.

Remove generic introductions, marketing adjectives, artificial enthusiasm,
repeated conclusions, excessive bold/admonitions/emoji and unsupported claims.
Prefer an exact behavior over “seamlessly integrates”, “powerful and robust”,
“unlock the full potential”, or “game-changing”. Do not fill missing facts with
plausible prose. A future feature belongs in a clearly marked roadmap.

For documentation maintenance compare changed source paths and public behavior
against the pages describing them. Check command examples, defaults, navigation,
redirects, screenshots and dependency versions. Git timestamps or commit order
can suggest drift, but shallow history and renamed paths limit conclusions.
A successful build cannot prove documentation matches implementation.
Report concrete mismatches with source evidence and fix the source documents.

Organize learning/tasks/reference/explanation using [architecture](architecture.md).
Use a table for comparable fields; a short procedure for sequential actions;
a diagram only when it clarifies relationships. Consolidate duplicated facts at
a stable reference and link to it. Preserve useful project terminology and style.

Guidance adapted in original wording from the Google developer documentation
style guide (https://developers.google.com/style), Microsoft Writing Style Guide
(https://learn.microsoft.com/en-us/style-guide/welcome/) and Diátaxis
(https://diataxis.fr/). These links are optional background; this skill's workflows
remain available offline. No external skill is bundled or required.
