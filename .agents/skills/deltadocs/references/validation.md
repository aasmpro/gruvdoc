# Validate and review

Run `deltadocs build --strict` using the project's environment and config.
Use `--config-file PATH` for an alternate config; build --help lists engine flags.
Use serve for preview, not production output or strict validation: serve --strict
is unsupported in the pinned engine. Do not turn off validation to conceal errors.

Review source-to-output behavior: relative page links and anchors, navigation,
assets, code examples, search, excluded/draft content, URLs and llms outputs.
Run representative documented commands, API examples and project-specific checks.
External URL reachability is separate from build checks. Use only authorized
network access and do not claim remote links were checked if they were not.

Theme changes require rendered checks in light/dark modes, mobile layout and
keyboard behavior. Exercise mode-specific schemes, independent code palettes,
zero and partial tints, and site/diagram border inheritance when affected. Check
tab code and line-number gutters, sortable tables, collapsed admonitions, and
rapid Mermaid mode switches (no page reload, lost scroll, or stale render); see [accessibility](accessibility.md). Inspect generated files
to diagnose but fix the Markdown/config/template/CSS sources.

In DeltaDocs development run:

```sh
uv run python -m unittest discover -s tests -v
uv run deltadocs build --strict
uv build --no-sources
```

Use tests/smoke_wheel.py in an isolated wheel environment to verify actual
packaging. Keep bundled skill metadata and references in sync with features and
package requirements. Review all relative skill links, templates and resources.
See the repository's evaluation scenarios for separate model task assessments;
automated tests do not establish agent performance.

Finish with the changed files/behavior, commands executed and outcomes,
unresolved issues and checks skipped with reasons. Never claim a successful build
or an accessibility audit without running it.
