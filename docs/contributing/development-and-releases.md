---
icon: lucide/code-2
---

# Development and releases

The release helper lives in this repository; it is not an installed DeltaDocs
command. It verifies the current working files, including staged, unstaged and
nonignored untracked changes and deletions. You can check or prepare a version
on any branch without committing first.

## Install the tools

Use Git and uv **0.13.12** on macOS or Linux. Install both supported check
interpreters:

```sh
uv python install 3.11 3.14
```

The helper runs pinned git-cliff **2.14.2** and twine **7.0.0** through uv.
Build dependencies are constrained in `scripts/release-build-constraints.txt`.
Version preparation preserves locked dependency versions. Update dependencies
separately if the lockfile needs dependency changes.

## Check the current work

```sh
uv run --no-project python scripts/release.py
```

This copies working files into a temporary directory, validates package, lock
and skill consistency, and runs on Python **3.11 and 3.14 in parallel**. Each
interpreter gets a separate source snapshot, environment and build directories;
both must pass before preparation or publication can proceed. Each runs:

- A fresh `uv sync --locked` and the complete unittest suite.
- The documentation build with `--strict`.
- Wheel and source distribution builds, metadata verification and strict twine checks.
- A wheel rebuilt from the source distribution.
- Installed-package smoke tests for both wheels in isolated environments using
  locked runtime dependencies. These cover builds, exports, preview, migration
  and skill installation.

The working files and Git index are left unchanged. Build outputs and virtual
environments stay in the temporary directory and are removed afterward. Commands
have closed stdin, so tests cannot wait for an interactive answer. Progress is
shown as brief check stages by default. Add `-v` or `--verbose` to any mode to
show commands and detailed output:

```sh
uv run --no-project python scripts/release.py --verbose
uv run --no-project python scripts/release.py 2.3.1 -v
```

The main log is `.cache/release-checks/release.log`. Full interpreter output is
kept in `release-python-3.11.log` and `release-python-3.14.log` in the same
directory, including when a check fails in the default quiet mode. Dependency and font
downloads can still require network access. Local checks do not query GitHub or PyPI.

## Prepare a version

```sh
uv run --no-project python scripts/release.py 2.3.1
```

Use stable `MAJOR.MINOR.PATCH`, optionally prefixed with `v`. The requested
version cannot be lower than `pyproject.toml` and cannot already have a local
`vVERSION` or legacy `VERSION` tag. The same current version can be prepared
again while its tag is unused. Check-only mode also works on tagged versions.

The helper prepares the candidate in the temporary copy before running checks.
Only after all checks pass does it apply the validated version changes to the
working tree:

- Package version and `uv.lock`.
- Bundled skill version, DeltaDocs compatibility version and compatibility text.
- Generated repository skill files and their manifest hashes.
- The version section in the documentation changelog.

It does not stage, commit, tag or push. Review with `git diff`; staged changes
remain staged as before. If checks fail, no preparation changes are copied back.
If working files or HEAD change while checks run, preparation stops; rerun using
the updated files. Only one release helper can run per checkout at a time.

### Changelog regeneration

The helper uses git-cliff to group **committed** changes through HEAD since the
highest preceding stable tag reachable from HEAD. Uncommitted edits are tested
but do not become changelog entries. Release housekeeping commits (`version:`
and `chore(release):`) and merge subjects are omitted. An empty range produces
a “No committed changes” entry instead of blocking preparation.

Rerunning an unused version replaces that version's section and preserves other
versions. To include a new code change in the notes, commit the change, then run
the same preparation command again. Write descriptive commit subjects; the
helper does not generate editorial release prose. Notes can be edited before
publishing, but another versioned preparation regenerates the target section.

## Commit, tag and push

```sh
uv run --no-project python scripts/release.py 2.3.1 --publish
# Short form:
uv run --no-project python scripts/release.py 2.3.1 -p
```

This performs the same preparation and checks, then **commits all nonignored
working changes**, including deletions and untracked files. There is no further
confirmation prompt. Use this flag only when all current changes belong in the
release. Publish mode also requires [GitHub CLI](https://cli.github.com/),
authenticated with `gh auth login` and write access to the repository. Check-only
and version preparation do not require GitHub CLI. The command:

1. Requires origin's primary branch (`master` in this repository), no unfinished
   merge/rebase/cherry-pick/revert, an accessible origin, an absent remote version
   tag, and a branch that is not behind or diverged from origin. It checks GitHub
   authentication, write access and that no release or draft already uses the
   version. Origin must have one push URL on github.com; renamed repositories
   are resolved to their canonical name.
2. Prepares and verifies the candidate, then applies its version changes.
3. Stages all changes and commits with the exact message `version: 2.3.1`.
4. Confirms hooks did not change the validated content and creates annotated tag
   `v2.3.1` on that commit.
5. Pushes the branch and that tag together with `git push --atomic`, without force.
6. Creates and publishes a stable GitHub Release for that existing tag, using
   the version's changelog section as its release notes. This activates the
   existing PyPI and documentation workflows automatically.

A failed push keeps the local commit and tag and prints the exact retry command.
Inspect and fix the remote issue before retrying that push; rerunning preparation
will reject the existing tag. A hook failure or mutation stops before tagging;
inspect the preserved commit/index and rerun checks after resolving it. The
helper never deletes or moves tags or resets your changes.

If GitHub Release creation fails after the push, the branch and tag remain
published. Notes are saved as `.cache/release-checks/notes-vVERSION.md`. The
error prints commands to inspect the release and retry creation if it does not
exist. Inspect first: a request can succeed remotely even if its response is
lost. Do not remove the tag or rerun version preparation to retry this step.

The script does not wait for Actions or upload to PyPI directly. PyPI publication
still depends on the shared GitHub checks passing and the `pypi` environment's
existing permissions and approval rules. Local checks cannot prove trusted
publishing configuration, service availability or future CI execution will
succeed.

## GitHub workflows

`tests.yml` is a reusable `workflow_call` workflow. It runs the same
`scripts/check_release.py` helper on Python 3.11 and 3.14. An always-running
`all-checks-passed` job requires the entire matrix to succeed; failures,
cancellations and skipped checks do not pass. Python 3.14 uploads the validated
wheel and source distribution as the current run's `dist` artifact.

The existing workflows call it independently:

- **DeltaDocs** (`deltadocs.yml`) retains its push, pull request, manual and
  published-release triggers. Its existing gate permits Pages publication only
  when the current package version has a published stable GitHub Release. It
  requests a Pages artifact from the shared checks when eligible, then deploys
  after those checks succeed. Feature-branch pushes retain the existing gate
  behavior; pull requests run checks without deployment.
- **Publish to PyPI** (`publish.yml`) retains its published-release trigger and
  `pypi` environment. Shared checks explicitly check out the release tag and
  require it to equal `v` plus the package version. The publish job downloads
  that run's `dist` artifact and uses uv trusted publishing.

The old release-preflight workflow, remote proof artifacts and workflow-watching
release coordinator are removed. Publishing does not depend on older release
assets. Existing release tags, GitHub drafts and old local release state are not
modified by the new helper.

For an individual interpreter or CI artifact output, the shared helper can also
be called directly:

```sh
uv run --no-project python scripts/check_release.py --python 3.11
uv run --no-project python scripts/check_release.py --python 3.14 --output /tmp/deltadocs-dist
```

Unlike `release.py`, this low-level helper builds directly in its source directory;
use `release.py` for isolated everyday verification. Artifact output must be empty.
