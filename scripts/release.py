"""Verify, prepare a version, or commit/tag/push and publish a GitHub Release."""

import argparse
import json
import os
import re
import shlex
import stat
import sys
import tempfile
import tomllib
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import new as new_hash
from pathlib import Path

from check_release import verify as verify_python
from release_support import (
    CHANGELOG,
    CLIFF,
    PYTHONS,
    SKILL,
    UV,
    GitHub,
    ReleaseError,
    Runner,
    check_versions,
    project_version,
    refresh_skill,
    release_lock,
    semver,
)


def files(runner):
    """Read working files, including untracked files, without reading index content."""
    names = runner.git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    result = {}
    for name in set(names.split("\0")) - {""}:
        relative = Path(name)
        if (
            relative.is_absolute()
            or ".." in relative.parts
            or relative.parts[0] == ".git"
        ):
            raise ReleaseError(f"Unsafe source path: {name}")
        path = runner.root / relative
        if any(
            parent.is_symlink()
            for parent in path.parents
            if parent != runner.root and runner.root in parent.parents
        ):
            raise ReleaseError(f"Source has a symlink parent: {name}")
        if path.is_symlink():
            target = os.readlink(path)
            if Path(target).is_absolute():
                raise ReleaseError(
                    f"Source symlink must be relative for isolation: {name}"
                )
            if (
                not (path.parent / target)
                .resolve()
                .is_relative_to(runner.root.resolve())
            ):
                raise ReleaseError(f"Source symlink leaves checkout: {name}")
            result[name] = ("link", target, 0)
        elif path.is_file():
            result[name] = (
                "file",
                path.read_bytes(),
                stat.S_IMODE(path.stat().st_mode),
            )
        elif path.exists():
            raise ReleaseError(f"Expected a file, not a directory/submodule: {name}")
    return result


def write_files(root, content):
    for name, (kind, data, mode) in content.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.unlink(missing_ok=True)
        if kind == "link":
            path.symlink_to(data)
        else:
            path.write_bytes(data)
            path.chmod(mode)


def snapshot_files(root):
    """Only source is present before checks; outputs are never copied back."""
    return {
        p.relative_to(root).as_posix(): (
            ("link", os.readlink(p), 0)
            if p.is_symlink()
            else ("file", p.read_bytes(), stat.S_IMODE(p.stat().st_mode))
        )
        for p in root.rglob("*")
        if p.is_file() or p.is_symlink()
    }


def verify(runner):
    """Run each interpreter against its own copy of the prepared candidate."""
    content = snapshot_files(runner.root)
    failures = {}
    with tempfile.TemporaryDirectory(prefix="deltadocs-matrix-") as temporary:
        workers = {}
        for python in PYTHONS:
            root = Path(temporary) / python
            root.mkdir()
            write_files(root, content)
            log = None
            if runner.log:
                parent = Path(runner.log)
                log = parent.with_name(f"{parent.stem}-python-{python}{parent.suffix}")
                with parent.open("a") as stream:
                    stream.write(f"Python {python} log: {log}\n")
            workers[python] = Runner(
                root, log, verbose=runner.verbose, label=f"Python {python}"
            )
        print("Running Python 3.11 and 3.14 checks in parallel...", flush=True)
        with ThreadPoolExecutor(max_workers=len(workers)) as executor:
            futures = {
                executor.submit(verify_python, worker, (python,)): python
                for python, worker in workers.items()
            }
            for future in as_completed(futures):
                python = futures[future]
                try:
                    future.result()
                    # Check worker sources, not build outputs, before accepting it.
                    for name, entry in content.items():
                        path = workers[python].root / name
                        actual = (
                            ("link", os.readlink(path), 0)
                            if path.is_symlink()
                            else (
                                "file",
                                path.read_bytes(),
                                stat.S_IMODE(path.stat().st_mode),
                            )
                        )
                        if actual != entry:
                            raise ReleaseError(
                                f"Checks modified candidate source: {name}"
                            )
                    print(f"Python {python}: passed", flush=True)
                except (ReleaseError, OSError, ValueError, KeyError) as error:
                    log = workers[python].log
                    failures[python] = f"Python {python}: {error}" + (
                        f"\nLog: {log}" if log else ""
                    )
                    print(f"Python {python}: failed", flush=True)
        if failures:
            raise ReleaseError(
                "\n".join(failures[python] for python in PYTHONS if python in failures)
            )


