"""Exercise local release modes and Git publication using disposable repositories."""

import json
import shutil
import sys
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_release  # noqa: E402
import release  # noqa: E402
import release_ci  # noqa: E402
from release_support import (  # noqa: E402
    CHANGELOG,
    LOCAL_SKILL,
    SKILL,
    GitHub,
    ReleaseError,
    Runner,
    check_versions,
    refresh_skill,
    release_lock,
    semver,
)


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.root = self.base / "checkout"
        self.root.mkdir()
        self.runner = Runner(self.root)
        output = redirect_stdout(StringIO())
        output.__enter__()
        self.addCleanup(output.__exit__, None, None, None)
        self.runner.git("init", "-b", "master")
        self.runner.git("config", "user.email", "test@example.invalid")
        self.runner.git("config", "user.name", "Release Test")
        (self.root / "pyproject.toml").write_text(
            '[project]\nname="deltadocs"\nversion="1.2.3"\n'
        )
        (self.root / "uv.lock").write_text(
            '[[package]]\nname="deltadocs"\nversion="1.2.3"\nsource={editable="."}\n'
        )
        path = self.root / SKILL / "SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text(
            '---\ncompatibility: Bundled for DeltaDocs 1.2.3 with Zensical.\nmetadata:\n  version: "1.2.3"\n  deltadocs-version: "1.2.3"\n---\n'
        )
        path = self.root / CHANGELOG
        path.parent.mkdir(parents=True)
        path.write_text("# Changelog\n\n## v1.2.3\n\nOld notes.\n")
        refresh_skill(self.root, "1.2.3")
        (self.root / ".gitignore").write_text("ignored/\n")
        (self.root / "tracked").write_text("original")
        (self.root / "deleted").write_text("delete me")
        self.commit()
        self.runner.git("tag", "v1.2.3")

    def commit(self, message="fixture"):
        self.runner.git("add", "-A")
        self.runner.git("commit", "-m", message)
        return self.runner.git("rev-parse", "HEAD")

    def remote(self):
        remote = self.base / "origin.git"
        self.runner.run("git", "init", "--bare", "--initial-branch=master", remote)
        self.runner.git("remote", "add", "origin", str(remote))
        self.runner.git("push", "origin", "master", "--tags")
        return remote

    def dirty(self):
        (self.root / "tracked").write_text("staged")
        self.runner.git("add", "tracked")
        (self.root / "tracked").write_text("unstaged")
        (self.root / "untracked").write_text("new")
        (self.root / "deleted").unlink()
        (self.root / "ignored").mkdir()
        (self.root / "ignored/cache").write_text("ignored")

    def state(self):
        return (
            release.files(self.runner),
            (self.root / ".git/index").read_bytes(),
            self.runner.git("rev-parse", "HEAD"),
            self.runner.git("tag"),
        )

    def fake_prepare(self, runner, version, notes):
        for name in ("pyproject.toml", "uv.lock"):
            path = runner.root / name
            path.write_text(path.read_text().replace("1.2.3", version))
        path = runner.root / SKILL / "SKILL.md"
        path.write_text(path.read_text().replace("1.2.3", version))
        refresh_skill(runner.root, version)
        release.update_changelog(runner.root, version, notes)
        check_versions(runner.root)

    def execute(
        self,
        version=None,
        publishing=False,
        verify=None,
        github_check=None,
        release_creation=None,
    ):
        real_run = Runner.run

        def run(runner, *args, **kwargs):
            if args == ("uv", "--version"):
                return "uv 0.13.12"
            return real_run(runner, *args, **kwargs)

        with (
            patch.object(Runner, "run", run),
            patch.object(release, "prepare", self.fake_prepare),
            patch.object(release, "changelog", return_value="New notes."),
            patch.object(release, "verify", side_effect=verify),
            patch.object(
                release,
                "github_preflight",
                return_value="example/deltadocs",
                side_effect=github_check,
            ) as github,
            patch.object(
                release,
                "create_github_release",
                return_value="https://github.com/example/deltadocs/releases/tag/v1.2.4",
                side_effect=release_creation,
            ) as create,
        ):
            self.github_check_mock = github
            self.create_release_mock = create
            release.execute(self.runner, version, publishing)

    def test_github_release_is_created_only_after_tag_is_pushed(self):
        remote = self.remote()

        def create(runner, repository, version, notes):
            self.assertEqual(repository, "example/deltadocs")
            self.assertEqual(version, "1.2.4")
            self.assertIn("## v1.2.4\n\nNew notes.", notes)
            self.assertEqual(
                runner.run("git", "--git-dir", remote, "rev-parse", "v1.2.4^{}"),
                runner.git("rev-parse", "HEAD"),
            )
            return "https://github.com/example/deltadocs/releases/tag/v1.2.4"

        self.execute("1.2.4", True, release_creation=create)
        self.create_release_mock.assert_called_once()

    def test_github_auth_failure_leaves_source_index_and_refs_untouched(self):
        self.remote()
        self.dirty()
        before = self.state()
        with self.assertRaisesRegex(ReleaseError, "authentication"):
            self.execute(
                "1.2.4", True, github_check=ReleaseError("authentication failed")
            )
        self.assertEqual(self.state(), before)
        self.create_release_mock.assert_not_called()

    def test_release_creation_failure_preserves_pushed_commit_and_tag(self):
        remote = self.remote()
        with self.assertRaisesRegex(ReleaseError, "GitHub unavailable"):
            self.execute(
                "1.2.4", True, release_creation=ReleaseError("GitHub unavailable")
            )
        commit = self.runner.git("rev-parse", "HEAD")
        self.assertEqual(self.runner.git("rev-parse", "v1.2.4^{}"), commit)
        self.assertEqual(
            self.runner.run("git", "--git-dir", remote, "rev-parse", "v1.2.4^{}"),
            commit,
        )

    def test_check_and_prepare_do_not_access_github(self):
        for version in (None, "1.2.4"):
            self.execute(version)
            self.github_check_mock.assert_not_called()
            self.create_release_mock.assert_not_called()

    def test_check_dirty_feature_branch_does_not_mutate_sources_index_or_refs(self):
        self.runner.git("switch", "-c", "feature")
        self.dirty()
        before = self.state()

        def verify(runner):
            self.assertFalse((runner.root / ".git").exists())
            self.assertEqual((runner.root / "tracked").read_text(), "unstaged")
            self.assertEqual((runner.root / "untracked").read_text(), "new")
            self.assertFalse((runner.root / "deleted").exists())
            self.assertFalse((runner.root / "ignored").exists())
            (runner.root / "site").mkdir()
            (runner.root / "site/index.html").write_text("output")

        self.execute(verify=verify)
        self.assertEqual(self.state(), before)
        self.assertFalse((self.root / "site").exists())

    def test_quiet_mode_reaches_snapshot_checks(self):
        self.runner.verbose = False
        output = StringIO()
        with redirect_stdout(output):
            self.execute(verify=lambda runner: self.assertFalse(runner.verbose))
        self.assertIn("Verifying project...", output.getvalue())
        self.assertIn("Verification passed.", output.getvalue())
        self.assertNotIn("+ git", output.getvalue())

    def test_failed_checks_leave_dirty_tree_and_index_untouched(self):
        self.dirty()
        before = self.state()
        with self.assertRaisesRegex(ReleaseError, "broken"):
            self.execute("1.2.4", verify=ReleaseError("broken"))
        self.assertEqual(self.state(), before)
        self.create_release_mock.assert_not_called()

    def test_version_prepares_final_candidate_on_feature_branch(self):
        self.runner.git("switch", "-c", "feature")
        self.dirty()
        index = (self.root / ".git/index").read_bytes()
        head = self.runner.git("rev-parse", "HEAD")
        self.execute(
            "v1.2.4", verify=lambda r: self.assertEqual(check_versions(r.root), "1.2.4")
        )
        self.assertEqual(check_versions(self.root), "1.2.4")
        self.assertEqual((self.root / ".git/index").read_bytes(), index)
        self.assertEqual(self.runner.git("rev-parse", "HEAD"), head)
        self.assertNotIn("v1.2.4", self.runner.git("tag"))
        self.assertEqual((self.root / "tracked").read_text(), "unstaged")
        self.assertFalse((self.root / "deleted").exists())

    def test_equal_unused_version_can_be_reprepared(self):
        self.execute("1.2.4")
        self.execute("1.2.4")
        text = (self.root / CHANGELOG).read_text()
        self.assertEqual(text.count("## v1.2.4"), 1)
        self.assertIn("Old notes.", text)

    def test_lower_tagged_and_invalid_versions_fail_before_checks(self):
        for version in ("1.2.2", "1.2.3", "01.2.4", "1.2.4rc1", "1.2", "1.2.4+abc"):
            with (
                self.subTest(version=version),
                patch.object(release, "verify") as verify,
            ):
                with self.assertRaises(ReleaseError):
                    release.execute(self.runner, version)
                verify.assert_not_called()

    def test_legacy_tag_collision(self):
        self.runner.git("tag", "1.2.4")
        with self.assertRaisesRegex(ReleaseError, "local tag"):
            release.eligible(self.runner, "1.2.4")

    def test_source_edit_during_checks_blocks_apply(self):
        def edit(_):
            (self.root / "tracked").write_text("concurrent")

        with self.assertRaisesRegex(ReleaseError, "changed during"):
            self.execute("1.2.4", verify=edit)
        self.assertEqual((self.root / "tracked").read_text(), "concurrent")
        self.assertEqual(check_versions(self.root), "1.2.3")

    def test_check_mutating_candidate_fails(self):
        def edit(runner):
            (runner.root / "tracked").write_text("changed")

        before = self.state()
        with self.assertRaisesRegex(ReleaseError, "modified candidate"):
            self.execute("1.2.4", verify=edit)
        self.assertEqual(self.state(), before)

    def test_snapshot_preserves_executable_and_internal_symlink(self):
        (self.root / "tracked").chmod(0o755)
        (self.root / "link").symlink_to("tracked")
        content = release.files(self.runner)
        copy = self.base / "copy"
        copy.mkdir()
        release.write_files(copy, content)
        self.assertEqual(release.snapshot_files(copy), content)

    def test_snapshot_rejects_external_symlink(self):
        (self.root / "link").symlink_to("..")
        with self.assertRaisesRegex(ReleaseError, "leaves checkout"):
            release.files(self.runner)

    def test_snapshot_rejects_absolute_internal_symlink(self):
        (self.root / "link").symlink_to(self.root / "tracked")
        with self.assertRaisesRegex(ReleaseError, "must be relative"):
            release.files(self.runner)

    def test_apply_rolls_back_on_partial_write_failure(self):
        original = release.files(self.runner)
        candidate = dict(original)
        candidate["tracked"] = ("file", b"updated", 0o644)
        candidate["untracked"] = ("file", b"new", 0o644)
        real_write = release.write_files
        calls = 0

        def fail_second_write(*args):
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError("disk write failed")
            return real_write(*args)

        with patch.object(release, "write_files", side_effect=fail_second_write):
            with self.assertRaisesRegex(OSError, "disk write failed"):
                release.apply_changes(self.runner, original, candidate)
        self.assertEqual(release.files(self.runner), original)

    def test_primary_branch_only(self):
        self.remote()
        self.runner.git("switch", "-c", "feature")
        with self.assertRaisesRegex(ReleaseError, "primary branch"):
            self.execute("1.2.4", True)

    def test_publish_requires_version(self):
        with self.assertRaisesRegex(ReleaseError, "requires a version"):
            self.execute(publishing=True)

    def test_publish_dirty_tree_commits_tags_and_pushes_all_changes(self):
        remote = self.remote()
        self.dirty()
        self.execute("1.2.4", True)
        self.assertEqual(self.runner.git("log", "-1", "--format=%s"), "version: 1.2.4")
        self.assertEqual(self.runner.git("cat-file", "-t", "v1.2.4"), "tag")
        self.assertEqual(self.runner.git("status", "--porcelain"), "")
        self.assertEqual(
            self.runner.run("git", "--git-dir", remote, "rev-parse", "master"),
            self.runner.git("rev-parse", "v1.2.4^{}"),
        )
        self.assertEqual(self.runner.git("show", "HEAD:untracked"), "new")
        self.assertNotIn(
            "deleted", self.runner.git("ls-tree", "--name-only", "HEAD").splitlines()
        )

    def test_remote_collision_stops_early(self):
        remote = self.remote()
        self.runner.run("git", "--git-dir", remote, "tag", "v1.2.4", "master")
        with self.assertRaisesRegex(ReleaseError, "remote tag"):
            self.execute("1.2.4", True)
        self.assertEqual(check_versions(self.root), "1.2.3")

    def test_publish_already_prepared_committed_candidate(self):
        self.remote()
        self.execute("1.2.4")
        self.commit("version: 1.2.4")
        self.execute("1.2.4", True)
        self.assertEqual(self.runner.git("log", "-1", "--format=%s"), "version: 1.2.4")
        self.assertEqual(
            self.runner.git("rev-parse", "v1.2.4^{}"),
            self.runner.git("rev-parse", "HEAD"),
        )

    def test_diverged_remote_stops_early(self):
        self.remote()
        (self.root / "tracked").write_text("remote change")
        self.commit()
        self.runner.git("push", "origin", "master")
        self.runner.git("reset", "--hard", "HEAD^")
        (self.root / "tracked").write_text("local change")
        self.commit()
        with self.assertRaisesRegex(ReleaseError, "behind or diverged"):
            self.execute("1.2.4", True)

    def test_head_change_during_checks_blocks_apply(self):
        def commit(_):
            self.runner.git("commit", "--allow-empty", "-m", "concurrent commit")

        with self.assertRaisesRegex(ReleaseError, "HEAD changed"):
            self.execute("1.2.4", verify=commit)
        self.assertEqual(check_versions(self.root), "1.2.3")

    def test_behind_remote_stops_early(self):
        self.remote()
        (self.root / "tracked").write_text("ahead")
        self.commit()
        self.runner.git("push", "origin", "master")
        self.runner.git("reset", "--hard", "HEAD^")
        with self.assertRaises(ReleaseError):
            self.execute("1.2.4", True)
        self.assertEqual(check_versions(self.root), "1.2.3")

    def test_unfinished_operation_rejected_for_publish(self):
        self.remote()
        (self.root / ".git/MERGE_HEAD").write_text(self.runner.git("rev-parse", "HEAD"))
        with self.assertRaisesRegex(ReleaseError, "active Git operation"):
            self.execute("1.2.4", True)

    def test_hook_mutation_blocks_tag(self):
        self.remote()
        hook = self.root / ".git/hooks/pre-commit"
        hook.write_text("#!/bin/sh\necho hook > tracked\ngit add tracked\n")
        hook.chmod(0o755)
        with self.assertRaisesRegex(ReleaseError, "hooks or concurrent"):
            self.execute("1.2.4", True)
        self.assertNotIn("v1.2.4", self.runner.git("tag"))
        self.assertEqual(self.runner.git("log", "-1", "--format=%s"), "version: 1.2.4")

    def test_commit_message_hook_mutation_blocks_tag(self):
        self.remote()
        hook = self.root / ".git/hooks/commit-msg"
        hook.write_text('#!/bin/sh\necho altered > "$1"\n')
        hook.chmod(0o755)
        with self.assertRaisesRegex(ReleaseError, "hooks or concurrent"):
            self.execute("1.2.4", True)
        self.assertNotIn("v1.2.4", self.runner.git("tag"))

    def test_git_clean_filter_cannot_change_validated_content(self):
        self.remote()
        self.runner.git("config", "filter.alter.clean", "sed s/original/filtered/g")
        (self.root / ".gitattributes").write_text("tracked filter=alter\n")
        (self.root / "tracked").write_text("original change requiring a fresh Git blob")
        head = self.runner.git("rev-parse", "HEAD")
        with self.assertRaisesRegex(ReleaseError, "Staged tree differs"):
            self.execute("1.2.4", True)
        self.assertEqual(self.runner.git("rev-parse", "HEAD"), head)
        self.assertNotIn("v1.2.4", self.runner.git("tag"))

    def test_failed_atomic_push_preserves_local_commit_tag_and_remote_branch(self):
        remote = self.remote()
        old = self.runner.git("rev-parse", "HEAD")
        hook = remote / "hooks/pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        with self.assertRaisesRegex(ReleaseError, "git push --atomic origin"):
            self.execute("1.2.4", True)
        self.create_release_mock.assert_not_called()
        self.assertEqual(
            self.runner.git("rev-parse", "v1.2.4^{}"),
            self.runner.git("rev-parse", "HEAD"),
        )
        self.assertEqual(
            self.runner.run("git", "--git-dir", remote, "rev-parse", "master"), old
        )
        self.assertEqual(
            self.runner.run("git", "--git-dir", remote, "tag", "--list", "v1.2.4"), ""
        )

    def test_changelog_replacement_preserves_history(self):
        release.update_changelog(self.root, "1.2.4", "First")
        release.update_changelog(self.root, "1.2.4", "Replacement")
        text = (self.root / CHANGELOG).read_text()
        self.assertNotIn("First", text)
        self.assertEqual(text.count("## v1.2.4"), 1)
        self.assertTrue(text.endswith("## v1.2.3\n\nOld notes.\n"))

    def test_changelog_uses_committed_range_not_dirty_files(self):
        (self.root / "tracked").write_text("committed")
        self.commit("fix: committed repair")
        (self.root / "tracked").write_text("uncommitted")
        real = self.runner.run
        calls = []

        def run(*args, **kwargs):
            if args[0] == "uv":
                calls.append(args)
                return "### Fixed\n\n- committed repair"
            return real(*args, **kwargs)

        with patch.object(self.runner, "run", side_effect=run):
            notes = release.changelog(self.runner, "1.2.4")
        self.assertIn("committed repair", notes)
        self.assertEqual(calls[0][-1], "v1.2.3..HEAD")
        self.assertIn("--no-exec", calls[0])
        self.assertIn("--offline", calls[0])

    def test_empty_committed_range_is_not_a_failure(self):
        self.assertIn("No committed changes", release.changelog(self.runner, "1.2.4"))

    def test_prepare_syncs_skill_and_preserves_dependency_versions(self):
        real = self.runner.run

        def run(*args, **kwargs):
            if args[:2] == ("uv", "version"):
                for name in ("pyproject.toml", "uv.lock"):
                    p = self.root / name
                    p.write_text(p.read_text().replace("1.2.3", "1.2.4"))
                return ""
            if args[:2] == ("uv", "lock"):
                return ""
            return real(*args, **kwargs)

        with patch.object(self.runner, "run", side_effect=run):
            release.prepare(self.runner, "1.2.4", "Notes")
        self.assertEqual(check_versions(self.root), "1.2.4")
        manifest = json.loads(
            (self.root / LOCAL_SKILL / ".deltadocs-skill.json").read_text()
        )
        self.assertEqual(manifest["skill_version"], manifest["deltadocs_version"])

    def test_check_versions_rejects_generated_drift(self):
        (self.root / LOCAL_SKILL / "SKILL.md").write_text("stale")
        with self.assertRaises(ReleaseError):
            check_versions(self.root)

    def test_refresh_rejects_symlink_destination(self):
        shutil.rmtree(self.root / LOCAL_SKILL)
        (self.root / LOCAL_SKILL).symlink_to(self.base)
        with self.assertRaisesRegex(ReleaseError, "symlink"):
            refresh_skill(self.root, "1.2.3")

    def test_release_lock_prevents_parallel_execution(self):
        with release_lock(self.base / "locks"):
            with self.assertRaises(ReleaseError):
                with release_lock(self.base / "locks"):
                    pass

    def test_pages_gate_retains_published_version_policy(self):
        github = Mock()
        for draft, prerelease, allowed in (
            (True, False, False),
            (False, True, False),
            (False, False, True),
        ):
            github.release.return_value = {"draft": draft, "prerelease": prerelease}
            self.assertEqual(release_ci.pages_allowed(github, self.root), allowed)
        with self.assertRaisesRegex(ReleaseError, "Pages release tag"):
            release_ci.pages_allowed(github, self.root, "v1.2.4")


