"""Palette registry contracts and config integration."""
from copy import deepcopy
from importlib.resources import files
import tomllib
import unittest

from deltadocs.config import generate
from deltadocs.palette import COLORS, GLOBAL_COLORS
from deltadocs.runtime import prepare
from deltadocs.schemes import contrast, registry, resolve
from deltadocs.color_picker import ColorQuestion


class SchemeTests(unittest.TestCase):
    def test_all_schemes_have_complete_portable_colors(self):
        schemes = registry()
        self.assertEqual(len(schemes), 55)
        self.assertEqual(len({entry['family'] for entry in schemes.values()}), 21)
        self.assertEqual({name for name in schemes if name.startswith('catppuccin')},
                         {'catppuccin-mocha', 'catppuccin-macchiato', 'catppuccin-frappe', 'catppuccin-latte'})
        self.assertEqual([name for name in schemes if name.startswith('gruvbox')], ['gruvbox'])
        for scheme, entry in schemes.items():
            with self.subTest(scheme=scheme):
                self.assertNotIn('variants', entry)
                self.assertNotIn('defaults', entry)
                for mode, colors in resolve(scheme).items():
                    self.assertEqual(set(colors['variables']), set(COLORS) - set(GLOBAL_COLORS))
                    for value in colors['variables'].values():
                        self.assertRegex(value, r'^#[0-9a-f]{6}$')
                    if scheme != 'gruvbox':
                        self.assertGreaterEqual(contrast(colors['text'], colors['background']), 4.5)
                        for key in ('primary', 'accent'):
                            self.assertGreaterEqual(contrast(colors['variables'].get(colors[key], colors[key]), colors['background']), 4.5)
                if scheme != 'gruvbox':
                    for source in entry['modes'].values():
                        if 'license' in source:
                            self.assertTrue(files('deltadocs').joinpath('resources/palettes', source['license']).is_file())
                        self.assertRegex(source['source'], r'/[a-f0-9]{40}/')

    def test_native_hue_base_colors_are_not_recolored_for_contrast(self):
        for scheme, entry in registry().items():
            if scheme == 'gruvbox':
                continue
            for mode, source in entry['modes'].items():
                with self.subTest(scheme=scheme, mode=mode):
                    colors = resolve(scheme)[mode]['variables']
                    for hue in ('red', 'green', 'yellow', 'blue', 'purple', 'aqua', 'orange', 'gray'):
                        self.assertEqual(colors[hue], source['colors'][hue])

    def test_native_neutrals_are_not_replaced_in_either_display_mode(self):
        for scheme, entry in registry().items():
            with self.subTest(scheme=scheme):
                resolved = resolve(scheme)
                for side in ('dark', 'light'):
                    names = {f'{side}-{i}' for i in range(7)}
                    for mode in ('dark', 'light'):
                        record = resolved[mode]
                        native = {record['variables'][name] for name in names
                                  if name not in record['generated_neutrals']}
                        self.assertEqual(native, set(entry['neutrals'][side]))
                    self.assertEqual(
                        [resolved['dark']['variables'][f'{side}-{i}'] for i in range(7)],
                        [resolved['light']['variables'][f'{side}-{i}'] for i in range(7)])

    def test_material_ocean_uses_deep_oceans_own_neutrals(self):
        record = resolve('material-ocean')['dark']
        colors = record['variables']
        self.assertEqual([colors[f'dark-{i}'] for i in range(7)],
                         ['#090b10', '#0f111a', '#1a1c25', '#1f2233', '#232637', '#3b3f51', '#464b5d'])
        self.assertEqual(colors['light-0'], '#eeffff')
        self.assertEqual(colors['light-3'], '#a6accd')
        self.assertEqual(colors['light-6'], '#717cb4')
        self.assertEqual(set(record['generated_neutrals']), {'light-1', 'light-2', 'light-4', 'light-5'})
        self.assertNotIn('#2e3c43', [colors[f'dark-{i}'] for i in range(7)])
        self.assertEqual(record['text'], '#a6accd')

    def test_catppuccin_and_nord_keep_native_light_colors(self):
        mocha = resolve('catppuccin-mocha')['light']
        self.assertEqual(mocha['variables']['light-0'], '#cdd6f4')
        self.assertEqual(mocha['variables']['dark-0'], '#11111b')
        self.assertEqual(mocha['variables']['dark-2'], '#1e1e2e')
        nord = resolve('nord-dark')['light']['variables']
        self.assertEqual(nord['light-0'], '#eceff4')
        self.assertEqual(nord['light-3'], '#e5e9f0')
        self.assertEqual(nord['light-6'], '#d8dee9')
        self.assertNotIn('#8fbcbb', [nord[f'light-{i}'] for i in range(7)])

    def test_native_anchors_match_pinned_source_snapshots(self):
        from pathlib import Path
        import runpy
        audit = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'scripts/audit_palette_sources.py'))['audit']
        rows, count = audit()
        self.assertEqual({row[0] for row in rows}, set(registry()))
        self.assertGreater(count, 20)

    def test_prefixed_shade_names_for_every_family(self):
        for scheme in registry():
            with self.subTest(scheme=scheme):
                values = resolve(scheme)['dark']['variables']
                for hue in ('red', 'green', 'yellow', 'blue', 'purple', 'aqua', 'orange', 'gray'):
                    for prefix in ('dark-', '', 'light-'):
                        self.assertIn(prefix + hue, values)
                    for suffix in ('-hard', '-soft'):
                        old = hue + suffix
                        self.assertNotIn(old, values)
                        with self.assertRaises(ValueError):
                            prepare({'theme': {'palette': {'scheme': scheme, 'primary': old}}})

    def test_global_colors_are_available_without_palette_overrides(self):
        for scheme in registry():
            with self.subTest(scheme=scheme):
                values = resolve(scheme)['dark']['variables']
                self.assertTrue(set(GLOBAL_COLORS).isdisjoint(values))
                project = prepare({'theme': {'palette': {'scheme': scheme, 'primary': 'white', 'accent': 'black', 'diagram': ['black', 'white']}}})
                modes = project['extra']['deltadocs']['palette_modes']
                self.assertEqual(modes['dark']['primary'], 'var(--color-white)')
                self.assertEqual(modes['light']['accent'], 'var(--color-black)')
                picker = ColorQuestion('Color', ['black', 'white'], 'white', colors=values)
                self.assertEqual(picker.swatches, GLOBAL_COLORS)

    def test_named_schemes_keep_their_own_palette(self):
        mocha = resolve('catppuccin-mocha')
        latte = resolve('catppuccin-latte')
        self.assertEqual(mocha['dark']['background'], '#1e1e2e')
        self.assertEqual(latte['light']['background'], '#eff1f5')
        self.assertFalse(mocha['dark']['adapted'])
        self.assertFalse(latte['light']['adapted'])
        self.assertTrue(mocha['light']['adapted'])
        self.assertTrue(latte['dark']['adapted'])
        self.assertNotEqual(mocha['light']['background'], latte['light']['background'])
        self.assertEqual(resolve('gruvbox')['dark']['background'], '#1d2021')

    def test_overrides_and_input_preservation(self):
        user = {'theme': {'palette': {'scheme': 'catppuccin-mocha',
                'primary': 'dark-green', 'accent': {'dark': 'red', 'light': '#123456'},
                'background': '#111111', 'text': {'dark': 'light-0', 'light': 'dark-0'}, 'diagram': ['blue', 'light-purple']}}}
        original = deepcopy(user)
        project = prepare(user)
        self.assertEqual(user, original)
        modes = project['extra']['deltadocs']['palette_modes']
        self.assertEqual(modes['dark']['primary'], 'var(--color-dark-green)')
        self.assertEqual(modes['light']['accent'], '#123456')
        for display, mode in modes.items():
            self.assertEqual(mode['background'], '#111111')
            self.assertEqual(mode['text'], 'var(--color-light-0)' if display == 'dark' else 'var(--color-dark-0)')
        self.assertEqual(project['theme']['diagrams']['palette']['colors'], ['blue', 'light-purple'])

    def test_independent_scheme_modes(self):
        schemes = {'dark': 'catppuccin-mocha', 'light': 'catppuccin-latte'}
        user = {'theme': {'palette': {'scheme': schemes, 'background': {'dark': 'dark-0', 'light': 'light-0'}}}}
        original = deepcopy(user)
        project = prepare(user)
        self.assertEqual(user, original)
        entry = project['extra']['deltadocs']['palette_entries'][0]
        self.assertEqual(project['theme']['palette']['scheme'], entry['scheme'])
        self.assertIsInstance(entry['scheme'], str)
        for mode, scheme in schemes.items():
            expected = resolve(scheme)[mode]
            self.assertEqual(entry['modes'][mode]['variables'], expected['variables'])
            self.assertEqual(entry['modes'][mode]['text'], expected['text'])
            self.assertEqual(entry['modes'][mode]['background'], f'var(--color-{mode}-0)')
            self.assertEqual(entry['adapted'][mode], expected['adapted'])

    def test_mixed_gruvbox_scheme_and_palette_arrays(self):
        for schemes in ({'dark': 'gruvbox', 'light': 'catppuccin-latte'},
                        {'dark': 'catppuccin-mocha', 'light': 'gruvbox'}):
            with self.subTest(schemes=schemes):
                result = prepare({'theme': {'palette': [
                    {'scheme': schemes, 'text': {'dark': 'light-0', 'light': 'dark-0'}, 'code': 'inherit'},
                    {'scheme': 'nord-dark'},
                ]}})
                entries = result['extra']['deltadocs']['palette_entries']
                self.assertNotEqual(entries[0]['scheme'], entries[1]['scheme'])
                for mode, scheme in schemes.items():
                    expected = 'var(--color-light-0)' if mode == 'dark' else 'var(--color-dark-0)'
                    self.assertEqual(entries[0]['modes'][mode]['text'], expected)
                self.assertEqual(entries[0]['code'], {})

    def test_invalid_scheme_modes(self):
        for value in ({'dark': 'gruvbox'}, {'light': 'gruvbox'},
                      {'dark': 'gruvbox', 'light': 'missing'},
                      {'dark': False, 'light': 'gruvbox'},
                      {'dark': [], 'light': 'gruvbox'},
                      {'dark': 'gruvbox', 'light': 'gruvbox', 'extra': 'gruvbox'}):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'theme.palette.scheme'):
                prepare({'theme': {'palette': {'scheme': value}}})

    def test_scheme_defaults_and_hex_swatches(self):
        result = prepare({'theme': {'palette': {'scheme': 'nord-dark'}}})
        self.assertEqual(result['extra']['deltadocs']['palette_modes']['dark']['primary'], 'var(--color-blue)')
        colors = resolve('nord-dark')['dark']['variables']
        question = ColorQuestion('Color', ['blue', 'dark-0'], 'blue', colors=colors)
        self.assertEqual(question.swatches['blue'], colors['blue'])
        self.assertEqual(question.swatches['dark-0'], colors['dark-0'])

    def test_arrays_resolve_independently(self):
        result = prepare({'theme': {'palette': [
            {'scheme': 'catppuccin-mocha', 'media': '(prefers-color-scheme: dark)',
             'toggle': {'icon': 'material/weather-sunny', 'name': 'Light'}, 'diagram': ['red']},
            {'scheme': 'tokyo-night-storm', 'primary': 'orange', 'diagram': ['green']},
        ]}})
        entries = result['extra']['deltadocs']['palette_entries']
        self.assertEqual([x['family'] for x in entries], ['catppuccin', 'tokyo-night'])
        self.assertNotEqual(entries[0]['scheme'], entries[1]['scheme'])
        self.assertEqual(result['theme']['palette'][0]['media'], '(prefers-color-scheme: dark)')
        self.assertEqual(entries[1]['diagrams']['palette']['colors'], ['green'])

    def test_invalid_schemes_and_removed_variant_setting(self):
        for scheme in ('missing', 'catppuccin', 'gruvbox-hard', None, [], 42):
            with self.subTest(scheme=scheme), self.assertRaises(ValueError):
                resolve(scheme)
        for value in ('mocha', {'dark': 'mocha', 'light': 'latte'}, None):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'variant is no longer supported'):
                prepare({'theme': {'palette': {'scheme': 'catppuccin-mocha', 'variant': value}}})
        with self.assertRaises(ValueError):
            prepare({'theme': {'palette': {'scheme': 'nord-dark', 'primary': 'frost'}}})

    def test_surface_mode_is_available_to_templates(self):
        for mode in ('opaque', 'translucent'):
            project = prepare({'theme': {'surface_mode': mode, 'palette': {'scheme': 'nord-dark'}}})
            self.assertEqual(project['extra']['deltadocs']['surface_mode'], mode)

    def test_exports_round_trip(self):
        for mode in ('basic', 'full'):
            text = generate(mode, {'project': {'theme': {'palette': {
                'scheme': 'rose-pine-moon'}}}})
            config = tomllib.loads(text)
            result = prepare(config)
            entry = result['extra']['deltadocs']['palette_entries'][0]
            self.assertEqual(config['theme']['palette']['scheme'], {'dark': 'rose-pine-moon', 'light': 'rose-pine-moon'})
            self.assertEqual(entry['scheme'], 'deltadocs-0')
            self.assertEqual(entry['modes'], prepare({'theme': {'palette': {'scheme': 'rose-pine-moon'}}})['extra']['deltadocs']['palette_modes'])
            self.assertNotIn('variant', config['theme']['palette'])
            self.assertNotIn('variants', entry)