def eligible(runner, value):
    version = ".".join(map(str, semver(value)))
    if semver(version) < semver(project_version(runner.root)):
        raise ReleaseError(
            "Requested version is lower than the current package version."
        )
    tags = runner.git("tag", "--list").splitlines()
    if version in tags or f"v{version}" in tags:
        raise ReleaseError(
            f"Version {version} already has a local tag. Choose an unused version."
        )
    return version


def update_changelog(root, version, notes):
    path = root / CHANGELOG
    text = path.read_text()
    section = f"## v{version}\n\n{notes.strip()}\n\n"
    pattern = rf"^## v{re.escape(version)}\s*\n.*?(?=^## v|\Z)"
    if re.search(pattern, text, re.MULTILINE | re.DOTALL):
        text = re.sub(
            pattern, lambda _: section, text, count=1, flags=re.MULTILINE | re.DOTALL
        )
    else:
        match = re.search(r"^## v", text, re.MULTILINE)
        index = match.start() if match else len(text)
        text = text[:index].rstrip() + "\n\n" + section + text[index:]
    path.write_text(text.rstrip() + "\n")


def changelog(runner, version):
    tags = []
    for tag in runner.git("tag", "--merged", "HEAD").splitlines():
        try:
            if semver(tag) < semver(version):
                tags.append(tag)
        except ReleaseError:
            pass
    base = max(tags, key=semver) if tags else None
    revision = f"{base}..HEAD" if base else "HEAD"
    if not runner.git("rev-list", revision):
        return "No committed changes since the preceding release."
    remote = runner.git("remote", "-v")
    match = re.search(r"github\.com[:/]([^\s]+?)(?:\.git)?(?:\s|$)", remote)
    repository = match[1] if match else "aasmpro/deltadocs"
    notes = runner.run(
        "uv",
        "tool",
        "run",
        "--from",
        f"git-cliff=={CLIFF}",
        "git-cliff",
        "--config",
        runner.root / "scripts/cliff.toml",
        "--no-exec",
        "--offline",
        "--github-repo",
        repository,
        "--tag",
        f"v{version}",
        revision,
    )
    return notes or "No user-facing committed changes since the preceding release."


def dependency_versions(root):
    data = tomllib.loads((root / "uv.lock").read_text())
    return sorted(
        (p["name"], p["version"], json.dumps(p["source"], sort_keys=True))
        for p in data["package"]
        if p["name"] != "deltadocs"
    )


def prepare(runner, version, notes):
    root = runner.root
    dependencies = dependency_versions(root)
    runner.run("uv", "version", version, "--no-sync")
    runner.run("uv", "lock", "--python", "3.11")
    if dependency_versions(root) != dependencies:
        raise ReleaseError(
            "Version preparation changed dependencies; update the lockfile separately."
        )
    path = root / SKILL / "SKILL.md"
    text = re.sub(
        r"(Bundled for DeltaDocs )[\d.]+( with )",
        rf"\g<1>{version}\2",
        path.read_text(),
    )
    for key in ("version", "deltadocs-version"):
        text = re.sub(
            rf'(^  {key}: )"[^"]+"', rf'\g<1>"{version}"', text, flags=re.MULTILINE
        )
    path.write_text(text)
    refresh_skill(root, version)
    update_changelog(root, version, notes)
    check_versions(root)


def publish_preflight(runner, version):
    branch = runner.git("branch", "--show-current")
    # Use Git's remote HEAD, without requiring the GitHub CLI or API.
    heads = runner.git("ls-remote", "--symref", "origin", "HEAD")
    match = re.search(r"^ref: refs/heads/(.+)\tHEAD$", heads, re.MULTILINE)
    if not match or branch != match[1]:
        raise ReleaseError(
            "--publish requires the origin primary branch (master/main)."
        )
    for operation in (
        "MERGE_HEAD",
        "rebase-merge",
        "rebase-apply",
        "CHERRY_PICK_HEAD",
        "REVERT_HEAD",
    ):
        if (runner.root / runner.git("rev-parse", "--git-path", operation)).exists():
            raise ReleaseError(f"Finish the active Git operation first: {operation}")
    if runner.git(
        "ls-remote", "--tags", "origin", f"refs/tags/v{version}", f"refs/tags/{version}"
    ):
        raise ReleaseError(f"Version {version} already has a remote tag.")
    runner.git("fetch", "--no-tags", "origin", f"refs/heads/{branch}")
    try:
        runner.git("merge-base", "--is-ancestor", "FETCH_HEAD", "HEAD")
    except ReleaseError as error:
        raise ReleaseError(
            "Primary branch is behind or diverged from origin; reconcile it first."
        ) from error
    return branch


