---
icon: lucide/code-2
---

# Development and releases

Run the usual development checks from the repository root:

```sh
uv sync --locked
uv run --locked python -m unittest discover -s tests -v
uv run --locked deltadocs build --strict
uv build --no-sources --build-constraint scripts/release-build-constraints.txt
```

## Prepare a release

The release command lives only in this repository. It does not add a command to
installed DeltaDocs projects.

On macOS or Linux, install Git, [GitHub CLI](https://cli.github.com/), and uv **0.13.12**, authenticate
with `gh auth login`, and install the two check interpreters:

```sh
uv python install 3.11 3.14
```

The command runs pinned git-cliff and twine through `uv tool run`; global
installations are unnecessary. Build dependencies are constrained in
`scripts/release-build-constraints.txt`. Review and update those pins deliberately,
separately from preparing a release.

Commit all changes, including the release tooling, before running:

```sh
uv run --no-project python scripts/release.py 2.3.0
```

Replace `2.3.0` with the intended stable version. An optional `v` prefix is
accepted. Prereleases and build suffixes are not supported. The version must be
higher than the package version and existing stable tags, and unused on GitHub
and PyPI. The command requires the default branch, rejects unfinished Git
operations and any staged, unstaged, or untracked changes, and checks that the
branch is not behind or diverged from origin.

Preparation updates the package, lockfile, bundled skill, and generated local
skill to the same version. It keeps existing dependency versions and adds the
release's section to the documentation changelog. Earlier release notes remain
intact. git-cliff groups commit subjects since the preceding release tag and adds
commit links; vague commit subjects produce vague notes. To supply better notes,
use a file containing the section body, optionally with `###` group headings:

```sh
uv run --no-project python scripts/release.py 2.3.0 --notes-file /path/to/notes.md
```

Keep an untracked notes file outside the checkout so the clean-tree check passes.
The command automatically commits the generated files as `chore(release): v2.3.0`.
It then runs tests, a strict documentation build, distribution metadata checks,
and installed-wheel smoke builds on Python 3.11 and 3.14. A wheel rebuilt from
the source distribution receives the same smoke checks. Fresh environments and
output directories prevent existing installations or old wheels from masking
problems.

After local checks pass, the command **pushes the preparation commit to the
default branch** and runs the GitHub preflight on that exact commit. Both Ubuntu
matrix jobs must pass. Preflight uploads the checked distributions but does not
deploy or publish anything.

The final prompt shows the release commit, changed files, complete notes, and
preflight link. Type the exact tag, such as `v2.3.0`, to continue. There is no
non-interactive approval flag. Declining keeps the preparation commit and creates
no new tag or release.

After approval, the command creates an annotated tag, pushes it, creates a draft
GitHub Release, attaches the validated distributions and evidence, and publishes
the Release. `publish.yml` verifies and uploads those same distribution bytes
through PyPI Trusted Publishing. The command watches publishing, compares
PyPI filenames and checksums with the validated files, and reports documentation
deployment separately.

## Validate without publishing

On clean, committed code:

```sh
uv run --no-project python scripts/release.py --check
```

This runs the shared local verifier without changing versions, creating commits,
pushing, tagging, or publishing. It requires the same Python interpreters and uv
version as a release. GitHub preflight calls `scripts/check_release.py` with one
matrix interpreter and an artifact directory outside the checkout.

## Recover from a failure

The command stops at the failed step, preserves completed work, and records logs
and progress under the Git common directory's `deltadocs-release/` directory.
Only one release command may run per local repository at a time.

Before a tag exists, fix the problem, commit all changes, and resume:

```sh
uv run --no-project python scripts/release.py --resume 2.3.0
```

Resume accepts the already prepared version. Code changes require fresh checks;
they do not require deleting tags because validation happens before tagging.
Use `--notes-file` again to replace the notes override. Failed preparation can
leave version files changed; inspect and commit or restore them before retrying.
The command never automatically resets or stashes your work.

After a tag exists, resume uses a temporary checkout of its commit, even if the
default branch has advanced. It completes missing draft assets or publication
steps and reruns failed publishing jobs. Existing assets must match exactly;
they are never overwritten. A code fix after tagging requires a newer release.
Do not move or delete the existing release tag.

Actions artifacts are retained for 30 days. Before tagging, expired artifacts
require another preflight. After tagging, the Release retains the validated ZIP
and distributions; the annotated tag records the ZIP's checksum and preflight
identifiers. Recovery can verify that checksum after the original artifact
expires. The successful preflight workflow record must remain available. Missing
or conflicting evidence requires explicit inspection and repair; resume never
silently rebuilds a tagged release. A new clone can recover a tagged release
from its remote evidence; an untagged preparation needs its local state file.

## GitHub setup and documentation publication

Merge these repository workflows onto the default branch before the first
automated release. The authenticated maintainer needs permission to push the
default branch and tags, dispatch/read Actions runs, and create Releases. A
protected branch that requires pull requests must be handled through its review
process before this direct-push release flow can be used.

Configure PyPI Trusted Publishing for the repository, **`publish.yml`**, and the
**`pypi`** environment. Keep required environment reviewers if release approval
is needed. No PyPI token is stored locally. Passing preflight cannot establish
that publishing permissions, environment approvals, or external services will
succeed; publishing failures remain resumable.

The repository Pages workflow builds pull requests and checks Python 3.11 and
3.14. It deploys ordinary default-branch documentation changes only when the
package version already has a published GitHub Release. A new candidate version
suppresses deployment until final confirmation publishes its Release. That event
builds and deploys documentation from the tagged commit. Select GitHub Actions
as the Pages source and configure the published URL.

Pages and PyPI are separate workflows. The command watches both and reports
a documentation failure after successful package publication explicitly. Resume
can retry the failed documentation job without uploading the package again. These release and
publication gates are repository maintenance tooling, not part of exported
DeltaDocs workflows.
