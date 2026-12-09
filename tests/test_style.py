"""Site style settings resolve consistently for pages, palettes, and exports."""
from copy import deepcopy
import tomllib
import unittest

from deltadocs.config import generate
from deltadocs.runtime import prepare


class StyleTests(unittest.TestCase):
    def test_display_switching_config(self):
        for value in (True, False):
            for export in ("basic", "full"):
                saved = tomllib.loads(generate(export, {"project": {"theme": {"switchable": value}}}))
                self.assertIs(saved["theme"]["switchable"], value)
            self.assertIs(prepare({"theme": {"switchable": value}})["theme"]["switchable"], value)
        for value in ("false", 0, 1, None, {}):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "theme.switchable"):
                prepare({"theme": {"switchable": value}})

    def test_default_display_modes(self):
        self.assertEqual(prepare({})['extra']['deltadocs']['mode'], 'auto')
        for mode in ('auto', 'dark', 'light'):
            with self.subTest(mode=mode):
                self.assertEqual(prepare({'theme': {'mode': mode}})['extra']['deltadocs']['mode'], mode)
                for export in ('basic', 'full'):
                    saved = tomllib.loads(generate(export, {'project': {'theme': {'mode': mode}}}))
                    self.assertEqual(saved['theme']['mode'], mode)
        for mode in ('opaque', 'translucent', '', None, False, {}):
            with self.subTest(mode=mode), self.assertRaisesRegex(ValueError, 'theme.mode'):
                prepare({'theme': {'mode': mode}})

    def test_diagrams_inherit_border_fields_from_site(self):
        settings = {'theme': {'style': {
            'border': {'size': '1px', 'color': 'primary', 'radius': '4px'},
            'diagram_border': {'size': '0'},
        }, 'palette': [{'scheme': 'gruvbox'}, {'scheme': 'nord-dark'}]}}
        original = deepcopy(settings)
        project = prepare(settings)
        expected = {'size': '0', 'color': 'primary', 'radius': '4px'}
        self.assertEqual(project['theme']['diagrams']['border'], expected)
        for entry in project['extra']['deltadocs']['palette_entries']:
            self.assertEqual(entry['diagrams']['border'], expected)
        self.assertEqual(project['extra']['deltadocs']['style']['border'],
                         {'size': '1px', 'color': 'primary', 'radius': '4px'})
        self.assertEqual(settings, original)

    def test_unset_diagram_border_inherits_site_and_keeps_per_type_override(self):
        project = prepare({'theme': {
            'style': {'border': {'size': '0.5px', 'radius': '0'}},
            'diagrams': {'flowchart': {'border': {'color': 'accent'}}},
        }})
        self.assertEqual(project['theme']['diagrams']['border'],
                         {'size': '0.5px', 'radius': '0'})
        self.assertEqual(project['theme']['diagrams']['flowchart']['border'], {'color': 'accent'})

    def test_legacy_shared_border_is_a_fallback_for_canonical_override(self):
        project = prepare({'theme': {
            'style': {'border': {'size': '2px'}, 'diagram_border': {'radius': '8px'}},
            'diagrams': {'border': {'size': '1px', 'color': '#abcdef'}},
        }})
        self.assertEqual(project['theme']['diagrams']['border'],
                         {'size': '1px', 'color': '#abcdef', 'radius': '8px'})

    def test_exports_preserve_canonical_style(self):
        style = {'border': {'size': '1px', 'color': 'blue', 'radius': '0'},
                 'diagram_border': {'radius': '6px'}}
        for mode in ('basic', 'full'):
            content = generate(mode, {'project': {'theme': {'style': style}}})
            saved = tomllib.loads(content)
            self.assertEqual(saved['theme']['style'], style)
            self.assertIn('[theme.style]\n', content)
            self.assertIn('border = { size = "1px", radius = "0", color = "blue" }', content)
            self.assertIn('diagram_border = { radius = "6px" }', content)
            self.assertNotIn('[theme.style.border]', content)
            self.assertNotIn('[theme.style.diagram_border]', content)

    def test_invalid_style_values(self):
        for value in [False, [], {'unknown': {}}, {'border': []},
                      {'border': {'size': -1}}, {'border': {'size': '-1px'}},
                      {'border': {'color': 'red;display:none'}},
                      {'border': {'color': 'foreground'}},
                      {'diagram_border': {'color': 'foreground'}},
                      {'diagram_border': {'radius': 'auto'}},
                      {'diagram_border': {'unknown': 1}}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                prepare({'theme': {'style': value}})