def github_preflight(runner, version):
    """Resolve origin explicitly so gh cannot select an unrelated repository."""
    urls = runner.git("remote", "get-url", "--push", "--all", "origin").splitlines()
    match = re.fullmatch(
        r"(?:git@github\.com:|https://github\.com/|ssh://git@github\.com/)([^/\s]+/[^/\s]+?)(?:\.git)?/?",
        urls[0] if len(urls) == 1 else "",
    )
    if not match:
        raise ReleaseError("--publish requires one origin push URL on github.com.")
    runner.run("gh", "auth", "status", "--hostname", "github.com")
    repository = json.loads(
        runner.run(
            "gh", "repo", "view", match[1], "--json", "nameWithOwner,viewerPermission"
        )
    )
    if repository["viewerPermission"] not in ("ADMIN", "MAINTAIN", "WRITE"):
        raise ReleaseError(
            "GitHub authentication needs write access to the release repository."
        )
    name = repository["nameWithOwner"]
    if GitHub(runner, name).release(f"v{version}") is not None:
        raise ReleaseError(
            f"GitHub Release v{version} already exists, possibly as a draft. Inspect it first."
        )
    return name


def create_github_release(runner, repository, version, changelog_text):
    match = re.search(
        rf"^## v{re.escape(version)}\s*\n(.*?)(?=^## v|\Z)",
        changelog_text,
        re.MULTILINE | re.DOTALL,
    )
    if not match or not match[1].strip():
        raise ReleaseError(f"Missing release notes for v{version}.")
    directory = (
        Path(runner.log).parent
        if runner.log
        else runner.root
        / runner.git("rev-parse", "--git-path", "deltadocs-release-notes")
    )
    notes_file = directory / f"notes-v{version}.md"
    command = [
        "gh",
        "release",
        "create",
        f"v{version}",
        "--repo",
        repository,
        "--verify-tag",
        "--draft=false",
        "--prerelease=false",
        "--title",
        f"v{version}",
        "--notes-file",
        str(notes_file),
    ]
    try:
        directory.mkdir(parents=True, exist_ok=True)
        notes_file.write_text(match[1].strip() + "\n")
        return runner.run(*command)
    except (ReleaseError, OSError) as error:
        raise ReleaseError(
            f"{error}\nBranch and tag were pushed and are preserved. Inspect the release first:\n"
            f"{shlex.join(['gh', 'release', 'view', f'v{version}', '--repo', repository])}\n"
            f"If it was not created, retry without rerunning version preparation:\n{shlex.join(command)}\n"
            f"Release notes: {notes_file}"
        ) from error


def apply_changes(runner, original, candidate):
    if files(runner) != original:
        raise ReleaseError(
            "Working files changed during checks; rerun with the latest changes."
        )
    changed = {
        n
        for n in original.keys() | candidate.keys()
        if original.get(n) != candidate.get(n)
    }
    try:
        for name in changed:
            path = runner.root / name
            if path.exists() or path.is_symlink():
                path.unlink()
            if name in candidate:
                write_files(runner.root, {name: candidate[name]})
    except OSError:
        for name in changed:
            (runner.root / name).unlink(missing_ok=True)
            if name in original:
                write_files(runner.root, {name: original[name]})
        raise


def require_matching_tree(runner, tree, expected):
    """Git clean filters and EOL conversion must not alter validated bytes."""
    algorithm = runner.git("rev-parse", "--show-object-format")
    blobs = {}
    for name, (kind, data, mode) in expected.items():
        if kind == "link":
            data, git_mode = os.fsencode(data), "120000"
        else:
            git_mode = "100755" if mode & stat.S_IXUSR else "100644"
        header = f"blob {len(data)}\0".encode()
        oid = new_hash(algorithm, header + data, usedforsecurity=False).hexdigest()
        blobs[name] = (git_mode, "blob", oid)
    actual = {}
    for entry in runner.git("ls-tree", "-r", "-z", tree).split("\0"):
        if entry:
            metadata, name = entry.split("\t", 1)
            actual[name] = tuple(metadata.split())
    if actual != blobs:
        raise ReleaseError(
            "Staged tree differs from validated files (check Git filters and file modes). No commit or tag created."
        )