class GitHubReleaseTests(unittest.TestCase):
    def test_preflight_resolves_push_destination_and_rejects_existing_releases(self):
        for existing in (None, {"draft": True}, {"draft": False}):
            with self.subTest(existing=existing):
                runner = Mock()
                runner.git.return_value = "git@github.com:example/old-name.git"
                runner.run.side_effect = [
                    "",
                    json.dumps(
                        {
                            "nameWithOwner": "example/canonical",
                            "viewerPermission": "WRITE",
                        }
                    ),
                ]
                with patch.object(release, "GitHub") as github:
                    github.return_value.release.return_value = existing
                    if existing is None:
                        self.assertEqual(
                            release.github_preflight(runner, "1.2.4"),
                            "example/canonical",
                        )
                    else:
                        with self.assertRaisesRegex(ReleaseError, "already exists"):
                            release.github_preflight(runner, "1.2.4")
                    github.assert_called_once_with(runner, "example/canonical")
                    github.return_value.release.assert_called_once_with("v1.2.4")
                    self.assertEqual(
                        runner.run.call_args_list[0].args,
                        ("gh", "auth", "status", "--hostname", "github.com"),
                    )

    def test_preflight_rejects_read_only_access(self):
        runner = Mock()
        runner.git.return_value = "https://github.com/example/repo.git"
        runner.run.side_effect = [
            "",
            json.dumps({"nameWithOwner": "example/repo", "viewerPermission": "READ"}),
        ]
        with self.assertRaisesRegex(ReleaseError, "write access"):
            release.github_preflight(runner, "1.2.4")

    def test_preflight_rejects_ambiguous_or_non_github_push_destinations(self):
        for url in (
            "/tmp/local.git",
            "git@gitlab.com:example/repo.git",
            "git@github.com:example/one.git\ngit@github.com:example/two.git",
        ):
            with self.subTest(url=url):
                runner = Mock()
                runner.git.return_value = url
                with self.assertRaisesRegex(ReleaseError, "one origin push URL"):
                    release.github_preflight(runner, "1.2.4")
                runner.run.assert_not_called()

    def test_creation_uses_only_target_notes_and_publishes_existing_stable_tag(self):
        with tempfile.TemporaryDirectory() as temporary:
            runner = Runner(temporary, Path(temporary) / "release.log", verbose=False)
            notes = "# Changelog\n\n## v1.2.4\n\n### Fixed\n\n- New repair.\n\n## v1.2.3\n\nOld notes.\n"

            def create(*args):
                self.assertEqual(args[:4], ("gh", "release", "create", "v1.2.4"))
                for flag in ("--verify-tag", "--draft=false", "--prerelease=false"):
                    self.assertIn(flag, args)
                self.assertEqual(args[args.index("--repo") + 1], "example/repo")
                path = Path(args[args.index("--notes-file") + 1])
                self.assertEqual(path.read_text(), "### Fixed\n\n- New repair.\n")
                return "https://github.com/example/repo/releases/tag/v1.2.4"

            with patch.object(runner, "run", side_effect=create):
                url = release.create_github_release(
                    runner, "example/repo", "1.2.4", notes
                )
            self.assertTrue(url.endswith("v1.2.4"))

    def test_creation_failure_keeps_notes_and_prints_safe_recovery(self):
        with tempfile.TemporaryDirectory(prefix="release notes ") as temporary:
            runner = Runner(temporary, Path(temporary) / "release.log", verbose=False)
            with patch.object(
                runner, "run", side_effect=ReleaseError("network failure")
            ):
                with self.assertRaises(ReleaseError) as raised:
                    release.create_github_release(
                        runner, "example/repo", "1.2.4", "## v1.2.4\n\nNew notes.\n"
                    )
            self.assertIn(
                "Branch and tag were pushed and are preserved", str(raised.exception)
            )
            self.assertIn(
                "gh release view v1.2.4 --repo example/repo", str(raised.exception)
            )
            self.assertIn("gh release create v1.2.4", str(raised.exception))
            self.assertEqual(
                (Path(temporary) / "notes-v1.2.4.md").read_text(), "New notes.\n"
            )


