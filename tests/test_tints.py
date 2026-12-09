"""Tint settings survive config workflows and reach mode-specific CSS."""
from copy import deepcopy
from importlib.resources import files
from pathlib import Path
import tomllib
import unittest

from jinja2 import Environment, FileSystemLoader

from deltadocs.config import generate, normalize
from deltadocs.runtime import prepare
from deltadocs.setup_config import setup_content


class TintTests(unittest.TestCase):
    def test_shared_defaults_are_full_strength(self):
        css = files("deltadocs").joinpath("overrides/assets/stylesheets/fixes.css").read_text()
        defaults = css.split(":root {", 1)[1].split("}", 1)[0]
        self.assertIn("--deltadocs-colored-bg-tint: 100%;", defaults)
        self.assertIn("--deltadocs-colored-fg-tint: 100%;", defaults)

    def test_docs_preview_palettes_inherit_configured_tints(self):
        project = prepare({'theme': {'palette': {'colored_bg_tint': {'dark': 100, 'light': 10}}}})
        preview = prepare({'theme': {'palette': {'scheme': 'dracula'}}})['extra']['deltadocs']['palette_entries'][0]
        preview['scheme'] = 'deltadocs-preview-dracula'
        preview['identifier'] = 'dracula'
        root = Path(__file__).resolve().parents[1]
        env = Environment(loader=FileSystemLoader(str(root / 'docs/overrides')))
        css = env.get_template('partials/palette.html').render(config=project, preview_entries=[preview])
        for mode, value in [('dark', 100), ('light', 10)]:
            selector = f':root[data-deltadocs-color-mode="{mode}"] [data-md-color-scheme="deltadocs-preview-dracula"]'
            block = css.split(selector, 1)[1].split('}', 1)[0]
            self.assertIn(f'--deltadocs-colored-bg-tint: {value}%;', block)

    def render(self, palette):
        project = prepare({'theme': {'palette': palette}})
        root = files('deltadocs').joinpath('overrides')
        env = Environment(loader=FileSystemLoader(str(root)))
        return env.get_template('partials/palette.html').render(config=project)

    def test_shared_and_mode_specific_values_reach_css(self):
        theme = {'colored_bg_tint': 0, 'colored_fg_tint': {'dark': 100, 'light': 12.5},
                 'diagram_colored_bg_tint': 0, 'diagram_colored_fg_tint': {'dark': 100, 'light': 20}}
        original = deepcopy(theme)
        css = self.render(theme)
        self.assertIn('--deltadocs-colored-bg-tint: 0%;', css)
        self.assertIn('--deltadocs-colored-fg-tint: 100%;', css)
        self.assertIn('--deltadocs-colored-fg-tint: 12.5%;', css)
        self.assertIn('--deltadocs-diagram-colored-bg-tint: 0%;', css)
        self.assertIn('--deltadocs-diagram-colored-fg-tint: 100%;', css)
        self.assertIn('--deltadocs-diagram-colored-fg-tint: 20%;', css)
        self.assertIn('[data-deltadocs-color-mode="light"]', css)
        self.assertEqual(theme, original)

    def test_omitted_values_preserve_css_fallbacks(self):
        self.assertNotIn('--deltadocs-colored-bg-tint:', self.render({}))
        self.assertNotIn('--deltadocs-colored-fg-tint:', self.render({}))
        css = self.render({'colored_bg_tint': 25})
        self.assertIn('--deltadocs-colored-bg-tint: 25%;', css)
        self.assertNotIn('--deltadocs-colored-fg-tint:', css)
        css = self.render({'colored_fg_tint': 0})
        self.assertIn('--deltadocs-colored-fg-tint: 0%;', css)
        self.assertNotIn('--deltadocs-colored-bg-tint:', css)

    def test_invalid_percentages_and_tables(self):
        invalid = [-1, 101, True, False, '15', None, [], float('nan'),
                   float('inf'), float('-inf'), {'dark': 15},
                   {'dark': 15, 'light': 20, 'other': 10},
                   {'dark': 15, 'light': True}, {'dark': {}, 'light': 20}]
        for key in ('colored_bg_tint', 'colored_fg_tint', 'diagram_colored_bg_tint', 'diagram_colored_fg_tint'):
            for value in invalid:
                with self.subTest(key=key, value=value), self.assertRaisesRegex(ValueError, key):
                    prepare({'theme': {'palette': {key: value}}})

    def test_exports_and_setup_preserve_tints(self):
        palette = {'colored_bg_tint': {'dark': 0, 'light': 100}, 'colored_fg_tint': 12.5}
        settings = {'project': {'theme': {'palette': palette}}}
        for mode in ('basic', 'full'):
            with self.subTest(mode=mode):
                exported = tomllib.loads(generate(mode, settings))['theme']['palette']
                saved = tomllib.loads(setup_content(mode, settings, {'project': {'site_name': 'Updated'}}))['theme']['palette']
                for key, value in palette.items():
                    expected = value if isinstance(value, dict) else {'dark': value, 'light': value}
                    self.assertEqual(exported[key], expected)
                    self.assertEqual(saved[key], expected)
                entry = prepare(normalize({'theme': {'palette': saved}}))['extra']['deltadocs']['palette_entries'][0]
                self.assertEqual(entry['tints'],
                                 {'colored_bg_tint': palette['colored_bg_tint'],
                                  'colored_fg_tint': {'dark': 12.5, 'light': 12.5}})

    def test_surface_modes_keep_tints_independent(self):
        for mode in ('opaque', 'translucent'):
            project = prepare({'theme': {'surface_mode': mode, 'palette': {'colored_bg_tint': 5}}})
            self.assertEqual(project['extra']['deltadocs']['surface_mode'], mode)
            self.assertEqual(project['extra']['deltadocs']['palette_entries'][0]['tints']['colored_bg_tint'],
                             {'dark': 5, 'light': 5})

    def test_palette_entries_have_independent_tints(self):
        palettes = [
            {'scheme': 'gruvbox', 'colored_bg_tint': 10, 'colored_fg_tint': {'dark': 40, 'light': 60}},
            {'scheme': 'nord-dark', 'colored_bg_tint': 25},
            {'scheme': 'dracula'},
        ]
        original = deepcopy(palettes)
        project = prepare({'theme': {'palette': palettes}})
        entries = project['extra']['deltadocs']['palette_entries']
        self.assertEqual(entries[0]['tints']['colored_fg_tint'], {'dark': 40, 'light': 60})
        self.assertEqual(entries[1]['tints'], {'colored_bg_tint': {'dark': 25, 'light': 25}})
        self.assertNotIn('tints', entries[2])
        css = self.render(palettes)
        blocks = css.split('[data-md-color-scheme="deltadocs-')
        for block in blocks[1:]:
            index, body = block.split('"', 1)
            if index == '0':
                self.assertIn('--deltadocs-colored-bg-tint: 10%;', body)
            elif index == '1':
                self.assertIn('--deltadocs-colored-bg-tint: 25%;', body)
                self.assertNotIn('--deltadocs-colored-fg-tint:', body)
            else:
                self.assertNotIn('--deltadocs-colored-bg-tint:', body)
                self.assertNotIn('--deltadocs-colored-fg-tint:', body)
        for mode in ('basic', 'full'):
            saved = tomllib.loads(generate(mode, {'project': {'theme': {'palette': palettes}}}))
            self.assertEqual(saved['theme']['palette'], [
                {key: value if isinstance(value, dict) else {'dark': value, 'light': value}
                 for key, value in palette.items()} for palette in palettes])
        self.assertEqual(palettes, original)
