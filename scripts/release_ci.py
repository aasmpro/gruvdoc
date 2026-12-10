"""Release artifact verification and the repository's Pages publication gate."""

import argparse
import json
import sys
import zipfile
from pathlib import Path

from release_support import (
    GitHub,
    ReleaseError,
    Runner,
    digest,
    project_version,
    verify_distributions,
)


def validate_artifact(github, proof, archive_path, target, branch):
    """Trust the GitHub artifact record and run, not the release asset manifest."""
    version = proof["version"]
    sha = proof["sha"]
    github.check_run(proof["run_id"], sha, branch)
    artifact = github.optional(f"actions/artifacts/{int(proof['artifact_id'])}")
    expected_digest = "sha256:" + digest(archive_path)
    if artifact is None:
        # The confirmed annotated tag retains the digest after artifact expiry.
        annotation = github.runner.git(
            "for-each-ref", "--format=%(contents)", f"refs/tags/v{version}"
        )
        required = (
            f"Release-Artifact-SHA256: {digest(archive_path)}",
            f"Release-Preflight-Run: {int(proof['run_id'])}",
            f"Release-Artifact-ID: {int(proof['artifact_id'])}",
        )
        if not all(line in annotation.splitlines() for line in required):
            raise ReleaseError(
                "Expired artifact lacks a matching digest in the confirmed release tag."
            )
    elif (
        artifact["name"] != "release-dist"
        or artifact["digest"] != expected_digest
        or artifact["workflow_run"]["id"] != int(proof["run_id"])
        or artifact["workflow_run"]["head_sha"] != sha
        or proof["repository"].lower() != github.repository.lower()
    ):
        raise ReleaseError(
            "Release archive does not match the trusted preflight artifact."
        )
    target = Path(target)
    target.mkdir(parents=True, exist_ok=True)
    if any(target.iterdir()):
        raise ReleaseError("Artifact verification output must be empty.")
    with zipfile.ZipFile(archive_path) as archive:
        names = archive.namelist()
        if (
            len(names) != 3
            or len(set(names)) != 3
            or "manifest.json" not in names
            or any(Path(name).name != name or "\\" in name for name in names)
        ):
            raise ReleaseError("Unexpected files or unsafe paths in release archive.")
        manifest = json.loads(archive.read("manifest.json"))
        if (
            manifest["sha"] != sha
            or manifest["version"] != version
            or manifest["repository"].lower() != github.repository.lower()
            or int(manifest["run_id"]) != int(proof["run_id"])
            or int(manifest["run_attempt"])
            != github.api(f"actions/runs/{int(proof['run_id'])}")["run_attempt"]
        ):
            raise ReleaseError("Release manifest does not describe this preflight run.")
        if set(names) != {"manifest.json", *manifest["files"]}:
            raise ReleaseError("Archive file list differs from the checked manifest.")
        for name in manifest["files"]:
            (target / name).write_bytes(archive.read(name))
    files = verify_distributions(target, version)
    if files != manifest["files"]:
        raise ReleaseError("Distribution checksums differ from the checked manifest.")
    return files


def pages_allowed(github, root, tag=None):
    version = project_version(root)
    expected = f"v{version}"
    if tag is not None and tag != expected:
        raise ReleaseError(f"Pages release tag must equal {expected}.")
    release = github.release(expected)
    return bool(release and not release["draft"] and not release["prerelease"])


def verify_assets(runner, github, tag, assets, output):
    version = project_version(runner.root)
    if tag != f"v{version}":
        raise ReleaseError("Release tag and project version disagree.")
    sha = runner.git("rev-parse", "HEAD")
    release = github.release(tag)
    if not release or release["draft"]:
        raise ReleaseError("Expected a published GitHub Release.")
    proof = json.loads((assets / "release-proof.json").read_text())
    if proof["sha"] != sha or proof["version"] != version:
        raise ReleaseError("Release assets do not match the tagged commit.")
    branch = github.api("")["default_branch"]
    files = validate_artifact(
        github, proof, assets / "release-dist.zip", output, branch
    )
    for name, checksum in files.items():
        if digest(assets / name) != checksum:
            raise ReleaseError(
                f"Release asset {name} differs from the validated archive."
            )
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("pages-gate", "verify-assets"))
    parser.add_argument("--repository", required=True)
    parser.add_argument("--tag")
    parser.add_argument("--assets", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    runner = Runner(Path(__file__).resolve().parents[1])
    github = GitHub(runner, args.repository)
    try:
        if args.action == "pages-gate":
            # Last line is intentionally machine-readable for GITHUB_OUTPUT.
            print(
                "allowed=" + str(pages_allowed(github, runner.root, args.tag)).lower()
            )
        else:
            if not args.tag or not args.assets or not args.output:
                parser.error("verify-assets requires --tag, --assets and --output")
            verify_assets(runner, github, args.tag, args.assets, args.output)
    except (ReleaseError, OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        print(f"Release verification stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
