---
icon: lucide/terminal
---

# CLI

```sh
deltadocs --version
deltadocs export skill NEW_DIRECTORY
deltadocs skill install [--agent NAME | --all] [--copy]
deltadocs skill update [--agent NAME | --all] [--copy]
deltadocs skill status [--agent NAME | --all] [--json]
deltadocs skill remove [--agent NAME | --all]
```

Install/update/remove accept `--dry-run`, `--force`, `--directory PROJECT`, and
`--json`. Status accepts `--directory` and `--json`. Repeat `--agent` to select
multiple agents; it cannot be combined with `--all`. Help lists supported names.

Install defaults to Codex/shared. Update defaults to existing supported locations;
it fails when no installation exists. Status and remove default to all supported
locations. Export requires a new directory and copies all references/templates
without an installation manifest. It is portable but unmanaged.

`--dry-run` inspects conflicts and reports existing states without writes.
Successful status/plan output is a JSON array with path/state and, for managed
copies, version/changed-file details. Text output lists the same paths/states.
Successful mutation commands print resulting installation states; remove prints
the pre-removal states of selected paths. `--json` applies to successful results;
errors remain readable stderr with a nonzero exit status.

`--force` replaces/removes modified managed files. It never adopts unmanaged
installations, follows unexpected symlinks or deletes unrelated files. Review
changes before forcing. Managed updates stage all targets and roll back failed
replacements. Removal preflights every selected target, then deletes only recorded
files. An interrupted removal may need inspection before recovery.

States are missing, current, outdated, modified, linked, broken-link, unmanaged
or conflict. A linked alias's content state is reported by the shared entry.
Status itself exits successfully when it can report conflicts; callers should
inspect JSON states. Handled filesystem/config errors exit 1, parser usage errors
exit 2, and interactive cancellation exits 130.
