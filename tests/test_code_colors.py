import unittest
from deltadocs.runtime import prepare


class CodeColorsTests(unittest.TestCase):
    def test_independent_modes(self):
        project = prepare({'theme': {'palette': {'code': {
            'dark': 'catppuccin-mocha', 'light': 'catppuccin-latte'}}}})
        entry = project['extra']['deltadocs']['palette_entries'][0]
        self.assertEqual(entry['code']['dark']['bg'], '#1e1e2e')
        self.assertEqual(entry['code']['light']['bg'], '#eff1f5')
        self.assertEqual(entry['scheme'], 'gruvbox')

    def test_inherit_and_validation(self):
        self.assertEqual(prepare({})['extra']['deltadocs']['palette_entries'][0]['code'], {})
        for value in [False, 'missing', {'dark': 'gruvbox'}, {'dark': [], 'light': 'inherit'}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                prepare({'theme': {'palette': {'code': value}}})
