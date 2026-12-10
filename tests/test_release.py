"""Repository release safety and recovery, without publishing real releases."""

import json
import os
import subprocess
import sys
import tarfile
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from io import BytesIO, StringIO
from pathlib import Path
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import release  # noqa: E402 -- repository scripts are deliberately outside the package
import release_ci  # noqa: E402
from release_support import (  # noqa: E402
    CHANGELOG,
    LOCAL_SKILL,
    SKILL,
    GitHub,
    ReleaseError,
    Runner,
    check_versions,
    digest,
    refresh_skill,
    release_lock,
    require_clean,
    semver,
    verify_distributions,
    verify_pypi,
    write_json,
)


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.runner = Runner(self.root)
        self.output = redirect_stdout(StringIO())
        self.output.__enter__()
        self.addCleanup(self.output.__exit__, None, None, None)
        self.runner.git("init", "-b", "master")
        self.runner.git("config", "user.email", "release-test@example.invalid")
        self.runner.git("config", "user.name", "Release Test")
        (self.root / "pyproject.toml").write_text(
            '[project]\nname="deltadocs"\nversion="1.2.3"\n'
        )
        (self.root / "uv.lock").write_text(
            '[[package]]\nname="deltadocs"\nversion="1.2.3"\nsource={editable="."}\n'
        )
        source = self.root / SKILL
        source.mkdir(parents=True)
        (source / "SKILL.md").write_text(
            '---\ncompatibility: Bundled for DeltaDocs 1.2.3 with Zensical.\nmetadata:\n  version: "1.2.3"\n  deltadocs-version: "1.2.3"\n---\n'
        )
        (self.root / CHANGELOG).parent.mkdir(parents=True)
        (self.root / CHANGELOG).write_text(
            "---\nicon: lucide/history\n---\n\n# Changelog\n\n## v1.2.3\n\nOld notes.\n"
        )
        refresh_skill(self.root, "1.2.3")
        self.commit()
        self.runner.git("tag", "v1.2.3")

    def commit(self):
        self.runner.git("add", ".")
        self.runner.git("commit", "-m", "test fixture")
        return self.runner.git("rev-parse", "HEAD")

    def coordinator(self):
        obj = object.__new__(release.Release)
        obj.runner = self.runner
        obj.directory = self.root / ".git/deltadocs-release"
        obj.directory.mkdir(exist_ok=True)
        obj.repository = "example/deltadocs"
        obj.branch = "master"
        obj.github = Mock()
        obj.state = {
            "format": 1,
            "version": "1.2.4",
            "repository": obj.repository,
            "branch": "master",
            "base_tag": "v1.2.3",
            "base_sha": self.runner.git("rev-parse", "HEAD"),
        }
        return obj

    def test_streaming_preserves_stdout_and_logs_stderr(self):
        self.runner.log = self.root / ".git/stream.log"
        value = self.runner.run(
            sys.executable,
            "-c",
            'import sys; print("out"); print("err", file=sys.stderr)',
            live=True,
        )
        self.assertEqual(value, "out")
        self.assertIn("err", self.runner.log.read_text())
        with self.assertRaisesRegex(ReleaseError, "Command failed"):
            self.runner.run(sys.executable, "-c", "raise SystemExit(2)", live=True)

    def test_commands_cannot_inherit_an_interactive_terminal(self):
        import pty

        # A non-TTY test runner cannot reproduce the maintainer's terminal.
        master, slave = pty.openpty()
        self.addCleanup(os.close, master)
        self.addCleanup(os.close, slave)
        for live in (False, True):
            with self.subTest(live=live):
                child = 'import sys; assert not sys.stdin.isatty(); assert sys.stdin.read() == ""; print("stdin closed")'
                parent = (
                    f"import sys; sys.path.insert(0, {str(ROOT / 'scripts')!r}); "
                    "from release_support import Runner; "
                    "assert sys.stdin.isatty(); "
                    f'Runner({str(self.root)!r}).run(sys.executable, "-c", {child!r}, live={live!r}); '
                    'print("completed")'
                )
                result = subprocess.run(
                    [sys.executable, "-c", parent],
                    stdin=slave,
                    capture_output=True,
                    text=True,
                    timeout=10,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("completed", result.stdout)

    def test_buffered_commands_can_still_receive_explicit_input(self):
        value = self.runner.run(
            sys.executable, "-c", "import sys; print(sys.stdin.read())", input="payload"
        )
        self.assertEqual(value, "payload")

    def test_clean_staged_and_untracked(self):
        require_clean(self.runner)
        path = self.root / "new.txt"
        path.write_text("change")
        with self.assertRaisesRegex(ReleaseError, "not clean"):
            require_clean(self.runner)
        self.runner.git("add", "new.txt")
        with self.assertRaisesRegex(ReleaseError, "not clean"):
            require_clean(self.runner)
        self.commit()
        require_clean(self.runner)
        path.write_text("edited")
        with self.assertRaisesRegex(ReleaseError, "not clean"):
            require_clean(self.runner)

    def test_operation_paths_resolve_against_repository(self):
        (self.root / ".git/rebase-merge").mkdir()
        with self.assertRaisesRegex(ReleaseError, "Git operation"):
            require_clean(self.runner)

    def test_versions_and_managed_copy(self):
        self.assertEqual(check_versions(self.root), "1.2.3")
        target = self.root / LOCAL_SKILL / "SKILL.md"
        target.write_text("stale")
        with self.assertRaisesRegex(ReleaseError, "differs"):
            check_versions(self.root)
        refresh_skill(self.root, "1.2.3")
        self.assertEqual(check_versions(self.root), "1.2.3")
        (self.root / SKILL / "SKILL.md").write_text('  version: "9.0.0"')
        with self.assertRaisesRegex(ReleaseError, "metadata"):
            check_versions(self.root)

    def test_local_skill_symlinks_are_rejected(self):
        (self.root / LOCAL_SKILL / "extra").symlink_to(self.root / "pyproject.toml")
        with self.assertRaisesRegex(ReleaseError, "symlinks"):
            refresh_skill(self.root, "1.2.3")

    def test_manifest_paths_cannot_delete_external_files(self):
        marker = self.root / LOCAL_SKILL / ".deltadocs-skill.json"
        data = json.loads(marker.read_text())
        data["hashes"]["../../../../pyproject.toml"] = "0" * 64
        write_json(marker, data)
        with self.assertRaisesRegex(ReleaseError, "Unsafe"):
            refresh_skill(self.root, "1.2.3")
        self.assertTrue((self.root / "pyproject.toml").exists())

    def test_changelog_replacement_preserves_frontmatter_and_history(self):
        for notes in ("### Fixed\n\n- First.", "### Fixed\n\n- Second."):
            release.update_changelog(self.root, "1.2.4", notes)
        text = (self.root / CHANGELOG).read_text()
        self.assertTrue(text.startswith("---\nicon:"))
        self.assertEqual(text.count("## v1.2.4"), 1)
        self.assertIn("## v1.2.3\n\nOld notes.", text)
        self.assertNotIn("- First.", text)
        self.assertEqual(
            release.release_notes(self.root, "1.2.4"), "### Fixed\n\n- Second.\n"
        )

    def test_current_or_lower_new_version_stops_before_mutation(self):
        obj = self.coordinator()
        obj.branch_ready = Mock(return_value="a" * 40)
        for version in ("1.2.3", "1.1.9"):
            with self.assertRaisesRegex(ReleaseError, "higher"):
                obj.start(version)
        self.assertEqual(self.runner.git("status", "--porcelain"), "")

    def test_wrong_branch_is_rejected(self):
        obj = self.coordinator()
        self.runner.git("switch", "-c", "feature")
        with self.assertRaisesRegex(ReleaseError, "default branch"):
            obj.branch_ready()

    def test_behind_and_diverged_branches_are_rejected(self):
        obj = self.coordinator()
        bare = self.root / ".git/remote.git"
        self.runner.git("init", "--bare", "-b", "master", str(bare))
        self.runner.git("remote", "add", "origin", str(bare))
        self.runner.git("push", "origin", "master")
        other = self.root / ".git/other-checkout"
        self.runner.git("clone", str(bare), str(other))
        remote_runner = Runner(other)
        remote_runner.git("config", "user.name", "Other")
        remote_runner.git("config", "user.email", "other@example.invalid")
        (other / "remote.txt").write_text("remote")
        remote_runner.git("add", ".")
        remote_runner.git("commit", "-m", "Remote advance")
        remote_runner.git("push", "origin", "master")
        with self.assertRaises(ReleaseError):
            obj.branch_ready()
        (self.root / "local.txt").write_text("local")
        self.commit()
        with self.assertRaises(ReleaseError):
            obj.branch_ready()

    def test_cold_resume_recovers_evidence_from_tag_before_release_exists(self):
        obj = self.coordinator()
        sha = self.runner.git("rev-parse", "HEAD")
        self.runner.git(
            "tag",
            "-a",
            "v1.2.4",
            "-m",
            "v1.2.4\n\nRelease-Preflight-Run: 123\nRelease-Artifact-ID: 456",
        )
        obj.load("1.2.4")
        self.assertEqual(obj.state["sha"], sha)
        self.assertEqual(obj.state["run_id"], 123)
        self.assertEqual(obj.state["artifact_id"], 456)

    def test_resume_rejects_foreign_preparation_record(self):
        obj = self.coordinator()
        obj.state["repository"] = "another/repository"
        obj.save()
        with self.assertRaisesRegex(ReleaseError, "different release"):
            obj.load("1.2.4")

    def test_monitor_selects_exact_release_tag_even_when_sha_matches(self):
        obj = self.coordinator()
        sha = self.runner.git("rev-parse", "HEAD")
        wrong = {
            "id": 1,
            "head_sha": sha,
            "event": "release",
            "display_title": "Publish v9.9.9",
            "html_url": "https://example.invalid/1",
            "status": "completed",
            "conclusion": "success",
        }
        right = dict(wrong, id=2, display_title="Publish v1.2.4")
        obj.github.api.return_value = {"workflow_runs": [wrong, right]}
        with patch.object(self.runner, "run") as command:
            obj.watch_publish(sha, "v1.2.4")
        self.assertIn("2", command.call_args.args)
        self.assertNotIn("1", command.call_args.args)

    def test_existing_tag_on_different_code_is_never_moved(self):
        obj = self.coordinator()
        old = self.runner.git("rev-parse", "HEAD")
        self.runner.git("tag", "v1.2.4")
        (self.root / "fix.txt").write_text("fix")
        sha = self.commit()
        obj.state.update(sha=sha, run_id=123)
        obj.remote_tag = Mock(return_value=old)
        with self.assertRaisesRegex(ReleaseError, "different code"):
            obj.publish(self.root, {})
        self.assertEqual(self.runner.git("rev-parse", "v1.2.4"), old)

    def test_missing_preflight_explains_bootstrap_without_creating_release(self):
        obj = self.coordinator()
        obj.github.optional.return_value = None
        with (
            patch.object(self.runner, "run", return_value="uv 0.13.12"),
            patch("release.shutil.which", return_value="/tool"),
        ):
            with self.assertRaisesRegex(ReleaseError, "git push origin master"):
                obj.prerequisites()
        obj.github.optional.assert_called_once_with(
            "actions/workflows/release-preflight.yml"
        )
        obj.github.api.assert_not_called()
        self.assertFalse((obj.directory / "1.2.4.json").exists())
        self.assertIsNone(obj.local_tag("v1.2.4"))

    def test_disabled_preflight_requires_enabling_workflow(self):
        obj = self.coordinator()
        obj.github.optional.return_value = {"state": "disabled_manually"}
        with (
            patch.object(self.runner, "run", return_value="uv 0.13.12"),
            patch("release.shutil.which", return_value="/tool"),
        ):
            with self.assertRaisesRegex(ReleaseError, "enable"):
                obj.prerequisites()
        obj.github.api.assert_not_called()

    def test_active_preflight_proceeds_to_access_check(self):
        obj = self.coordinator()
        obj.github.optional.return_value = {"state": "active"}
        obj.github.api.return_value = {"permissions": {"push": True}}
        with (
            patch.object(self.runner, "run", return_value="uv 0.13.12"),
            patch("release.shutil.which", return_value="/tool"),
        ):
            obj.prerequisites()
        obj.github.api.assert_called_once_with("")

    def test_existing_remote_release_stops(self):
        obj = self.coordinator()
        obj.branch_ready = Mock(return_value="a" * 40)
        obj.remote_tag = Mock(return_value="a" * 40)
        with self.assertRaisesRegex(ReleaseError, "already exists"):
            obj.start("1.2.4")
        obj.github.release.assert_not_called()

    def test_unrelated_dependency_change_is_detected(self):
        obj = self.coordinator()
        notes = self.root / ".git/notes.md"
        notes.write_text("### Fixed\n\n- Fixed it.\n")

        def bump(*args, **kwargs):
            (self.root / "pyproject.toml").write_text(
                '[project]\nname="deltadocs"\nversion="1.2.4"\n'
            )
            (self.root / "uv.lock").write_text(
                '[[package]]\nname="deltadocs"\nversion="1.2.4"\nsource={editable="."}\n[[package]]\nname="surprise"\nversion="1.0.0"\nsource={registry="https://pypi.org/simple"}\n'
            )

        with patch.object(self.runner, "run", side_effect=bump):
            with self.assertRaisesRegex(ReleaseError, "changed dependencies"):
                release.prepare(self.runner, obj.state, notes)

    def test_failed_checks_never_dispatch_or_tag(self):
        obj = self.coordinator()
        obj.prerequisites = Mock()
        obj.start = Mock()
        obj.preflight = Mock()
        obj.publish = Mock()
        with (
            patch.object(release, "prepare", return_value="b" * 40),
            patch.object(release, "verify", side_effect=ReleaseError("bad tests")),
        ):
            with self.assertRaisesRegex(ReleaseError, "bad tests"):
                obj.execute("1.2.4")
        obj.preflight.assert_not_called()
        obj.publish.assert_not_called()
        self.assertIsNone(obj.local_tag("v1.2.4"))

    def test_failed_preflight_never_tags(self):
        obj = self.coordinator()
        obj.prerequisites = Mock()
        obj.start = Mock()
        obj.preflight = Mock(side_effect=ReleaseError("Ubuntu failure"))
        obj.publish = Mock()
        with (
            patch.object(release, "prepare", return_value="b" * 40),
            patch.object(release, "verify"),
        ):
            with self.assertRaisesRegex(ReleaseError, "Ubuntu failure"):
                obj.execute("1.2.4")
        obj.publish.assert_not_called()
        self.assertIsNone(obj.local_tag("v1.2.4"))

    def test_cancellation_never_creates_tag(self):
        obj = self.coordinator()
        release.update_changelog(self.root, "1.2.4", "- Fix.")
        sha = self.commit()
        obj.state.update(sha=sha, run_id=123)
        obj.github.release.return_value = None
        obj.remote_tag = Mock(return_value=None)
        with (
            patch("release.sys.stdin.isatty", return_value=True),
            patch("builtins.input", return_value="no"),
        ):
            with self.assertRaisesRegex(ReleaseError, "cancelled"):
                obj.publish(self.root, {})
        self.assertIsNone(obj.local_tag("v1.2.4"))

    def test_partial_draft_asset_upload_resumes_without_overwriting(self):
        obj = self.coordinator()
        release.update_changelog(self.root, "1.2.4", "- Fix.")
        sha = self.commit()
        obj.state.update(sha=sha, run_id=123, artifact_id=456)
        directory = self.root / ".git/assets"
        directory.mkdir()
        (directory / "release-dist.zip").write_bytes(b"validated archive")
        write_json(directory / "release-proof.json", {"sha": sha})
        obj.guard = Mock()
        obj.watch_publish = Mock()
        obj.watch_docs = Mock()
        remote = {"tag": None, "release": None, "fail_upload": True, "uploads": []}
        obj.remote_tag = Mock(side_effect=lambda tag: remote["tag"])
        obj.github.release = Mock(side_effect=lambda tag: remote["release"])
        original = self.runner.run

        def external(*args, **kwargs):
            if args[:2] == ("git", "push"):
                remote["tag"] = sha
                return ""
            if args[0] != "gh":
                return original(*args, **kwargs)
            if args[1:3] == ("release", "create"):
                remote["release"] = {"draft": True, "assets": []}
            elif args[1:3] == ("release", "upload"):
                path = Path(args[4])
                if path.name == "release-proof.json" and remote["fail_upload"]:
                    remote["fail_upload"] = False
                    raise ReleaseError("network interrupted")
                remote["uploads"].append(path.name)
                remote["release"]["assets"].append(
                    {"name": path.name, "digest": "sha256:" + digest(path)}
                )
            elif args[1:3] == ("release", "edit"):
                remote["release"]["draft"] = False
            return ""

        with (
            patch.object(self.runner, "run", side_effect=external),
            patch("release.sys.stdin.isatty", return_value=True),
            patch("builtins.input", return_value="v1.2.4"),
            patch("release.verify_pypi"),
        ):
            with self.assertRaisesRegex(ReleaseError, "network interrupted"):
                obj.publish(directory, {})
            self.assertTrue(remote["release"]["draft"])
            obj.watch_publish.assert_not_called()
            obj.publish(directory, {})
        self.assertEqual(remote["uploads"], ["release-dist.zip", "release-proof.json"])
        self.assertFalse(remote["release"]["draft"])
        self.assertEqual(obj.local_tag("v1.2.4"), sha)
        self.assertIn(
            "Release-Artifact-SHA256:",
            self.runner.git("for-each-ref", "--format=%(contents)", "refs/tags/v1.2.4"),
        )

    def test_changed_remote_blocks_first_tag(self):
        obj = self.coordinator()
        obj.remote_head = Mock(return_value="0" * 40)
        with self.assertRaisesRegex(ReleaseError, "moved"):
            obj.guard(self.runner.git("rev-parse", "HEAD"))

    def test_lock_is_exclusive_and_released(self):
        path = self.root / ".git/lock-test"
        with release_lock(path):
            with self.assertRaisesRegex(ReleaseError, "Another release"):
                with release_lock(path):
                    self.fail("acquired overlapping release lock")
        with release_lock(path):
            pass

    def test_tagged_resume_uses_detached_tree_after_branch_advances(self):
        obj = self.coordinator()
        tagged = self.runner.git("rev-parse", "HEAD")
        self.runner.git("tag", "-a", "v1.2.4", "-m", "release")
        (self.root / "later.txt").write_text("later commit")
        latest = self.commit()
        obj.state.update(sha=tagged, run_id=1, artifact_id=2)
        obj.save()
        obj.prerequisites = Mock()
        obj.assets = Mock(return_value=(self.root, {}))

        def published(directory, files):
            self.assertEqual(obj.runner.git("rev-parse", "HEAD"), tagged)
            self.assertEqual(obj.runner.git("branch", "--show-current"), "")

        obj.publish = Mock(side_effect=published)
        # Only stub fetch; all worktree operations are real Git.
        original = self.runner.git
        with patch.object(
            self.runner,
            "git",
            side_effect=lambda *a: "" if a[0] == "fetch" else original(*a),
        ):
            obj.execute("1.2.4", resume=True)
        self.assertEqual(original("rev-parse", "HEAD"), latest)
        obj.publish.assert_called_once()


class ArtifactTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.version = "1.2.4"
        self.sha = "b" * 40
        metadata = b"Metadata-Version: 2.4\nName: deltadocs\nVersion: 1.2.4\n"
        wheel = self.root / "deltadocs-1.2.4-py3-none-any.whl"
        with zipfile.ZipFile(wheel, "w") as archive:
            archive.writestr("deltadocs-1.2.4.dist-info/METADATA", metadata)
        source = self.root / "deltadocs-1.2.4.tar.gz"
        with tarfile.open(source, "w:gz") as archive:
            info = tarfile.TarInfo("deltadocs-1.2.4/PKG-INFO")
            info.size = len(metadata)
            archive.addfile(info, BytesIO(metadata))
        self.files = verify_distributions(self.root, self.version)
        self.manifest = {
            "format": 1,
            "sha": self.sha,
            "version": self.version,
            "files": self.files,
            "repository": "example/deltadocs",
            "run_id": "123",
            "run_attempt": "1",
        }
        self.proof = {
            "sha": self.sha,
            "version": self.version,
            "repository": "example/deltadocs",
            "run_id": 123,
            "artifact_id": 456,
        }
        self.archive = self.root / "release-dist.zip"
        self.make_archive()
        self.github = Mock()
        self.github.repository = "example/deltadocs"
        self.github.api.return_value = {"run_attempt": 1}
        self.artifact = {
            "name": "release-dist",
            "digest": "sha256:" + digest(self.archive),
            "workflow_run": {"id": 123, "head_sha": self.sha},
        }
        self.github.optional.return_value = self.artifact

    def make_archive(self, extra=None):
        with zipfile.ZipFile(self.archive, "w") as archive:
            archive.writestr("manifest.json", json.dumps(self.manifest))
            for name in self.files:
                archive.write(self.root / name, name)
            if extra:
                archive.writestr(extra, "unsafe")

    def validate(self):
        return release_ci.validate_artifact(
            self.github, self.proof, self.archive, self.root / "out", "master"
        )

    def test_validated_bytes_are_preserved(self):
        self.assertEqual(self.validate(), self.files)
        for name in self.files:
            self.assertEqual(
                (self.root / "out" / name).read_bytes(), (self.root / name).read_bytes()
            )

    def test_wrong_digest_origin_or_commit_stops(self):
        for field in ("digest", "name"):
            with self.subTest(field=field):
                original = self.artifact[field]
                self.artifact[field] = "wrong"
                with self.assertRaisesRegex(ReleaseError, "trusted"):
                    self.validate()
                self.artifact[field] = original
        self.artifact["workflow_run"]["head_sha"] = "a" * 40
        with self.assertRaisesRegex(ReleaseError, "trusted"):
            self.validate()

    def test_unsafe_archive_paths_are_rejected(self):
        self.make_archive("../escaped")
        self.artifact["digest"] = "sha256:" + digest(self.archive)
        with self.assertRaisesRegex(ReleaseError, "unsafe paths"):
            self.validate()
        self.assertFalse((self.root.parent / "escaped").exists())

    def test_wrong_manifest_or_checksum_is_rejected(self):
        self.manifest["files"][next(iter(self.files))] = "0" * 64
        self.make_archive()
        self.artifact["digest"] = "sha256:" + digest(self.archive)
        with self.assertRaisesRegex(ReleaseError, "checksums"):
            self.validate()

    def test_expired_artifact_uses_digest_bound_to_annotated_tag(self):
        self.github.optional.return_value = None
        self.github.runner.git.return_value = (
            f"Release-Artifact-SHA256: {digest(self.archive)}\n"
            "Release-Preflight-Run: 123\nRelease-Artifact-ID: 456"
        )
        self.assertEqual(self.validate(), self.files)

    def test_expired_artifact_without_tag_evidence_stops(self):
        self.github.optional.return_value = None
        self.github.runner.git.return_value = "v1.2.4"
        with self.assertRaisesRegex(ReleaseError, "Expired artifact"):
            self.validate()

    def test_stale_rerun_attempt_is_rejected(self):
        self.github.api.return_value = {"run_attempt": 2}
        with self.assertRaisesRegex(ReleaseError, "manifest"):
            self.validate()

    def test_conflicting_pypi_bytes_are_rejected(self):
        with patch("release_support.pypi_release", return_value={"urls": []}):
            with self.assertRaisesRegex(ReleaseError, "checksums"):
                verify_pypi(self.version, self.files)

    def test_distribution_metadata_must_match_version(self):
        with self.assertRaisesRegex(ReleaseError, "mismatch"):
            verify_distributions(self.root, "1.2.5")


class PolicyTests(unittest.TestCase):
    def test_semver_is_strict_and_numeric(self):
        self.assertGreater(semver("v2.10.0"), semver("2.9.9"))
        for value in ("2.3", "02.3.0", "2.3.0rc1", "2.3.0+build", "../x", "-1.0.0"):
            with self.subTest(value=value), self.assertRaises(ReleaseError):
                semver(value)

    def test_untrusted_or_failed_run_is_rejected(self):
        github = GitHub(Mock(), "example/deltadocs")
        good = {
            "head_sha": "a" * 40,
            "head_branch": "master",
            "event": "workflow_dispatch",
            "path": ".github/workflows/release-preflight.yml",
            "conclusion": "success",
            "repository": {"full_name": "example/deltadocs"},
        }
        with patch.object(github, "api", return_value=good):
            github.check_run(1, "a" * 40, "master")
            for key, wrong in [
                ("head_sha", "b" * 40),
                ("head_branch", "other"),
                ("event", "pull_request"),
                ("path", "unrelated.yml"),
                ("conclusion", "failure"),
            ]:
                bad = dict(good, **{key: wrong})
                with (
                    patch.object(github, "api", return_value=bad),
                    self.assertRaises(ReleaseError),
                ):
                    github.check_run(1, "a" * 40, "master")

    def test_pages_waits_for_published_release(self):
        github = Mock()
        with patch("release_ci.project_version", return_value="1.2.4"):
            for value in (
                None,
                {"draft": True, "prerelease": False},
                {"draft": False, "prerelease": True},
            ):
                github.release.return_value = value
                self.assertFalse(release_ci.pages_allowed(github, ROOT))
            github.release.return_value = {"draft": False, "prerelease": False}
            self.assertTrue(release_ci.pages_allowed(github, ROOT, "v1.2.4"))
            with self.assertRaisesRegex(ReleaseError, "tag"):
                release_ci.pages_allowed(github, ROOT, "v1.2.3")

    def test_workflow_publish_has_no_source_build_or_oidc_in_verification(self):
        import yaml

        workflow = yaml.safe_load((ROOT / ".github/workflows/publish.yml").read_text())
        self.assertNotIn("id-token", workflow["jobs"]["verify"]["permissions"])
        steps = workflow["jobs"]["publish"]["steps"]
        self.assertFalse(any("checkout@" in s.get("uses", "") for s in steps))
        self.assertEqual(workflow["jobs"]["publish"]["needs"], "verify")


if __name__ == "__main__":
    unittest.main()