def publish(runner, version, branch, expected, head):
    if files(runner) != expected or runner.git("rev-parse", "HEAD") != head:
        raise ReleaseError(
            "Source or HEAD changed after validation; rerun before publishing."
        )
    publish_preflight(runner, version)
    runner.git("add", "-A")
    runner.git("diff", "--exit-code")
    tree = runner.git("write-tree")
    require_matching_tree(runner, tree, expected)
    runner.git("commit", "--allow-empty", "-m", f"version: {version}")
    commit = runner.git("rev-parse", "HEAD")
    if (
        files(runner) != expected
        or runner.git("status", "--porcelain=v1", "--untracked-files=all")
        or runner.git("rev-parse", "HEAD^{tree}") != tree
        or runner.git("rev-parse", "HEAD^") != head
        or runner.git("branch", "--show-current") != branch
        or runner.git("log", "-1", "--format=%s%n%b") != f"version: {version}"
    ):
        raise ReleaseError(
            "Commit hooks or concurrent edits changed validated content. Commit preserved; inspect and rerun."
        )
    runner.git("tag", "-a", f"v{version}", commit, "-m", f"v{version}")
    try:
        runner.git(
            "push",
            "--atomic",
            "origin",
            f"{commit}:refs/heads/{branch}",
            f"refs/tags/v{version}",
        )
    except ReleaseError as error:
        raise ReleaseError(
            f"{error}\nCommit and tag preserved. After inspecting origin, retry:\n"
            f"git push --atomic origin {commit}:refs/heads/{branch} refs/tags/v{version}"
        ) from error


def execute(runner, value=None, publishing=False):
    if publishing and not value:
        raise ReleaseError("--publish requires a version.")
    version = eligible(runner, value) if value else None
    print(f"Preparing {version}..." if version else "Verifying project...", flush=True)
    branch = publish_preflight(runner, version) if publishing else None
    repository = github_preflight(runner, version) if publishing else None
    head = runner.git("rev-parse", "HEAD")
    original = files(runner)
    if runner.run("uv", "--version").split()[1] != UV:
        raise ReleaseError(f"Release checks require uv {UV}.")
    notes = changelog(runner, version) if version else None
    with tempfile.TemporaryDirectory(prefix="deltadocs-release-") as temporary:
        root = Path(temporary)
        write_files(root, original)
        snapshot = Runner(root, runner.log, verbose=runner.verbose)
        if version:
            prepare(snapshot, version, notes)
        candidate = snapshot_files(root)
        verify(snapshot)
        # Checks may create ignored outputs; ensure original candidate files survived.
        for name, entry in candidate.items():
            path = root / name
            actual = (
                ("link", os.readlink(path), 0)
                if path.is_symlink()
                else ("file", path.read_bytes(), stat.S_IMODE(path.stat().st_mode))
            )
            if actual != entry:
                raise ReleaseError(f"Checks modified candidate source: {name}")
        if runner.git("rev-parse", "HEAD") != head or files(runner) != original:
            raise ReleaseError("Working files or HEAD changed during checks; rerun.")
        if version:
            eligible(runner, version)
            apply_changes(runner, original, candidate)
    if publishing:
        publish(runner, version, branch, candidate, head)
        print(
            f"Pushed {branch} and v{version}. Publishing GitHub Release...", flush=True
        )
        url = create_github_release(
            runner, repository, version, candidate[str(CHANGELOG)][1].decode()
        )
        print(
            f"Published GitHub Release: {url}\nGitHub verification and PyPI publication run automatically."
        )
    elif version:
        print(f"Prepared {version}. Changes remain uncommitted; review with git diff.")
    else:
        print("Verification passed. Working files and index were left unchanged.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", nargs="?")
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="show commands and detailed check output",
    )
    parser.add_argument(
        "-p",
        "--publish",
        action="store_true",
        help="commit ALL changes, push the branch and tag, and publish a GitHub Release",
    )
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    logs = root / ".cache/release-checks"
    logs.mkdir(parents=True, exist_ok=True)
    runner = Runner(root, logs / "release.log", verbose=args.verbose)
    try:
        with release_lock(logs):
            execute(runner, args.version, args.publish)
    except (ReleaseError, OSError, ValueError, KeyError) as error:
        print(f"Release stopped: {error}\nLog: {runner.log}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
