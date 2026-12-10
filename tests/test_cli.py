import contextlib
import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest
from unittest.mock import patch

from deltadocs.config import COLORS, defaults, generate, merge, resolve_fonts, resolve_diagram_palette, resolve_repo, normalize, resolve_nav, resolve_links
from deltadocs.cli import main, setup, workflow, write

def load_config(text):
    return normalize(tomllib.loads(text))


ROOT = Path(__file__).resolve().parents[1]


class ConfigTests(unittest.TestCase):
    def test_generated_palettes_use_explicit_modes(self):
        from deltadocs.runtime import prepare
        settings = {'theme': {'palette': {
            'scheme': {'dark': 'catppuccin-mocha', 'light': 'catppuccin-latte'},
            'primary': 'blue', 'accent': 'green', 'code': 'inherit',
            'diagram': ['blue', 'green'], 'colored_bg_tint': 20,
        }}}
        for mode in ('basic', 'full'):
            with self.subTest(mode=mode):
                generated = load_config(generate(mode, normalize(settings)))
                palette = generated['project']['theme']['palette']
                self.assertEqual(palette['scheme'], settings['theme']['palette']['scheme'])
                for key in ('primary', 'accent', 'code', 'diagram', 'colored_bg_tint'):
                    self.assertEqual(palette[key], {side: settings['theme']['palette'][key] for side in ('dark', 'light')})
                self.assertEqual(prepare(generated)['extra']['deltadocs']['palette_modes'],
                                 prepare(settings)['extra']['deltadocs']['palette_modes'])

    def test_modes_and_merge(self):
        settings = {'project': {'site_name': 'Quotes " and \\ and\nnewlines', 'theme': {'surface_mode': 'opaque'}}}
        basic = load_config(generate('basic', settings))
        full = load_config(generate('full', settings))
        self.assertNotIn('plugins', basic['project'])
        self.assertNotIn('features', basic['project']['theme'])
        self.assertEqual(merge(defaults(), basic), full)
        self.assertEqual(full['project']['theme']['surface_mode'], 'opaque')
        self.assertEqual(merge({'a': [1]}, {'a': []}), {'a': []})

    def test_fonts(self):
        config = defaults()
        config['project']['theme']['font']['diagram'] = 'Fira Code'
        resolve_fonts(config)
        resolve_fonts(config)
        self.assertEqual(len(config['project']['extra_css']), 1)
        self.assertIn('Fira+Code', config['project']['extra_css'][0])
        config = defaults()
        config['project']['theme']['font']['diagram'] = 'JetBrains Mono, monospace'
        resolve_fonts(config)
        self.assertEqual(config['project']['extra_css'], [])

    def test_diagram_palette_modes(self):
        for mode, strict, shades in (("palette", False, False), ("strict", True, False), ("shades", True, True)):
            config = defaults()
            config['project']['theme']['palette'].update(diagram=['dark-blue', 'dark-green'], diagram_mode=mode)
            result = resolve_diagram_palette(config)['project']['theme']['diagrams']['palette']
            self.assertEqual(result, {'colors': ['dark-blue', 'dark-green'], 'strict': strict, 'shades': shades})
        config = defaults()
        config['project']['theme']['palette'].update(primary='black', accent='dark-green', diagram_mode='strict')
        self.assertTrue(resolve_diagram_palette(config)['project']['theme']['diagrams']['palette']['inherit'])
        for value in ([], 'invalid', ['invalid']):
            config = defaults()
            config['project']['theme']['palette']['diagram'] = value
            with self.assertRaises(ValueError):
                resolve_diagram_palette(config)

    def test_repository_settings(self):
        config = defaults()
        config['project']['repo'] = {'name': 'Example', 'url': 'https://github.com/example/docs', 'edit_uri': 'edit/main/docs/', 'position': 'footer'}
        project = resolve_repo(config)['project']
        self.assertNotIn('repo', project)
        self.assertEqual(project['repo_name'], 'Example')
        self.assertEqual(project['repo_url'], 'https://github.com/example/docs')
        self.assertEqual(project['edit_uri'], 'edit/main/docs/')
        self.assertEqual(project['extra']['deltadocs']['repo_position'], 'footer')
        config = defaults()
        config['project']['repo']['position'] = 'invalid'
        with self.assertRaises(ValueError):
            resolve_repo(config)

    def test_navigation_settings(self):
        config = defaults()
        config['project']['nav'] = {'features': ['tabs', 'instant'], 'exclude': '/drafts/', 'items': [{'Home': 'index.md'}]}
        project = resolve_nav(config)['project']
        self.assertEqual(project['nav'], [{'Home': 'index.md'}])
        self.assertEqual(project['not_in_nav'], '/drafts/')
        self.assertIn('navigation.tabs', project['theme']['features'])
        self.assertIn('content.code.copy', project['theme']['features'])
        config = defaults()
        config['project']['nav']['features'] = []
        self.assertFalse(any(item.startswith('navigation.') for item in resolve_nav(config)['project']['theme']['features']))

    def test_social_and_footer_sections(self):
        config = defaults()
        config['project']['footer']['social'] = [{'icon': 'fontawesome/brands/github', 'url': 'https://github.com/example'}]
        config['project']['footer']['note'] = []
        project = resolve_links(config)['project']
        self.assertNotIn('social', project)
        self.assertNotIn('footer', project)
        self.assertEqual(project['extra']['footer'], [])
        self.assertEqual(project['extra']['social'][0]['link'], 'https://github.com/example')

    def test_flowchart_overrides(self):
        for mode, strict, shades in (("palette", False, False), ("strict", True, False), ("shades", True, True)):
            config = defaults()
            config['project']['theme'].setdefault('diagrams', {})['flowchart'] = {'palette': ['dark-blue', 'dark-green'], 'palette_mode': mode, 'font': 'Roboto Mono'}
            resolve_fonts(config)
            result = resolve_diagram_palette(config)['project']['theme']['diagrams']['flowchart']
            self.assertEqual(result['palette'], {'colors': ['dark-blue', 'dark-green'], 'strict': strict, 'shades': shades})
            self.assertEqual(result['font'], 'Roboto Mono')
            self.assertIn('Roboto+Mono', config['project']['extra_css'][0])
        config = defaults()
        config['project']['theme'].setdefault('diagrams', {})['flowchart'] = {'palette_mode': 'strict'}
        self.assertTrue(resolve_diagram_palette(config)['project']['theme']['diagrams']['flowchart']['palette']['inherit'])

    def test_resources(self):
        self.assertEqual(workflow(), (ROOT / 'src/deltadocs/resources/deltadocs.yml').read_text())
        self.assertNotIn('release_ci.py', workflow())
        self.assertNotIn('release-preflight', workflow())
        assets = ROOT / 'src/deltadocs/overrides/assets/stylesheets'
        for color in COLORS:
            self.assertIn(f'"{color}"', (assets / 'primary.css').read_text())
            self.assertIn(f'"{color}"', (assets / 'accent.css').read_text())


class CliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)

    def command(self, *args):
        return subprocess.run([sys.executable, '-c', 'from deltadocs import main; main()', *args], cwd=self.directory, stdin=subprocess.DEVNULL, text=True, capture_output=True, timeout=60)

    def test_exports(self):
        for mode in ('basic', 'full'):
            result = self.command('export', 'config', mode)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(self.command('export', 'config', mode).returncode, 1)
            (self.directory / 'deltadocs.toml').unlink()
        self.assertEqual(self.command('export', 'config').returncode, 1)
        self.assertEqual(self.command('export', 'workflow').returncode, 0)
        self.assertEqual(self.command('export', 'workflow').returncode, 1)
        self.assertEqual(self.command('export', 'theme', 'theme').returncode, 0)
        self.assertTrue((self.directory / 'theme/main.html').exists())
        self.assertEqual(self.command('export', 'theme', 'theme').returncode, 1)
        self.assertNotEqual(self.command('export-theme', 'old').returncode, 0)
        self.assertNotEqual(self.command('export', 'old').returncode, 0)
        self.assertEqual(self.command('build', '--help').returncode, 0)
        self.assertEqual(self.command('serve', '--help').returncode, 0)

    def test_repository_position_in_built_pages(self):
        (self.directory / 'docs').mkdir()
        (self.directory / 'docs/index.md').write_text('# Repository position\n')
        for position in ('footer', 'header'):
            with self.subTest(position=position):
                (self.directory / 'deltadocs.toml').write_text(
                    '[project]\nname="Repository test"\n'
                    '[repo]\nurl="https://github.com/example/docs"\n'
                    f'position="{position}"\n'
                    '[theme]\nfont=false\n'
                    '[plugins.privacy]\nenabled=false\n'
                )
                result = self.command('build', '--strict')
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                html = (self.directory / 'site/index.html').read_text()
                before_footer, footer = html.split('<footer', 1)
                self.assertEqual('deltadocs-footer-source' in footer, position == 'footer')
                self.assertEqual('md-header__source' in before_footer, position == 'header')
                self.assertEqual('class=md-nav__source' in before_footer or 'class="md-nav__source"' in before_footer, position == 'header')

    def test_tints_in_built_pages(self):
        (self.directory / 'docs').mkdir()
        (self.directory / 'docs/index.md').write_text('# Tint settings\n')
        (self.directory / 'deltadocs.toml').write_text(
            '[project]\nname="Tint test"\n'
            '[theme]\nfont=false\n[theme.palette]\ncolored_bg_tint=0\n'
            'colored_fg_tint={dark=100, light=12.5}\n'
            '[plugins.privacy]\nenabled=false\n'
        )
        result = self.command('build', '--strict')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        html = (self.directory / 'site/index.html').read_text()
        self.assertIn('--deltadocs-colored-bg-tint: 0%;', html)
        self.assertIn('--deltadocs-colored-fg-tint: 100%;', html)
        self.assertIn('--deltadocs-colored-fg-tint: 12.5%;', html)

    def test_color_selector_icons_in_built_pages(self):
        from importlib.resources import files
        from deltadocs.icons import ICON_SETS
        from deltadocs.runtime import prepare

        (self.directory / 'docs').mkdir()
        (self.directory / 'docs/index.md').write_text('# Theme selector\n\n:tabler-heart: :hugeicons-heart-add: :phosphor-heart: :remix-heart-line:\n')
        assets = files('zensical_ui').joinpath('templates/.icons')
        from tests.icon_fixtures import cache_icons
        cache = self.directory / '.cache/deltadocs/icon-theme/.icons'
        cache_icons(cache)
        for selected in ICON_SETS:
            with self.subTest(selected=selected):
                (self.directory / 'deltadocs.toml').write_text(
                    '[project]\nname="Selector test"\n'
                    f'[theme]\nfont=false\nicon_set="{selected}"\n'
                    '[plugins.privacy]\nenabled=false\n'
                    '[plugins.minify]\nenabled=false\n'
                )
                result = self.command('build', '--strict')
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                html = (self.directory / 'site/index.html').read_text()
                icons = prepare({'theme': {'icon_set': selected}})['theme']['icon']
                for role in ('sun', 'moon'):
                    content = html.split(f'deltadocs-color-toggle__{role}', 1)[1].split('>', 1)[1].split('</span>', 1)[0]
                    asset = files('deltadocs').joinpath('overrides/.icons', icons[role] + '.svg')
                    if not asset.is_file():
                        asset = assets.joinpath(icons[role] + '.svg')
                    self.assertEqual(content.strip(), asset.read_text().strip())
                for shortcode in (':tabler-heart:', ':hugeicons-heart-add:', ':phosphor-heart:', ':remix-heart-line:'):
                    self.assertNotIn(shortcode, html)
                self.assertEqual(len(list(cache.rglob('*.svg'))), 4)

    def test_config_confirmation_and_failed_write(self):
        previous = Path.cwd()
        os.chdir(self.directory)
        self.addCleanup(os.chdir, previous)
        path = Path('deltadocs.toml')
        path.write_text('original')
        with patch('sys.argv', ['deltadocs', 'export', 'config', 'basic']), patch('deltadocs.cli.confirm', return_value=True), contextlib.redirect_stdout(io.StringIO()):
            main()
        self.assertIn('project', load_config(path.read_text()))
        before = path.read_bytes()
        with patch('sys.argv', ['deltadocs', 'export', 'config', 'full']), patch('deltadocs.cli.confirm', return_value=False), contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                main()
        self.assertEqual(path.read_bytes(), before)
        with patch('deltadocs.cli.os.replace', side_effect=PermissionError):
            with self.assertRaises(PermissionError):
                write(path, 'replacement')
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual(list(Path('.').glob('.deltadocs.toml.*')), [])

    def test_setup_and_cancellation(self):
        answers = ['basic', 'Project', 'https://example.com', 'Author', 'Description', '', '', 'header', 'auto', True, 'opaque', 'lucide', 'gruvbox', 'dark-blue', 'dark-green', 'inherit', 'palette', 'Inter', 'Fira Code', 'Roboto', False, True, False, True]
        previous = Path.cwd()
        os.chdir(self.directory)
        self.addCleanup(os.chdir, previous)
        with patch('sys.stdin.isatty', return_value=True), patch('deltadocs.cli.ask', side_effect=answers), contextlib.redirect_stdout(io.StringIO()):
            setup()
        config = load_config(Path('deltadocs.toml').read_text())['project']
        self.assertEqual(config['theme']['icon_set'], 'lucide')
        self.assertEqual(config['theme']['font']['code'], 'Fira Code')
        self.assertEqual(config['theme']['font']['diagram'], 'Roboto')
        self.assertTrue(Path('docs/index.md').exists())
        before = Path('deltadocs.toml').read_bytes()
        with patch('sys.stdin.isatty', return_value=True), patch('deltadocs.cli.ask', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                setup()
        self.assertEqual(Path('deltadocs.toml').read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
