import tomllib
import unittest

from deltadocs.config import generate
from deltadocs.runtime import prepare


class PaletteTests(unittest.TestCase):
    def test_text_accent(self):
        for scheme in ('gruvbox', 'catppuccin-mocha'):
            result = prepare({'theme': {'palette': {
                'scheme': scheme,
                'text_accent': {'dark': 'light-4', 'light': '#123456'},
            }}})
            modes = result['extra']['deltadocs']['palette_modes']
            self.assertEqual(modes['dark']['text_accent'], 'var(--color-light-4)')
            self.assertEqual(modes['light']['text_accent'], '#123456')
        for value in ('invalid', {'dark': '#fff'}, ['#fff']):
            with self.subTest(value=value), self.assertRaises(ValueError):
                prepare({'theme': {'palette': {'text_accent': value}}})

    def test_relative_aliases_are_removed(self):
        from deltadocs.palette import COLORS
        from deltadocs.schemes import resolve
        from pathlib import Path
        aliases = [f'{role}{index}' for role in ('bg', 'fg') for index in range(7)]
        root = Path(__file__).resolve().parents[1]
        for scheme in ('gruvbox', 'catppuccin-mocha'):
            for mode in resolve(scheme).values():
                self.assertTrue(set(aliases).isdisjoint(mode['variables']))
            for alias in aliases:
                self.assertNotIn(alias, COLORS)
                for key in ('primary', 'accent', 'background', 'text', 'diagram'):
                    with self.subTest(scheme=scheme, alias=alias, key=key), self.assertRaises(ValueError):
                        prepare({'theme': {'palette': {'scheme': scheme, key: [alias] if key == 'diagram' else alias}}})
        for name in ('primary.css', 'accent.css', 'styles.css'):
            css = (root / 'src/deltadocs/overrides/assets/stylesheets' / name).read_text()
            for alias in aliases:
                self.assertNotIn(f'--color-{alias}', css)
                self.assertNotIn(f'color-{alias}', css)

    def test_mode_colors_and_diagrams(self):
        palette = {
            'primary': {'dark': 'light-blue', 'light': '#076678'},
            'accent': 'dark-orange',
            'background': {'dark': '#101010', 'light': 'light-1'},
            'text': {'dark': 'light-1', 'light': 'dark-2'},
            'diagram': {'dark': ['dark-blue', 'dark-green'], 'light': ['dark-red', '#123456']},
            'diagram_mode': 'strict',
        }
        result = prepare({'project': {}, 'theme': {'palette': palette}})
        modes = result['extra']['deltadocs']['palette_modes']
        self.assertEqual(result['theme']['palette']['primary'], 'light-blue')
        self.assertEqual(modes['light']['primary'], '#076678')
        self.assertEqual(modes['dark']['accent'], 'var(--color-dark-orange)')
        self.assertEqual(modes['light']['accent'], 'var(--color-dark-orange)')
        self.assertEqual(modes['dark']['background'], '#101010')
        diagrams = result['theme']['diagrams']['palette']['modes']
        self.assertEqual(diagrams['light']['colors'], ['dark-red', '#123456'])
        self.assertTrue(diagrams['dark']['strict'])

    def test_shared_colors_and_inherited_diagrams(self):
        result = prepare({'project': {}, 'theme': {'palette': {
            'background': '#fff', 'text': 'dark-1',
            'primary': {'dark': 'dark-blue', 'light': 'dark-red'},
        }}})
        modes = result['extra']['deltadocs']['palette_modes']
        self.assertEqual(modes['dark']['background'], '#fff')
        self.assertEqual(modes['light']['background'], '#fff')
        self.assertTrue(result['theme']['diagrams']['palette']['inherit'])

    def test_invalid_mode_settings(self):
        for key, value in [
            ('primary', {'dark': 'dark-blue'}),
            ('accent', {'dark': 'dark-blue', 'light': 'invalid'}),
            ('background', 'dark-red; color: white'),
            ('text', ['dark-red']),
            ('diagram', {'dark': ['dark-blue'], 'light': []}),
            ('diagram', {'dark': ['dark-blue'], 'light': 'dark-red'}),
        ]:
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                prepare({'project': {}, 'theme': {'palette': {key: value}}})

    def test_per_diagram_modes_and_serialization(self):
        settings = {'project': {'theme': {
            'palette': {'primary': {'dark': 'dark-blue', 'light': 'dark-red'}},
            'diagrams': {'flowchart': {'palette': {'dark': ['dark-green'], 'light': ['dark-purple']}}},
        }}}
        saved = tomllib.loads(generate('basic', settings))
        self.assertEqual(saved['theme']['palette']['primary'], {'dark': 'dark-blue', 'light': 'dark-red'})
        result = prepare(settings)
        modes = result['theme']['diagrams']['flowchart']['palette']['modes']
        self.assertEqual(modes['light']['colors'], ['dark-purple'])

    def test_hue_colors_stay_fixed_across_modes(self):
        result = prepare({'project': {}, 'theme': {'palette': {
            'primary': 'dark-blue', 'accent': 'red', 'background': '#123456',
            'text': {'dark': 'dark-green', 'light': 'dark-purple'},
        }}})
        modes = result['extra']['deltadocs']['palette_modes']
        for display, expected in [('dark', 'dark-blue'), ('light', 'dark-blue')]:
            with self.subTest(display=display):
                self.assertEqual(modes[display]['primary'], f'var(--color-{expected})')
                self.assertEqual(modes[display]['accent'], 'var(--color-red)')
                self.assertEqual(modes[display]['background'], '#123456')
        self.assertEqual(modes['dark']['text'], 'var(--color-dark-green)')
        self.assertEqual(modes['light']['text'], 'var(--color-dark-purple)')

    def test_upstream_names_and_semantic_defaults(self):
        from deltadocs.palette import ABSOLUTE
        for name, value in {'dark-1': '#282828', 'dark-0': '#1d2021',
                            'dark-2': '#32302f', 'dark-6': '#7c6f64',
                            'light-1': '#fbf1c7', 'light-0': '#f9f5d7',
                            'light-2': '#f2e5bc', 'light-6': '#a89984',
                            'gray': '#928374', 'light-blue': '#83a598',
                            'blue': '#458588', 'dark-blue': '#076678'}.items():
            self.assertEqual(ABSOLUTE[name], value)
        result = prepare({'project': {}})
        modes = result['extra']['deltadocs']['palette_modes']
        for display in ('dark', 'light'):
            self.assertNotIn('background', modes[display])
            self.assertNotIn('text', modes[display])
        self.assertNotIn('background', result['theme']['palette'])
        self.assertNotIn('text', result['theme']['palette'])
        for name in ABSOLUTE:
            with self.subTest(name=name):
                result = prepare({'project': {}, 'theme': {'palette': {
                    'primary': name, 'diagram': [name],
                }}})
                self.assertEqual(result['extra']['deltadocs']['palette_modes']['light']['primary'], f'var(--color-{name})')
                self.assertEqual(result['theme']['diagrams']['palette']['colors'], [name])
        for name in ('bright-blue', 'neutral-blue', 'faded-blue', 'dark0', 'gray-245'):
            self.assertNotIn(name, ABSOLUTE)
            with self.assertRaises(ValueError):
                prepare({'theme': {'palette': {'primary': name}}})

    def test_color_names_use_hyphens(self):
        from deltadocs.palette import ABSOLUTE, COLORS
        for name in (*ABSOLUTE, *COLORS):
            with self.subTest(name=name):
                self.assertNotIn('_', name)

    def test_generated_assets_are_current(self):
        import runpy
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        generate = runpy.run_path(str(root / 'scripts/generate_palette.py'))['generate']
        for name, content in generate().items():
            self.assertEqual((root / 'src/deltadocs/overrides/assets/stylesheets' / name).read_text(), content)

    def test_explicit_background_does_not_override_scheme_text(self):
        result = prepare({'project': {}, 'theme': {'palette': {'background': '#123456'}}})
        for display in ('dark', 'light'):
            colors = result['extra']['deltadocs']['palette_modes'][display]
            self.assertEqual(colors['background'], '#123456')
            self.assertNotIn('text', colors)

    def test_generated_config_inherits_scheme_background_and_text(self):
        for mode in ('basic', 'full'):
            palette = tomllib.loads(generate(mode, {}))['theme']['palette']
            self.assertNotIn('background', palette)
            self.assertNotIn('text', palette)

    def test_contrast_hue_choices(self):
        from deltadocs.palette import COLORS, HUES, ABSOLUTE
        for hue in HUES:
            for number, variant in enumerate(('faded', 'neutral', 'bright')):
                name = ('dark-', '', 'light-')[number] + hue
                self.assertIn(name, COLORS)
                self.assertNotIn(f'{hue}{number}', COLORS)
                self.assertNotIn(f'{variant}-{hue}', COLORS)
                self.assertIn(name, ABSOLUTE)

    def test_simple_neutral_names(self):
        from deltadocs.palette import ABSOLUTE, COLORS
        for scale in ('dark', 'light'):
            for i in range(7):
                self.assertIn(f'{scale}-{i}', COLORS)
                self.assertIn(f'{scale}-{i}', ABSOLUTE)
            for old in (scale, scale + '-hard', scale + '-soft'):
                self.assertNotIn(old, COLORS)
                with self.assertRaises(ValueError):
                    prepare({'theme': {'palette': {'primary': old}}})

    def test_black_and_white_are_global_choices(self):
        from deltadocs.palette import COLORS, GLOBAL_COLORS
        for name, value in [('black', '#000000'), ('white', '#ffffff')]:
            self.assertIn(name, COLORS)
            self.assertEqual(GLOBAL_COLORS[name], value)
            result = prepare({'project': {}, 'theme': {'palette': {
                'primary': name, 'accent': name, 'background': name, 'text': name,
                'diagram': [name],
            }}})
            for display in ('dark', 'light'):
                colors = result['extra']['deltadocs']['palette_modes'][display]
                for field in ('primary', 'accent', 'background', 'text'):
                    self.assertEqual(colors[field], f'var(--color-{name})')
            self.assertEqual(result['theme']['diagrams']['palette']['colors'], [name])
