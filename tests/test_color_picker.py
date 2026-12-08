import contextlib
import io
import unittest
from prompt_toolkit.input import create_pipe_input
from prompt_toolkit.output import DummyOutput
from deltadocs.color_picker import ColorQuestion, color_rows
from deltadocs.config import COLORS


class ColorPickerTests(unittest.TestCase):
    def test_grid_grouping(self):
        self.assertIn(['dark-blue', 'blue', 'light-blue'], color_rows(COLORS))
        rows = color_rows([*COLORS, 'black', 'indigo'])
        self.assertIn(['black'], rows)
        self.assertIn(['white'], rows)
        self.assertEqual(rows[-1], ['indigo'])
        self.assertEqual(sum(row.count('black') for row in rows), 1)

    def test_diagram_custom_choice(self):
        question = ColorQuestion('Diagram colors', [*COLORS, 'inherit', 'custom'], 'inherit')
        with create_pipe_input() as stream, contextlib.redirect_stdout(io.StringIO()):
            stream.send_text('\x1b[B\r')
            self.assertEqual(question.unsafe_ask(input=stream, output=DummyOutput()), 'custom')

    def test_multiple_diagram_colors_and_exclusive_options(self):
        question = ColorQuestion('Diagram colors', [*COLORS, 'inherit', 'custom'], ['inherit'], multiple=True)
        with create_pipe_input() as stream, contextlib.redirect_stdout(io.StringIO()):
            orange_row = next(i for i, row in enumerate(question.rows) if 'dark-orange' in row)
            stream.send_text('\x1b[A' * (question.row - orange_row) + ' \x1b[A \r')
            self.assertEqual(question.unsafe_ask(input=stream, output=DummyOutput()), ['dark-orange', 'dark-aqua'])
        question = ColorQuestion('Diagram colors', [*COLORS, 'inherit', 'custom'], ['dark-blue', 'dark-green'], multiple=True)
        self.assertEqual(question.selected_values, ['dark-blue', 'dark-green'])
        question.row = len(question.rows) - 1
        question.column = 0
        question.toggle()
        self.assertEqual(question.selected_values, ['custom'])
        question.row = 0
        question.toggle()
        self.assertEqual(question.selected_values, ['dark-gray'])

    def test_keyboard_selection(self):
        question = ColorQuestion('Primary color', [*COLORS, 'black'], 'blue')
        with create_pipe_input() as stream, contextlib.redirect_stdout(io.StringIO()):
            stream.send_text('\x1b[C\x1b[B\r')
            self.assertEqual(question.unsafe_ask(input=stream, output=DummyOutput()), 'light-purple')
        question = ColorQuestion('Accent color', list(COLORS), 'dark-green')
        with create_pipe_input() as stream:
            stream.send_text('\x03')
            with self.assertRaises(KeyboardInterrupt):
                question.unsafe_ask(input=stream, output=DummyOutput())

    def test_upstream_swatches(self):
        question = ColorQuestion('Colors', ['light-blue', 'dark-0', 'light-1', 'bg0', 'dark-gray'], 'bg0')
        self.assertEqual(question.swatches['light-blue'], '#83a598')
        self.assertEqual(question.swatches['dark-0'], '#1d2021')
        self.assertEqual(question.swatches['light-1'], '#fbf1c7')
        self.assertEqual(question.swatches['bg0'], '#1d2021')
        self.assertEqual(question.swatches['dark-gray'], '#7c6f64')


class SchemePickerTests(unittest.TestCase):
    def test_related_schemes_share_rows_without_relying_on_name_prefixes(self):
        from deltadocs.color_picker import scheme_rows
        choices = ['gruvbox', 'nightfox', 'dayfox', 'dawnfox', 'catppuccin-mocha', 'catppuccin-latte', 'slate']
        self.assertEqual(scheme_rows(choices, 4), [
            ['gruvbox'], ['nightfox', 'dayfox', 'dawnfox'],
            ['catppuccin-mocha', 'catppuccin-latte'], ['slate'],
        ])
        self.assertEqual(scheme_rows(choices, 2)[1:3], [['nightfox', 'dayfox'], ['dawnfox']])

    def test_keyboard_selection_and_existing_palette_preservation(self):
        from deltadocs.color_picker import SchemeQuestion
        choices = ['Keep existing palette list', 'gruvbox', 'catppuccin-mocha', 'catppuccin-latte']
        question = SchemeQuestion('Palette', choices, 'catppuccin-mocha', columns=4)
        with create_pipe_input() as stream, contextlib.redirect_stdout(io.StringIO()):
            stream.send_text('\x1b[C\r')
            self.assertEqual(question.unsafe_ask(input=stream, output=DummyOutput()), 'catppuccin-latte')
        question = SchemeQuestion('Palette', choices, choices[0], columns=4)
        with create_pipe_input() as stream, contextlib.redirect_stdout(io.StringIO()):
            stream.send_text('\r')
            self.assertEqual(question.unsafe_ask(input=stream, output=DummyOutput()), choices[0])
        question = SchemeQuestion('Palette', choices, 'gruvbox', columns=4)
        with create_pipe_input() as stream:
            stream.send_text('\x03')
            with self.assertRaises(KeyboardInterrupt):
                question.unsafe_ask(input=stream, output=DummyOutput())

    def test_narrow_terminal_keeps_every_choice_and_scroll_cursor(self):
        from unittest.mock import patch
        from os import terminal_size
        from deltadocs.color_picker import SchemeQuestion
        from deltadocs.config import PALETTES
        with patch('shutil.get_terminal_size', return_value=terminal_size((40, 24))):
            question = SchemeQuestion('Palette', list(PALETTES), 'dawnfox')
        self.assertTrue(all(len(row) == 1 for row in question.rows))
        self.assertEqual([name for row in question.rows for name in row], list(PALETTES))
        self.assertEqual(question.selected, 'dawnfox')
        self.assertIn(('[SetCursorPosition]', ''), question.formatted_text())