class ParallelChecksTests(unittest.TestCase):
    def test_interpreters_overlap_with_separate_sources_outputs_and_logs(self):
        with tempfile.TemporaryDirectory() as temporary, redirect_stdout(StringIO()):
            root = Path(temporary) / "candidate"
            root.mkdir()
            (root / "source").write_text("candidate")
            (root / "source").chmod(0o755)
            (root / "link").symlink_to("source")
            log = Path(temporary) / "release.log"
            runner = Runner(root, log, verbose=False)
            barrier = threading.Barrier(2, timeout=5)
            roots = {}

            def check(worker, pythons):
                (python,) = pythons
                roots[python] = worker.root
                self.assertFalse(worker.verbose)
                self.assertEqual((worker.root / "link").read_text(), "candidate")
                self.assertTrue((worker.root / "source").stat().st_mode & 0o100)
                (worker.root / "site").mkdir()
                (worker.root / "site/index.html").write_text(python)
                barrier.wait()
                self.assertEqual((worker.root / "site/index.html").read_text(), python)
                worker.run(sys.executable, "-c", f"print('worker {python}')", live=True)

            with patch.object(release, "verify_python", side_effect=check):
                release.verify(runner)
            self.assertEqual(set(roots), {"3.11", "3.14"})
            self.assertEqual(len(set(roots.values())), 2)
            self.assertFalse((root / "site").exists())
            for python in roots:
                text = (log.parent / f"release-python-{python}.log").read_text()
                self.assertIn(f"worker {python}", text)
                other = "3.14" if python == "3.11" else "3.11"
                self.assertNotIn(f"worker {other}", text)
                self.assertFalse(roots[python].exists())

    def test_both_failures_are_reported_after_both_finish(self):
        with tempfile.TemporaryDirectory() as temporary, redirect_stdout(StringIO()):
            runner = Runner(temporary, Path(temporary) / "release.log", verbose=False)
            barrier = threading.Barrier(2, timeout=5)
            finished = set()

            def fail(worker, pythons):
                (python,) = pythons
                barrier.wait()
                finished.add(python)
                raise ReleaseError(f"broken {python}")

            with patch.object(release, "verify_python", side_effect=fail):
                with self.assertRaises(ReleaseError) as raised:
                    release.verify(runner)
            self.assertEqual(finished, {"3.11", "3.14"})
            for python in finished:
                self.assertIn(f"broken {python}", str(raised.exception))
                self.assertIn(f"release-python-{python}.log", str(raised.exception))

    def test_mutated_worker_source_blocks_success(self):
        with tempfile.TemporaryDirectory() as temporary, redirect_stdout(StringIO()):
            root = Path(temporary)
            (root / "source").write_text("candidate")

            def mutate(worker, pythons):
                if pythons == ("3.11",):
                    (worker.root / "source").write_text("modified")

            with patch.object(release, "verify_python", side_effect=mutate):
                with self.assertRaisesRegex(ReleaseError, "modified candidate source"):
                    release.verify(Runner(root, verbose=False))
            self.assertEqual((root / "source").read_text(), "candidate")


