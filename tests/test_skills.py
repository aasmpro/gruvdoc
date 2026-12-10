"""Portable resources, managed lifecycle and filesystem safety."""
import contextlib
import io
import json
import os
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

import yaml

from deltadocs import skills
from deltadocs.cli import main, setup


class SkillResourceTests(unittest.TestCase):
    def test_specification_and_all_relative_links(self):
        payload = skills.bundled()
        header = yaml.safe_load(payload['SKILL.md'].decode().split('---', 2)[1])
        self.assertEqual(header['name'], 'deltadocs')
        self.assertTrue(0 < len(header['description']) <= 1024)
        self.assertLessEqual(len(header['compatibility']), 500)
        self.assertTrue(all(isinstance(v, str) for v in header['metadata'].values()))
        self.assertEqual(header['metadata']['deltadocs-version'], skills.version('deltadocs'))
        self.assertEqual(header['metadata']['version'], skills.version('deltadocs'))
        self.assertEqual(len([p for p in payload if p.startswith('references/')]), 13)
        self.assertEqual(len([p for p in payload if p.startswith('assets/templates/')]), 9)
        for name, content in payload.items():
            for link in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', re.sub(r'`[^`]*`', '', content.decode())):
                if '://' in link:
                    continue
                resolved = os.path.normpath(str(Path(name).parent / link)).replace(os.sep, '/')
                self.assertIn(resolved, payload, f'{name}: {link}')


    def test_resources_support_zip_traversables(self):
        import zipfile
        payload = skills.bundled()
        with tempfile.TemporaryDirectory() as temporary:
            archive_path = Path(temporary) / 'resources.zip'
            with zipfile.ZipFile(archive_path, 'w') as archive:
                for name, content in payload.items():
                    archive.writestr('resources/skills/deltadocs/' + name, content)
            with zipfile.ZipFile(archive_path) as archive:
                with patch('deltadocs.skills.files', return_value=zipfile.Path(archive)):
                    self.assertEqual(skills.bundled(), payload)


class SkillTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.shared = self.root / skills.SHARED

    def install(self, agents=None, **options):
        return skills.install(self.root, agents, **options)

    def test_each_agent_and_multiple_agents(self):
        for agent, relative in skills.AGENTS.items():
            with self.subTest(agent=agent):
                self.install([agent])
                self.assertEqual((self.root / relative / 'SKILL.md').read_bytes(), skills.bundled()['SKILL.md'])
        self.assertEqual(len(skills.status(self.root)), 3)
        self.assertTrue((self.root / '.claude/skills/deltadocs').is_symlink())
        self.assertFalse(os.path.isabs(os.readlink(self.root / '.claude/skills/deltadocs')))
        self.assertEqual(self.install(list(skills.AGENTS)), skills.status(self.root))

    def test_copy_and_symlink_fallback(self):
        self.install(['claude-code'], copy=True)
        alias = self.root / '.claude/skills/deltadocs'
        self.assertFalse(alias.is_symlink())
        self.assertEqual((alias / 'SKILL.md').read_bytes(), skills.bundled()['SKILL.md'])
        with patch.object(Path, 'symlink_to', side_effect=OSError('not supported')):
            self.install(['opencode'])
        self.assertTrue((self.root / '.opencode/skills/deltadocs' / skills.MARKER).exists())

    def test_dry_runs_are_read_only(self):
        self.install(['claude-code'], dry_run=True)
        self.assertEqual(list(self.root.iterdir()), [])
        self.install(['claude-code'])
        before = (self.shared / skills.MARKER).read_bytes()
        skills.update(self.root, dry_run=True)
        skills.remove(self.root, dry_run=True)
        self.assertEqual((self.shared / skills.MARKER).read_bytes(), before)

    def test_modified_files_protected_and_force_preserves_unrelated(self):
        self.install()
        page = self.shared / 'SKILL.md'
        page.write_text('custom instructions')
        unrelated = self.shared / 'local.md'
        unrelated.write_text('keep me')
        (self.shared / 'local-empty-directory').mkdir()
        self.assertEqual(skills.status(self.root)[0]['state'], 'modified')
        for operation in (skills.install, skills.update, skills.remove):
            with self.assertRaisesRegex(ValueError, 'modified'):
                operation(self.root)
            self.assertEqual(page.read_text(), 'custom instructions')
        skills.update(self.root, force=True)
        self.assertEqual(page.read_bytes(), skills.bundled()['SKILL.md'])
        self.assertEqual(unrelated.read_text(), 'keep me')
        skills.remove(self.root)
        self.assertFalse(page.exists())
        self.assertTrue((self.shared / 'local-empty-directory').is_dir())
        self.assertEqual(unrelated.read_text(), 'keep me')

    def test_missing_and_outdated_files(self):
        self.install()
        marker = self.shared / skills.MARKER
        data = json.loads(marker.read_text())
        data['deltadocs_version'] = '0.1.0'
        marker.write_text(json.dumps(data))
        self.assertEqual(skills.status(self.root)[0]['state'], 'outdated')
        skills.update(self.root)
        (self.shared / 'references/setup.md').unlink()
        self.assertEqual(skills.status(self.root)[0]['state'], 'modified')
        with self.assertRaises(ValueError):
            skills.update(self.root)
        skills.update(self.root, force=True)
        self.assertTrue((self.shared / 'references/setup.md').is_file())

    def test_unmanaged_and_incompatible_installations_never_adopted(self):
        self.shared.mkdir(parents=True)
        (self.shared / 'SKILL.md').write_bytes(skills.bundled()['SKILL.md'])
        with self.assertRaisesRegex(ValueError, 'unmanaged'):
            self.install(force=True)
        (self.shared / skills.MARKER).write_text('{"format": 99}')
        self.assertEqual(skills.status(self.root)[0]['state'], 'conflict')
        with self.assertRaises(ValueError):
            skills.remove(self.root, force=True)

    def test_conflict_preflight_leaves_no_partial_install(self):
        alias = self.root / '.claude/skills/deltadocs'
        alias.parent.mkdir(parents=True)
        alias.write_text('existing')
        with self.assertRaises(ValueError):
            self.install(['claude-code'])
        self.assertFalse(self.shared.exists())
        self.assertEqual(alias.read_text(), 'existing')

    def test_symlink_parents_targets_and_managed_files_rejected(self):
        with tempfile.TemporaryDirectory() as external:
            (self.root / '.agents').symlink_to(external, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, 'Symlink parent'):
                self.install()
            self.assertEqual(list(Path(external).iterdir()), [])
            (self.root / '.agents').unlink()
            self.shared.parent.mkdir(parents=True)
            self.shared.symlink_to(external, target_is_directory=True)
            with self.assertRaises(ValueError):
                self.install(force=True)
            self.shared.unlink()
            self.install()
            page = self.shared / 'SKILL.md'
            page.unlink()
            page.symlink_to(Path(external) / 'secret')
            for operation in (skills.update, skills.remove):
                with self.assertRaises(ValueError):
                    operation(self.root, force=True)
            self.assertEqual(list(Path(external).iterdir()), [])

    def test_cross_platform_path_traversal_is_rejected(self):
        for path in ('../outside', '/outside', 'C:/outside', 'C:outside', 'a\\..\\outside'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                skills.safe_path(self.root, path)

    def test_manifest_paths_cannot_escape(self):
        self.install()
        marker = self.shared / skills.MARKER
        data = json.loads(marker.read_text())
        data['hashes']['../../../../outside'] = '0' * 64
        marker.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            skills.remove(self.root, force=True)
        self.assertTrue((self.shared / 'SKILL.md').exists())

    def test_broken_alias_repaired_and_shared_retained(self):
        self.install(['claude-code'])
        alias = self.root / '.claude/skills/deltadocs'
        import shutil
        shutil.rmtree(self.shared)
        self.assertEqual(skills.status(self.root, ['claude-code'])[1]['state'], 'broken-link')
        self.install(['claude-code'])
        self.assertTrue((alias / 'SKILL.md').exists())
        skills.remove(self.root, ['codex'])
        self.assertTrue((alias / 'SKILL.md').exists())
        skills.remove(self.root)
        self.assertFalse(alias.is_symlink())
        self.assertFalse(self.shared.exists())

    def test_alias_removal_does_not_remove_shared(self):
        self.install(['claude-code'])
        skills.remove(self.root, ['claude-code'])
        self.assertTrue((self.shared / 'SKILL.md').exists())
        self.assertFalse((self.root / '.claude/skills/deltadocs').exists())

    def test_rollback_on_interrupted_commit(self):
        self.install(['claude-code'], copy=True)
        before = (self.shared / skills.MARKER).read_bytes()
        real_rename = Path.rename
        calls = 0
        def fail_once(path, destination):
            nonlocal calls
            calls += 1
            if calls == 4:
                raise PermissionError('interrupted')
            return real_rename(path, destination)
        payload = skills.bundled()
        payload['references/new.md'] = b'new reference'
        with patch('deltadocs.skills.bundled', return_value=payload), patch.object(Path, 'rename', fail_once):
            with self.assertRaises(PermissionError):
                skills.update(self.root)
        self.assertEqual((self.shared / skills.MARKER).read_bytes(), before)
        self.assertFalse((self.shared / 'references/new.md').exists())
        self.assertEqual(list(self.root.glob('.deltadocs-skill-*')), [])

    def test_permission_failure_cleans_staging(self):
        with patch('deltadocs.skills._write_payload', side_effect=PermissionError('denied')):
            with self.assertRaises(PermissionError):
                self.install()
        self.assertFalse(self.shared.exists())
        self.assertEqual(list(self.root.glob('.deltadocs-skill-*')), [])

    def test_export_is_complete_and_refuses_existing(self):
        destination = self.root / 'exported'
        skills.export(destination)
        self.assertFalse((destination / skills.MARKER).exists())
        for name, content in skills.bundled().items():
            self.assertEqual((destination / name).read_bytes(), content)
        with self.assertRaises(FileExistsError):
            skills.export(destination)

    def test_new_resource_collision_preserves_untracked_file(self):
        self.install()
        local = self.shared / 'references/new.md'
        local.write_text('my notes')
        payload = skills.bundled()
        payload['references/new.md'] = b'upstream addition'
        with patch('deltadocs.skills.bundled', return_value=payload):
            with self.assertRaisesRegex(ValueError, 'untracked'):
                skills.update(self.root, force=True)
        self.assertEqual(local.read_text(), 'my notes')

    def test_managed_directory_conflict_is_preflighted(self):
        self.install()
        page = self.shared / 'SKILL.md'
        page.unlink()
        page.mkdir()
        (page / 'local.md').write_text('keep')
        for operation in (skills.update, skills.remove):
            with self.assertRaises(ValueError):
                operation(self.root, force=True)
        self.assertTrue((self.shared / 'references/setup.md').exists())
        self.assertEqual((page / 'local.md').read_text(), 'keep')

    def test_unknown_agent_and_no_install_update(self):
        with self.assertRaises(ValueError):
            self.install(['unknown'])
        with self.assertRaisesRegex(ValueError, 'No skill installation'):
            skills.update(self.root)


class SkillCliTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        previous = Path.cwd()
        os.chdir(temporary.name)
        self.addCleanup(os.chdir, previous)

    def command(self, *args):
        output = io.StringIO()
        with patch('sys.argv', ['deltadocs', *args]), contextlib.redirect_stdout(output):
            main()
        return output.getvalue()

    def test_cli_lifecycle_json_and_export(self):
        self.command('skill', 'install', '--all', '--copy')
        report = json.loads(self.command('skill', 'status', '--json'))
        self.assertTrue(all(item['state'] == 'current' for item in report))
        self.command('skill', 'update')
        self.command('skill', 'remove', '--all')
        self.command('export', 'skill', 'portable')
        self.assertTrue(Path('portable/references/themes.md').exists())

    def test_non_interactive_setup_repeatable_and_preserves_existing(self):
        with patch('deltadocs.cli.ask', side_effect=AssertionError('unexpected prompt')):
            self.command('setup', '--non-interactive', '--agents', 'codex,claude-code')
            before = Path('deltadocs.toml').read_bytes()
            Path('docs/index.md').write_text('# Customized\n')
            self.command('setup', '--non-interactive')
        self.assertEqual(Path('deltadocs.toml').read_bytes(), before)
        self.assertEqual(Path('docs/index.md').read_text(), '# Customized\n')
        self.assertFalse(Path('.github').exists())
        self.assertTrue(Path('.claude/skills/deltadocs/SKILL.md').exists())

    def test_setup_no_skill_and_explicit_metadata(self):
        self.command('setup', '--non-interactive', '--no-skill', '--name', 'Example', '--site-url', 'https://example.com/', '--workflow')
        self.assertFalse(Path('.agents').exists())
        self.assertIn('Example', Path('deltadocs.toml').read_text())
        self.assertTrue(Path('.github/workflows/deltadocs.yml').exists())

    def test_optional_install_failure_and_invalid_selection(self):
        with patch('deltadocs.skills.install', side_effect=PermissionError('denied')), contextlib.redirect_stderr(io.StringIO()) as output:
            self.command('setup', '--non-interactive')
        self.assertIn('optional skill installation failed', output.getvalue())
        self.assertTrue(Path('deltadocs.toml').exists())
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            self.command('setup', '--non-interactive', '--agents', 'unknown')
        self.assertEqual(error.exception.code, 1)

    def test_setup_symlink_destination_rejected_before_writes(self):
        Path('real').mkdir()
        Path('docs').symlink_to('real', target_is_directory=True)
        with self.assertRaises(ValueError), contextlib.redirect_stdout(io.StringIO()):
            setup(True, skill=False)
        self.assertFalse(Path('deltadocs.toml').exists())
        self.assertFalse(Path('real/index.md').exists())
