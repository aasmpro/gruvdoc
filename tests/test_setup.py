"""Setup must use existing values without dropping advanced settings."""
import contextlib
import io
import os
from pathlib import Path
from types import SimpleNamespace
import tempfile
import tomllib
import unittest
from unittest.mock import patch

from deltadocs.cli import setup
from deltadocs.config import normalize
from deltadocs.icons import ICON_SETS
from deltadocs.setup_config import discover


class SetupImportTests(unittest.TestCase):
    def setUp(self):
        previous = Path.cwd()
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        os.chdir(temporary.name)
        self.addCleanup(os.chdir, previous)

    def run_setup(self, edits=None):
        prompts = {}
        def prompt(message, **options):
            if message == 'AI coding agents':
                options['default'] = [choice.value for choice in options['choices'] if choice.checked]
            prompts[message] = options
            return SimpleNamespace(message=message, **options)
        def answer(question):
            if hasattr(question, 'choices'):
                for value in question.default if isinstance(question.default, list) else [question.default]:
                    self.assertIn(value, [getattr(choice, "value", choice) for choice in question.choices])
            return (edits or {}).get(question.message, question.default)
        with patch('sys.stdin.isatty', return_value=True), patch('questionary.text', side_effect=prompt), patch('questionary.select', side_effect=prompt), patch('deltadocs.cli.SchemeQuestion', side_effect=prompt), patch('questionary.confirm', side_effect=prompt), patch('questionary.checkbox', side_effect=prompt), patch('deltadocs.cli.ColorQuestion', side_effect=prompt), patch('deltadocs.cli.ask', side_effect=answer), patch('deltadocs.cli.confirm', return_value=True), contextlib.redirect_stdout(io.StringIO()):
            setup()
        return prompts, normalize(tomllib.loads(Path('deltadocs.toml').read_text()))['project']

    def test_zensical_values_and_advanced_settings(self):
        source = Path('zensical.toml')
        source.write_text('''[project]
site_name = "Existing docs"
site_url = "https://example.com/"
site_author = "Existing author"
site_description = "Existing description"
docs_dir = "manual"
repo_url = "https://github.com/example/docs"
nav = [{Home = "index.md"}]
[project.theme]
name = "zensical"
features = ["navigation.tabs", "toc.follow", "search.share"]
[project.theme.palette]
scheme = "slate"
primary = "indigo"
accent = "pink"
[project.theme.font]
text = "Noto Sans"
code = "Fira Code"
[project.plugins.macros]
module_name = "custom_macros"
''')
        before = source.read_bytes()
        prompts, result = self.run_setup({'Project name': 'Updated docs'})
        for message, value in (('Project name', 'Existing docs'), ('Site URL (optional)', 'https://example.com/'), ('Author (optional)', 'Existing author'), ('Description (optional)', 'Existing description'), ('Palette', 'slate'), ('Primary color', 'indigo'), ('Accent color', 'pink'), ('Text font', 'Noto Sans'), ('Code font', 'Fira Code')):
            self.assertEqual(prompts[message]['default'], value)
        self.assertEqual(result['site_name'], 'Updated docs')
        self.assertEqual(result['repo']['url'], 'https://github.com/example/docs')
        self.assertEqual(result['plugins']['macros']['module_name'], 'custom_macros')
        self.assertIn('toc.follow', result['nav']['features'])
        self.assertFalse(result['defaults'])
        self.assertEqual(result['theme']['name'], 'zensical')
        self.assertTrue(Path('manual/index.md').exists())
        self.assertFalse(Path('docs').exists())
        self.assertEqual(source.read_bytes(), before)

    def test_mkdocs_yaml_and_tags(self):
        Path('base.yml').write_text('site_author: Inherited Author\nplugins:\n  search: null\n')
        Path('mkdocs.yml').write_text('''INHERIT: base.yml
site_name: YAML docs
site_url: !ENV [DELTADOCS_TEST_URL, "https://fallback.example/"]
site_description: YAML description
theme:
  name: material
  palette:
    scheme: default
    primary: indigo
    accent: pink
  font:
    text: Noto Sans
    code: Fira Code
markdown_extensions:
  pymdownx.emoji:
    emoji_index: !!python/name:material.extensions.emoji.twemoji
extra:
  social:
    - icon: fontawesome/brands/github
      link: https://github.com/example
''')
        before = Path('mkdocs.yml').read_bytes()
        with patch.dict(os.environ, {'DELTADOCS_TEST_URL': 'https://env.example/'}):
            prompts, result = self.run_setup()
        self.assertEqual(prompts['Project name']['default'], 'YAML docs')
        self.assertEqual(prompts['Author (optional)']['default'], 'Inherited Author')
        self.assertEqual(prompts['Site URL (optional)']['default'], 'https://env.example/')
        self.assertEqual(result['plugins']['search'], {})
        self.assertEqual(result['footer']['social'][0]['url'], 'https://github.com/example')
        self.assertEqual(result['markdown_extensions']['pymdownx.emoji']['emoji_index'], 'material.extensions.emoji.twemoji')
        self.assertEqual(Path('mkdocs.yml').read_bytes(), before)

    def test_precedence_and_existing_deltadocs(self):
        Path('deltadocs.toml').write_text('[project]\nname="Delta existing"\n[theme]\nmode="opaque"\n[theme.font]\ntext="Custom Font"\ncode="Fira Code"\ndiagram="Roboto"\n')
        Path('zensical.toml').write_text('[project]\nsite_name="Other"\n')
        Path('mkdocs.yml').write_text('site_name: YAML\n')
        source, _, ignored = discover()
        self.assertEqual(source.name, 'deltadocs.toml')
        self.assertEqual([path.name for path in ignored], ['zensical.toml', 'mkdocs.yml'])
        prompts, result = self.run_setup()
        self.assertEqual(prompts['Project name']['default'], 'Delta existing')
        self.assertEqual(prompts['Theme mode']['default'], 'opaque')
        self.assertEqual(prompts['Diagram font']['default'], 'Roboto')
        self.assertEqual(result['theme']['mode'], 'opaque')

    def test_palettes_and_disabled_fonts_are_preserved(self):
        Path('zensical.toml').write_text('[project]\nsite_name="Multi"\n[project.theme]\nfont=false\n[[project.theme.palette]]\nscheme="default"\n[[project.theme.palette]]\nscheme="slate"\n')
        prompts, result = self.run_setup()
        self.assertEqual(prompts['Palette']['default'], 'Keep existing palette list')
        self.assertNotIn('Text font', prompts)
        self.assertFalse(result['theme']['font'])
        self.assertEqual(len(result['theme']['palette']), 2)

    def test_section_order_and_edited_values_are_saved_in_basic(self):
        prompts, result = self.run_setup({
            'Repository name (optional)': 'Example',
            'Repository URL (optional)': 'https://github.com/example/docs',
            'Repository position': 'footer',
            'Diagram colors': 'custom',
            'Custom diagram colors (comma-separated names or hex)': 'dark-blue, dark-green',
            'Diagram palette mode': 'strict',
        })
        order = list(prompts)
        markers = ['Project name', 'Repository name (optional)', 'Theme mode', 'Palette', 'Diagram colors', 'Text font', 'Install GitHub Pages workflow?']
        self.assertEqual([order.index(key) for key in markers], sorted(order.index(key) for key in markers))
        self.assertEqual(result['repo']['position'], 'footer')
        self.assertNotIn('Navigation features (comma-separated)', prompts)
        self.assertNotIn('Hide pages from navigation (optional)', prompts)
        self.assertEqual(result['theme']['palette']['diagram'], ['dark-blue', 'dark-green'])
        self.assertEqual(result['theme']['palette']['diagram_mode'], 'strict')
        self.assertNotIn('Keep existing footer notes and social links?', prompts)
        self.assertTrue(prompts['Install GitHub Pages workflow?']['default'])

    def test_named_scheme_needs_no_variant_prompts(self):
        prompts, result = self.run_setup({'Palette': 'catppuccin-latte'})
        self.assertNotIn('Dark variant', prompts)
        self.assertNotIn('Light variant', prompts)
        self.assertNotIn('variant', result['theme']['palette'])
        self.assertEqual(result['theme']['palette']['scheme'], 'catppuccin-latte')

    def test_icon_set_selection_is_saved_in_both_modes(self):
        for mode in ('basic', 'full'):
            with self.subTest(mode=mode):
                Path('deltadocs.toml').unlink(missing_ok=True)
                prompts, result = self.run_setup({'Config file mode': mode, 'Icon set': 'tabler'})
                self.assertEqual(prompts['Icon set']['choices'], list(ICON_SETS))
                self.assertEqual(prompts['Icon set']['default'], 'lucide')
                self.assertEqual(result['theme']['icon_set'], 'tabler')

    def test_existing_icon_set_and_overrides_are_preserved(self):
        Path('deltadocs.toml').write_text('[theme]\nicon_set="phosphor"\n[theme.icon]\nsearch="lucide/search"\n')
        prompts, result = self.run_setup()
        self.assertEqual(prompts['Icon set']['default'], 'phosphor')
        self.assertEqual(result['theme']['icon_set'], 'phosphor')
        _, result = self.run_setup({'Icon set': 'remix'})
        self.assertEqual(result['theme']['icon_set'], 'remix')
        self.assertEqual(result['theme']['icon']['search'], 'lucide/search')

    def test_interactive_agent_selection(self):
        prompts, _ = self.run_setup({'AI coding agents': ['claude-code', 'opencode']})
        self.assertEqual(prompts['AI coding agents']['default'], ['codex'])
        self.assertTrue(Path('.claude/skills/deltadocs/SKILL.md').exists())
        self.assertTrue(Path('.opencode/skills/deltadocs/references/themes.md').exists())

    def test_interactive_skill_opt_out(self):
        prompts, _ = self.run_setup({'Install the official DeltaDocs skill?': False})
        self.assertNotIn('AI coding agents', prompts)
        self.assertFalse(Path('.agents').exists())

    def test_final_cancellation_creates_no_files(self):
        def prompt(message, **options):
            if message == 'AI coding agents':
                options['default'] = [choice.value for choice in options['choices'] if choice.checked]
            return SimpleNamespace(message=message, **options)
        def answer(question):
            return False if question.message == 'Write these files?' else question.default
        with patch('sys.stdin.isatty', return_value=True), patch('questionary.text', side_effect=prompt), patch('questionary.select', side_effect=prompt), patch('deltadocs.cli.SchemeQuestion', side_effect=prompt), patch('questionary.confirm', side_effect=prompt), patch('questionary.checkbox', side_effect=prompt), patch('deltadocs.cli.ColorQuestion', side_effect=prompt), patch('deltadocs.cli.ask', side_effect=answer), contextlib.redirect_stdout(io.StringIO()):
            setup()
        self.assertEqual(list(Path('.').iterdir()), [])

    def test_unsafe_yaml_tags_are_not_executed(self):
        Path('mkdocs.yml').write_text('site_name: !!python/object/apply:os.system ["touch executed"]\n')
        with self.assertRaises(ValueError):
            discover()
        self.assertFalse(Path('executed').exists())

    def test_errors_and_cancellation_do_not_write(self):
        Path('mkdocs.yaml').write_text('site_name: [broken')
        with self.assertRaises(ValueError):
            discover()
        self.assertFalse(Path('deltadocs.toml').exists())
        Path('mkdocs.yaml').write_text('site_name: Valid\ncustom:\n  value: null\n')
        with self.assertRaisesRegex(ValueError, 'null'):
            discover()
        Path('mkdocs.yaml').write_text('INHERIT: mkdocs.yaml\n')
        with self.assertRaisesRegex(ValueError, 'cycle'):
            discover()
        Path('mkdocs.yaml').write_text('site_name: Valid\n')
        with patch('sys.stdin.isatty', return_value=True), patch('deltadocs.cli.ask', side_effect=KeyboardInterrupt), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(KeyboardInterrupt):
                setup()
        self.assertFalse(Path('deltadocs.toml').exists())
        self.assertEqual(Path('mkdocs.yaml').read_text(), 'site_name: Valid\n')