class PrimitiveTests(unittest.TestCase):
    def test_quiet_commands_keep_full_logs_for_success_and_failure(self):
        for live in (False, True):
            for code in (0, 1):
                with (
                    self.subTest(live=live, code=code),
                    tempfile.TemporaryDirectory() as temporary,
                ):
                    log = Path(temporary) / "release.log"
                    runner = Runner(temporary, log, verbose=False)
                    output = StringIO()
                    command = (
                        sys.executable,
                        "-c",
                        f"import sys; print('output details'); print('error details', file=sys.stderr); sys.exit({code})",
                    )
                    with redirect_stdout(output):
                        if code:
                            with self.assertRaises(ReleaseError) as raised:
                                runner.run(*command, live=live)
                            self.assertNotIn("\noutput details", str(raised.exception))
                            self.assertNotIn("\nerror details", str(raised.exception))
                        else:
                            self.assertEqual(
                                runner.run(*command, live=live), "output details"
                            )
                    self.assertEqual(output.getvalue(), "")
                    text = log.read_text()
                    self.assertIn("+ " + sys.executable, text)
                    self.assertIn("output details\n", text)
                    self.assertIn("error details\n", text)

    def test_verbose_commands_show_commands_and_both_output_streams(self):
        for live in (False, True):
            with self.subTest(live=live), tempfile.TemporaryDirectory() as temporary:
                output = StringIO()
                with redirect_stdout(output):
                    Runner(temporary, verbose=True).run(
                        sys.executable,
                        "-c",
                        "import sys; print('output details'); print('error details', file=sys.stderr)",
                        live=live,
                    )
                self.assertIn("+ " + sys.executable, output.getvalue())
                self.assertIn("output details\n", output.getvalue())
                self.assertIn("error details\n", output.getvalue())

    def test_semver(self):
        self.assertEqual(semver("v2.3.4"), (2, 3, 4))
        with self.assertRaises(ReleaseError):
            semver("2.03.4")

    def test_buffered_and_streamed_commands_have_closed_stdin(self):
        with tempfile.TemporaryDirectory() as temporary, redirect_stdout(StringIO()):
            runner = Runner(temporary)
            command = (
                sys.executable,
                "-c",
                "import sys; print(repr(sys.stdin.read()))",
            )
            self.assertEqual(runner.run(*command), "''")
            self.assertEqual(runner.run(*command, live=True), "''")

    def test_workflows_share_checks_without_preflight_dependency(self):
        self.assertFalse((ROOT / ".github/workflows/release-preflight.yml").exists())
        for filename in ("deltadocs.yml", "publish.yml"):
            text = (ROOT / ".github/workflows" / filename).read_text()
            self.assertIn("uses: ./.github/workflows/tests.yml", text)
            self.assertNotIn("verify-assets", text)
            self.assertNotIn(
                "workflow_dispatch:", text if filename == "publish.yml" else ""
            )
        shared = (ROOT / ".github/workflows/tests.yml").read_text()
        self.assertIn("if: always()", shared)
        self.assertIn('test "$RESULT" = success', shared)
        self.assertIn("['3.11', '3.14']", shared)
        self.assertIn("scripts/check_release.py", shared)

    def test_tag_mismatch_fails_before_verification(self):
        with (
            patch.object(sys, "argv", ["check_release.py", "--release-tag", "v0.0.0"]),
            patch.object(check_release, "verify") as verify,
            patch("sys.stderr", StringIO()),
        ):
            self.assertEqual(check_release.main(), 1)
            verify.assert_not_called()

    def test_draft_lookup_falls_back_to_list(self):
        github = GitHub(Mock(), "example/repo")
        github.optional = Mock(return_value=None)
        draft = {"tag_name": "v1.2.3", "draft": True}
        github.api = Mock(return_value=[draft])
        self.assertEqual(github.release("v1.2.3"), draft)


if __name__ == "__main__":
    unittest.main()
