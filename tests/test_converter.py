"""Configuration coverage and migration tests for the pinned engine."""
from copy import deepcopy
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest

from deltadocs.config import normalize, serialize, generate
from deltadocs.converter import convert_data, convert_file
from deltadocs.runtime import prepare


class ConverterTests(unittest.TestCase):
    def roundtrip(self, project):
        converted = convert_data({'project': project})
        text = serialize(converted)
        self.assertNotIn('[project.', text)
        return prepare(tomllib.loads(text))

    def test_native_options_are_preserved(self):
        source = {
            'site_name': 'Native', 'site_url': 'https://example.com/',
            'site_author': 'Author', 'site_description': 'Description',
            'docs_dir': 'manual', 'site_dir': 'public', 'dev_addr': '127.0.0.1:8123',
            'watch': ['src'], 'strict': True, 'use_directory_urls': False,
            'exclude_docs': '/private/', 'draft_docs': '/drafts/',
            'extra_css': ['custom.css'], 'extra_javascript': [{'path': 'custom.js', 'type': 'module', 'async': True}],
            'extra_templates': ['custom.html'], 'hooks': ['hooks.py'],
            'google_analytics': ['tracking-id', 'auto'],
            'repo_name': 'Repo', 'repo_url': 'https://github.com/example/repo',
            'edit_uri': 'edit/main/manual/', 'edit_uri_template': 'edit/main/{path}',
            'remote_branch': 'pages', 'remote_name': 'upstream',
            'copyright': '<b>Copyright</b>',
            'nav': [{'Home': 'index.md'}, {'Guide': ['guide.md']}],
            'not_in_nav': '/hidden/',
            'validation': {'unresolved_references': True, 'unused_footnotes': True},
            'extra': {'generator': False, 'social': [{'icon': 'fontawesome/brands/github', 'link': 'https://github.com/example'}], 'analytics': {'provider': 'custom', 'property': '123'}, 'custom': {'answer': 42}},
            'theme': {'name': 'zensical', 'language': 'de', 'direction': 'rtl', 'logo': 'logo.svg', 'favicon': 'icon.png', 'custom_dir': 'templates', 'font': False, 'static_templates': ['custom.html'], 'palette': [{'scheme': 'default', 'primary': 'indigo', 'toggle': {'icon': 'lucide/moon', 'name': 'Dark'}}, {'scheme': 'slate', 'primary': 'pink'}], 'features': ['navigation.tabs', 'toc.follow', 'search.share']},
            'markdown_extensions': {'pymdownx.keys': {}, 'toc': {'permalink': '#'}},
            'plugins': [{'search': {}}, {'tags': {'enabled': False}}, {'tags': {'enabled': True}}],
        }
        before = deepcopy(source)
        result = self.roundtrip(source)
        for key, value in source.items():
            if key == 'theme':
                for name, setting in value.items():
                    if name == 'features':
                        self.assertEqual(set(result[key][name]), set(setting))
                    else:
                        self.assertEqual(result[key][name], setting, name)
            else:
                self.assertEqual(result[key], value, key)
        self.assertEqual(source, before)
        self.assertNotIn('llmstxt', result['plugins'])

    def test_optional_shapes(self):
        for theme in ('zensical', {'font': False, 'palette': []}, {'palette': {'scheme': 'slate', 'primary': 'indigo'}}):
            result = self.roundtrip({'site_name': 'Example', 'theme': theme, 'validation': False, 'plugins': [], 'markdown_extensions': ['tables', {'toc': {'permalink': True}}]})
            self.assertFalse(result['validation'])
            self.assertEqual(result['plugins'], [])
            self.assertEqual(result['markdown_extensions'][0], 'tables')
        self.assertNotIn('theme', self.roundtrip({'site_name': 'Example'}))

    def test_full_export(self):
        config = normalize(tomllib.loads(generate('full', {})))['project']
        for key in ('docs_dir', 'site_dir', 'dev_addr', 'watch', 'strict', 'exclude_docs', 'extra_css', 'extra_javascript', 'extra_templates'):
            self.assertIn(key, config)
        self.assertIn('language', config['theme'])
        self.assertIn('unresolved_footnotes', config['validation'])
        self.assertIn('# mkdocstrings', generate('full', {}))

    def test_conversion_cli_and_strict_build(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            source = directory / 'zensical.toml'
            source.write_text('[project]\nsite_name = "Converted"\ncopyright = "Copyright Example"\n[project.theme]\nname="deltadocs"\nfont=false\n[project.extra]\nsocial=[{icon="fontawesome/brands/github",link="https://github.com/example"}]\n')
            original = source.read_bytes()
            (directory / 'docs').mkdir()
            (directory / 'docs/index.md').write_text('# Home\n')
            def run(*args):
                return subprocess.run([sys.executable, '-c', 'from deltadocs import main; main()', *args], cwd=directory, text=True, capture_output=True)
            result = run('migrate', 'zensical.toml')
            self.assertEqual(result.returncode, 0, result.stderr)
            output = directory / 'deltadocs.toml'
            config = tomllib.loads(output.read_text())
            self.assertEqual(config['project']['name'], 'Converted')
            self.assertFalse(config['project']['defaults'])
            self.assertEqual(config['footer']['social'][0]['url'], 'https://github.com/example')
            self.assertEqual(source.read_bytes(), original)
            before = output.read_bytes()
            self.assertNotEqual(run('migrate', 'zensical.toml').returncode, 0)
            self.assertEqual(output.read_bytes(), before)
            result = run('build', '--strict')
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn('Copyright Example', (directory / 'site/index.html').read_text())
            with self.assertRaises(ValueError):
                convert_file(source, source)
            with self.assertRaises(ValueError):
                convert_file(source, directory / 'nested/config.toml')
