"""Prepare and publish a DeltaDocs release from a clean default-branch checkout."""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
import zipfile
from pathlib import Path
from uuid import uuid4

from check_release import verify
from release_ci import validate_artifact
from release_support import (
    CHANGELOG,
    CLIFF,
    LOCAL_SKILL,
    SKILL,
    UV,
    GitHub,
    ReleaseError,
    Runner,
    check_versions,
    digest,
    project_version,
    pypi_release,
    refresh_skill,
    release_lock,
    require_clean,
    semver,
    verify_pypi,
    write_json,
)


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
        index = match.start() if match else len(text.rstrip()) + 2
        text = text[:index].rstrip() + "\n\n" + section + text[index:]
    path.write_text(text.rstrip() + "\n")


def release_notes(root, version):
    text = (root / CHANGELOG).read_text()
    match = re.search(
        rf"^## v{re.escape(version)}\s*\n(.*?)(?=^## v|\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    if not match or not match[1].strip():
        raise ReleaseError(f"Missing release notes for v{version}.")
    return match[1].strip() + "\n"


def dependency_versions(root):
    data = tomllib.loads((root / "uv.lock").read_text())
    return sorted(
        (p["name"], p["version"], json.dumps(p["source"], sort_keys=True))
        for p in data["package"]
        if p["name"] != "deltadocs"
    )


def prepare(runner, state, notes_file=None):
    version, root = state["version"], runner.root
    previous_dependencies = dependency_versions(root)
    if project_version(root) != version:
        runner.run("uv", "version", version, "--no-sync")
    if dependency_versions(root) != previous_dependencies:
        raise ReleaseError(
            "Version preparation changed dependencies. Inspect the lockfile before continuing."
        )
    skill = root / SKILL / "SKILL.md"
    text = skill.read_text()
    text = re.sub(r"(Bundled for DeltaDocs )[\d.]+( with )", rf"\g<1>{version}\2", text)
    for key in ("version", "deltadocs-version"):
        text = re.sub(
            rf'(^  {key}: )"[^"]+"', rf'\g<1>"{version}"', text, flags=re.MULTILINE
        )
    skill.write_text(text)
    refresh_skill(root, version)
    if notes_file:
        notes = Path(notes_file).read_text()
        if re.search(r"^#{1,2} ", notes, re.MULTILINE):
            raise ReleaseError(
                "Notes must contain release content, without top-level/version headings."
            )
        state["notes_override"] = notes
    elif state.get("notes_override"):
        notes = state["notes_override"]
    else:
        notes = runner.run(
            "uv",
            "tool",
            "run",
            "--from",
            f"git-cliff=={CLIFF}",
            "git-cliff",
            "--config",
            root / "scripts/cliff.toml",
            "--no-exec",
            "--github-repo",
            state["repository"],
            "--tag",
            f"v{version}",
            f"{state['base_tag']}..HEAD",
        )
    if not notes.strip():
        raise ReleaseError(
            "No changelog entries. Supply --notes-file with release notes."
        )
    update_changelog(root, version, notes)
    check_versions(root)
    changed = runner.git("diff", "--name-only").splitlines()
    allowed = ("pyproject.toml", "uv.lock", str(CHANGELOG))
    if any(
        p not in allowed
        and not p.startswith((str(SKILL) + "/", str(LOCAL_SKILL) + "/"))
        for p in changed
    ):
        raise ReleaseError(
            "Unexpected files changed during preparation; inspect the working tree."
        )
    runner.git("add", "--", *allowed, str(SKILL), str(LOCAL_SKILL))
    if runner.git("diff", "--cached", "--name-only"):
        runner.git("commit", "-m", f"chore(release): v{version}")
    require_clean(runner)
    return runner.git("rev-parse", "HEAD")


class Release:
    def __init__(self, runner, directory):
        self.runner, self.directory = runner, directory
        remote = runner.git("remote", "get-url", "origin")
        match = re.fullmatch(
            r"(?:git@github\.com:|https://github\.com/|ssh://git@github\.com/)([^/]+/[^/]+?)(?:\.git)?",
            remote,
        )
        if not match:
            raise ReleaseError("origin must identify a GitHub.com repository.")
        info = json.loads(
            runner.run(
                "gh",
                "repo",
                "view",
                match[1],
                "--json",
                "nameWithOwner,defaultBranchRef",
            )
        )
        push_url = runner.git("remote", "get-url", "--push", "origin")
        if push_url != remote:
            raise ReleaseError(
                "origin fetch and push URLs differ; reconcile them before releasing."
            )
        self.repository = info["nameWithOwner"]
        self.branch = info["defaultBranchRef"]["name"]
        self.github = GitHub(runner, self.repository)
        self.state = None

    def save(self):
        write_json(self.directory / f"{self.state['version']}.json", self.state)

    def branch_ready(self):
        require_clean(self.runner)
        if self.runner.git("branch", "--show-current") != self.branch:
            raise ReleaseError(f"Releases require the default branch: {self.branch}.")
        self.runner.git("fetch", "origin", self.branch, "--tags")
        remote = self.remote_head()
        self.runner.git("merge-base", "--is-ancestor", remote, "HEAD")
        return self.runner.git("rev-parse", "HEAD")

    def remote_head(self):
        text = self.runner.git(
            "ls-remote", "--exit-code", "origin", f"refs/heads/{self.branch}"
        )
        return text.split()[0]

    def local_tag(self, tag):
        # show-ref returns 1 for an absent ref; do not hide other Git errors.
        result = subprocess.run(
            ["git", "show-ref", "--verify", "--quiet", f"refs/tags/{tag}"],
            check=False,
            cwd=self.runner.root,
        )
        if result.returncode not in (0, 1):
            raise ReleaseError("Could not inspect local release tag.")
        return (
            None
            if result.returncode
            else self.runner.git("rev-parse", f"{tag}^{{commit}}")
        )

    def remote_tag(self, tag):
        refs = self.runner.git(
            "ls-remote", "origin", f"refs/tags/{tag}", f"refs/tags/{tag}^{{}}"
        )
        if not refs:
            return None
        lines = refs.splitlines()
        return lines[-1].split()[0]

    def prerequisites(self):
        for executable in ("git", "uv", "gh"):
            if not shutil.which(executable):
                raise ReleaseError(f"Missing tool: {executable}")
        if self.runner.run("uv", "--version").split()[1] != UV:
            raise ReleaseError(f"Install uv {UV} before releasing.")
        self.runner.run("gh", "auth", "status", "--hostname", "github.com")
        for python in ("3.11", "3.14"):
            self.runner.run("uv", "python", "find", "--no-python-downloads", python)
        self.runner.run(
            "uv",
            "tool",
            "run",
            "--from",
            f"git-cliff=={CLIFF}",
            "git-cliff",
            "--version",
        )
        workflow = self.github.optional("actions/workflows/release-preflight.yml")
        if workflow is None:
            raise ReleaseError(
                f"GitHub cannot find the release preflight workflow in {self.repository}.\n"
                f"Push or merge .github/workflows/release-preflight.yml onto {self.branch} first.\n"
                f"For the direct-push flow, commit all changes and run: git push origin {self.branch}\n"
                "Then rerun the release command. If the file is already on GitHub, "
                "check Actions access and that the workflow is enabled."
            )
        if workflow["state"] != "active":
            raise ReleaseError(
                "Merge and enable the release preflight workflow on the default branch first."
            )
        info = self.github.api("")
        if not info.get("permissions", {}).get("push"):
            raise ReleaseError("GitHub push access is required.")

    def start(self, version):
        head = self.branch_ready()
        current = project_version(self.runner.root)
        if semver(version) <= semver(current):
            raise ReleaseError(
                f"New version {version} must be higher than {current}. Use --resume for a prepared release."
            )
        for tag in self.runner.git("tag", "--list").splitlines():
            if re.fullmatch(r"v?\d+\.\d+\.\d+", tag) and semver(tag) >= semver(version):
                raise ReleaseError(f"Choose a version newer than existing tag {tag}.")
        tag = f"v{version}"
        if self.remote_tag(tag) or self.github.release(tag) or pypi_release(version):
            raise ReleaseError(f"{tag} already exists remotely or on PyPI.")
        reachable = [
            tag
            for tag in self.runner.git("tag", "--merged", head).splitlines()
            if re.fullmatch(r"v?\d+\.\d+\.\d+", tag)
        ]
        if not reachable:
            raise ReleaseError("No previous stable release tag is reachable from HEAD.")
        base_tag = max(reachable, key=lambda tag: (semver(tag), tag.startswith("v")))
        self.state = {
            "format": 1,
            "version": version,
            "repository": self.repository,
            "branch": self.branch,
            "base_tag": base_tag,
            "base_sha": head,
        }
        self.save()

    def load(self, version):
        path = self.directory / f"{version}.json"
        if not path.exists():
            tag = f"v{version}"
            sha = self.local_tag(tag) or self.remote_tag(tag)
            if not sha:
                raise ReleaseError(
                    "No local preparation record or remote tag exists for this version."
                )
            # Our immutable annotated tag records evidence even if draft creation
            # failed before any release assets were attached.
            annotation = self.runner.git(
                "for-each-ref", "--format=%(contents)", f"refs/tags/{tag}"
            )
            run = re.search(r"^Release-Preflight-Run: (\d+)$", annotation, re.MULTILINE)
            artifact = re.search(
                r"^Release-Artifact-ID: (\d+)$", annotation, re.MULTILINE
            )
            if not run or not artifact:
                raise ReleaseError(
                    "Tag lacks automated release evidence; inspect it manually."
                )
            self.state = {
                "format": 1,
                "version": version,
                "repository": self.repository,
                "branch": self.branch,
                "sha": sha,
                "run_id": int(run[1]),
                "artifact_id": int(artifact[1]),
            }
        else:
            self.state = json.loads(path.read_text())
        if (
            self.state.get("format") != 1
            or self.state["version"] != version
            or self.state["repository"] != self.repository
            or self.state["branch"] != self.branch
        ):
            raise ReleaseError(
                "Preparation record belongs to a different release/repository/branch."
            )

    def preflight(self, sha):
        self.state["sha"] = sha
        self.state["request_id"] = uuid4().hex
        self.state.pop("run_id", None)
        self.state.pop("artifact_id", None)
        self.save()
        self.runner.git("push", "origin", f"{sha}:refs/heads/{self.branch}")
        self.runner.run(
            "gh",
            "workflow",
            "run",
            "release-preflight.yml",
            "--repo",
            self.repository,
            "--ref",
            self.branch,
            "-f",
            f"sha={sha}",
            "-f",
            f"request_id={self.state['request_id']}",
        )
        deadline = time.monotonic() + 120
        while time.monotonic() < deadline:
            runs = self.github.api(
                "actions/workflows/release-preflight.yml/runs?event=workflow_dispatch&per_page=100"
            )["workflow_runs"]
            matches = [
                r for r in runs if self.state["request_id"] in r["display_title"]
            ]
            if matches:
                self.state["run_id"] = matches[0]["id"]
                self.save()
                break
            time.sleep(2)
        else:
            raise ReleaseError(
                "Preflight dispatch is not visible yet. Resume to retry."
            )
        run_id = self.state["run_id"]
        self.runner.run(
            "gh",
            "run",
            "watch",
            str(run_id),
            "--repo",
            self.repository,
            "--exit-status",
            live=True,
        )
        self.github.check_run(run_id, sha, self.branch)
        artifacts = self.github.api(f"actions/runs/{run_id}/artifacts")["artifacts"]
        matches = [
            a for a in artifacts if a["name"] == "release-dist" and not a["expired"]
        ]
        if len(matches) != 1:
            raise ReleaseError(
                "Preflight did not produce exactly one available release artifact."
            )
        self.state["artifact_id"] = matches[0]["id"]
        self.save()

    def assets(self):
        """Use durable assets once a draft/release exists; otherwise download the run artifact."""
        state = self.state
        directory = Path(tempfile.mkdtemp(prefix="assets-", dir=self.directory))
        tag = f"v{state['version']}"
        release = self.github.release(tag)
        if release and any(a["name"] == "release-dist.zip" for a in release["assets"]):
            self.runner.run(
                "gh",
                "release",
                "download",
                tag,
                "--repo",
                self.repository,
                "--dir",
                directory,
                "--pattern",
                "release-dist.zip",
            )
        else:
            if release and not release["draft"]:
                raise ReleaseError(
                    "Published release archive is missing; explicit asset repair is required."
                )
            archive = directory / "release-dist.zip"
            # gh api binary output must never go through text decoding.
            with archive.open("wb") as stream:
                result = subprocess.run(
                    [
                        "gh",
                        "api",
                        "--hostname",
                        "github.com",
                        f"repos/{self.repository}/actions/artifacts/{state['artifact_id']}/zip",
                    ],
                    check=False,
                    cwd=self.runner.root,
                    stdout=stream,
                    stderr=subprocess.PIPE,
                )
            if result.returncode:
                raise ReleaseError(
                    "Validated artifact download failed. Before tagging, resume can run preflight again; "
                    "after tagging, missing validated bytes require explicit asset repair."
                )
        proof = {
            key: state[key]
            for key in ("version", "repository", "sha", "run_id", "artifact_id")
        }
        output = directory / "dist"
        files = validate_artifact(
            self.github, proof, directory / "release-dist.zip", output, self.branch
        )
        for name in files:
            shutil.copy2(output / name, directory / name)
        write_json(directory / "release-proof.json", proof)
        return directory, files

    def guard(self, sha):
        require_clean(self.runner)
        if (
            self.runner.git("rev-parse", "HEAD") != sha
            or self.remote_head() != sha
            or self.runner.git("branch", "--show-current") != self.branch
        ):
            raise ReleaseError(
                "Local HEAD or the default branch moved; revalidate before tagging."
            )

    def publish(self, directory, files):
        version, sha = self.state["version"], self.state["sha"]
        tag = f"v{version}"
        local, remote = self.local_tag(tag), self.remote_tag(tag)
        if any(value is not None and value != sha for value in (local, remote)):
            raise ReleaseError(
                "Existing release tag points at different code. Choose a newer version."
            )
        release = self.github.release(tag)
        if not release or release["draft"]:
            print(f"\nRelease {tag} at {sha}\n", flush=True)
            print(self.runner.git("show", "--stat", "--oneline", sha))
            print(release_notes(self.runner.root, version))
            print(
                f"Preflight: https://github.com/{self.repository}/actions/runs/{self.state['run_id']}"
            )
            if (
                not sys.stdin.isatty()
                or input(f"Type {tag} to tag and publish: ").strip() != tag
            ):
                raise ReleaseError(
                    "Release cancelled. Preparation is preserved; no further publication was performed."
                )
            if local is None and remote is None:
                self.guard(sha)
            if local is None:
                self.runner.git(
                    "tag",
                    "-a",
                    tag,
                    sha,
                    "-m",
                    f"{tag}\n\nRelease-Artifact-SHA256: {digest(directory / 'release-dist.zip')}\n"
                    f"Release-Preflight-Run: {self.state['run_id']}\n"
                    f"Release-Artifact-ID: {self.state['artifact_id']}",
                )
            if remote is None:
                self.runner.git("push", "origin", f"refs/tags/{tag}")
            notes = directory / "notes.md"
            notes.write_text(release_notes(self.runner.root, version))
            if not release:
                self.runner.run(
                    "gh",
                    "release",
                    "create",
                    tag,
                    "--repo",
                    self.repository,
                    "--verify-tag",
                    "--draft",
                    "--title",
                    tag,
                    "--notes-file",
                    notes,
                )
            # Reconcile asset uploads one by one after interrupted requests.
            release = self.github.release(tag)
            existing = {a["name"]: a for a in release["assets"]}
            for path in [
                directory / "release-dist.zip",
                directory / "release-proof.json",
                *(directory / name for name in files),
            ]:
                if path.name in existing:
                    remote_digest = existing[path.name].get("digest")
                    if remote_digest != "sha256:" + digest(path):
                        raise ReleaseError(
                            f"Existing release asset differs: {path.name}. Inspect the draft; assets are never overwritten."
                        )
                else:
                    self.runner.run(
                        "gh", "release", "upload", tag, path, "--repo", self.repository
                    )
            self.runner.run(
                "gh", "release", "edit", tag, "--repo", self.repository, "--draft=false"
            )
        self.watch_publish(sha, tag)
        verify_pypi(version, files)
        self.state["package_published"] = True
        self.save()
        print(
            f"Released: https://github.com/{self.repository}/releases/tag/{tag}\n"
            f"PyPI: https://pypi.org/project/deltadocs/{version}/"
        )
        try:
            self.watch_docs(sha, tag)
        except ReleaseError as error:
            raise ReleaseError(
                f"Package publication succeeded; documentation deployment needs attention.\n{error}"
            ) from error
        self.state["complete"] = True
        self.save()

    def watch_publish(self, sha, tag):
        return self.watch_workflow("publish.yml", sha, f"Publish {tag}")

    def watch_docs(self, sha, tag):
        return self.watch_workflow("deltadocs.yml", sha, f"Docs {tag}")

    def watch_workflow(self, workflow, sha, title):
        deadline = time.monotonic() + 120
        while time.monotonic() < deadline:
            runs = self.github.api(
                f"actions/workflows/{workflow}/runs?event=release&head_sha={sha}&per_page=100"
            )["workflow_runs"]
            runs = [
                r
                for r in runs
                if r["head_sha"] == sha
                and r["event"] == "release"
                and r["display_title"] == title
            ]
            if runs:
                run = runs[0]
                print(f"{title}: {run['html_url']}")
                if run["status"] == "completed" and run["conclusion"] != "success":
                    self.runner.run(
                        "gh",
                        "run",
                        "rerun",
                        str(run["id"]),
                        "--repo",
                        self.repository,
                        "--failed",
                    )
                self.runner.run(
                    "gh",
                    "run",
                    "watch",
                    str(run["id"]),
                    "--repo",
                    self.repository,
                    "--exit-status",
                    live=True,
                )
                return
            time.sleep(2)
        raise ReleaseError(
            f"Workflow {title} is not visible yet; inspect GitHub and resume."
        )

    def execute(self, version, resume=False, notes_file=None):
        self.prerequisites()
        if resume:
            require_clean(self.runner)
            self.runner.git("fetch", "origin", "--tags")
            self.load(version)
            tagged = self.local_tag(f"v{version}") or self.remote_tag(f"v{version}")
            if tagged:
                if self.state.get("sha") != tagged:
                    raise ReleaseError(
                        "Tagged release code differs from its preparation record."
                    )
                # Publishing recovery must remain possible after master advances.
                with tempfile.TemporaryDirectory(
                    prefix="deltadocs-tagged-"
                ) as temporary:
                    checkout = Path(temporary) / "checkout"
                    self.runner.git(
                        "worktree", "add", "--detach", str(checkout), tagged
                    )
                    original_runner, original_github = self.runner, self.github
                    try:
                        self.runner = Runner(checkout, original_runner.log)
                        self.github = GitHub(self.runner, self.repository)
                        directory, files = self.assets()
                        return self.publish(directory, files)
                    finally:
                        self.runner, self.github = original_runner, original_github
                        self.runner.git("worktree", "remove", "--force", str(checkout))
            head = self.branch_ready()
            if "base_sha" not in self.state:
                raise ReleaseError(
                    "Missing pre-tag preparation history; inspect local release state."
                )
            self.runner.git("merge-base", "--is-ancestor", self.state["base_sha"], head)
            if project_version(self.runner.root) != version:
                raise ReleaseError(
                    "Resumed preparation must already use the requested version."
                )
        else:
            self.start(version)
        if notes_file:
            self.state["notes_override"] = Path(notes_file).read_text()
            self.save()
        sha = prepare(self.runner, self.state, notes_file)
        if self.state.get("sha") != sha:
            self.state.pop("run_id", None)
            self.state.pop("artifact_id", None)
        self.state["sha"] = sha
        self.save()
        if self.state.get("local_verified_sha") != sha:
            verify(self.runner)
            self.state["local_verified_sha"] = sha
            self.save()
        available = None
        if (
            self.state.get("sha") == sha
            and self.state.get("run_id")
            and self.state.get("artifact_id")
        ):
            run = self.github.api(f"actions/runs/{self.state['run_id']}")
            if run["conclusion"] == "success" and run["head_sha"] == sha:
                available = self.github.optional(
                    f"actions/artifacts/{self.state['artifact_id']}"
                )
        if not available or available["expired"]:
            self.preflight(sha)
        else:
            self.github.check_run(self.state["run_id"], sha, self.branch)
        directory, files = self.assets()
        self.guard(sha)
        if (
            pypi_release(version)
            or self.github.release(f"v{version}")
            or self.remote_tag(f"v{version}")
        ):
            raise ReleaseError(
                "Release appeared during validation. Inspect it and resume rather than creating another."
            )
        self.publish(directory, files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", nargs="?")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate committed code without preparing or publishing",
    )
    parser.add_argument(
        "--resume",
        metavar="VERSION",
        help="Resume a recorded or remotely published release",
    )
    parser.add_argument(
        "--notes-file",
        type=Path,
        help="Use supplied release content instead of generated notes",
    )
    args = parser.parse_args()
    if sum((bool(args.version), bool(args.check), bool(args.resume))) != 1:
        parser.error("Choose VERSION, --check, or --resume VERSION")
    if args.check and args.notes_file:
        parser.error("--notes-file requires a release version")
    root = Path(__file__).resolve().parents[1]
    runner = Runner(root)
    version = args.resume or args.version
    try:
        if version:
            semver(version)
            version = version.removeprefix("v")
        gitdir = Path(runner.git("rev-parse", "--git-common-dir"))
        directory = (root / gitdir / "deltadocs-release").resolve()
        with release_lock(directory):
            runner.log = directory / f"{version or 'check'}.log"
            if args.check:
                verify(runner)
            else:
                # Refuse local dirt before any network/tool preparation.
                require_clean(runner)
                if args.notes_file and not args.notes_file.is_file():
                    raise ReleaseError("Notes file does not exist.")
                Release(runner, directory).execute(
                    version, bool(args.resume), args.notes_file
                )
    except (
        ReleaseError,
        OSError,
        ValueError,
        KeyError,
        zipfile.BadZipFile,
        KeyboardInterrupt,
    ) as error:
        print(f"\nRelease stopped: {error}", file=sys.stderr)
        if runner.log:
            print(f"Log: {runner.log}", file=sys.stderr)
        if version:
            resume = (
                "--resume "
                if "directory" in locals() and (directory / f"{version}.json").exists()
                else ""
            )
            print(
                f"After inspecting/fixing the issue, commit all changes and run:\n"
                f"uv run --no-project python scripts/release.py {resume}{version}",
                file=sys.stderr,
            )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
