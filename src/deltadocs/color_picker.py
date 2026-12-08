"""A compact, keyboard-selectable palette grid for terminal setup."""
from .palette import GLOBAL_COLORS, NAMED_COLORS, resolve_name

from prompt_toolkit.application import Application
from prompt_toolkit.formatted_text import FormattedText
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout, Window
from prompt_toolkit.layout.controls import FormattedTextControl

BASE_COLORS = ("gray", "red", "green", "yellow", "blue", "purple", "aqua", "orange")


def color_rows(colors):
    remaining = list(dict.fromkeys(colors))
    rows = []
    for base in BASE_COLORS:
        row = [color for color in ("dark-" + base, base, "light-" + base) if color in remaining]
        if row:
            rows.append(row)
            remaining = [color for color in remaining if color not in row]
    for group in (
        *(tuple(f"{scale}-{i}" for i in range(7)) for scale in ("dark", "light")),
        *(tuple(f"{scale}{i}" for i in range(7)) for scale in ("bg", "fg")),
    ):
        row = [color for color in group if color in remaining]
        if row:
            rows.append(row)
            remaining = [color for color in remaining if color not in row]
    return rows + [[color] for color in remaining]


class ColorQuestion:
    def __init__(self, message, choices, default, multiple=False, colors=None):
        self.message = message
        self.choices = choices
        self.default = default
        self.multiple = multiple
        initial = default if isinstance(default, list) else [default]
        self.checked = set(initial) if multiple else set()
        self.order = list(dict.fromkeys(initial)) if multiple else []
        cursor = initial[0] if initial else choices[0]
        self.rows = color_rows(choices)
        self.row, self.column = next((r, row.index(cursor)) for r, row in enumerate(self.rows) if cursor in row)
        available = {**(colors if colors is not None else NAMED_COLORS), **GLOBAL_COLORS}
        self.swatches = {name: available.get(name, available.get(resolve_name(name, "dark"))) for name in choices}

    @property
    def selected(self):
        return self.rows[self.row][self.column]

    def move(self, row=0, column=0):
        self.row = (self.row + row) % len(self.rows)
        self.column = (self.column + column) % len(self.rows[self.row]) if column else min(self.column, len(self.rows[self.row]) - 1)

    def toggle(self):
        color = self.selected
        if color in self.checked:
            self.checked.remove(color)
            self.order.remove(color)
        elif color in ("inherit", "custom"):
            self.checked = {color}
            self.order = [color]
        else:
            self.checked.difference_update(("inherit", "custom"))
            self.checked.add(color)
            self.order = [value for value in self.order if value not in ("inherit", "custom")] + [color]

    @property
    def selected_values(self):
        return list(self.order)

    def formatted_text(self):
        fragments = [("bold", self.message + "\n")]
        for r, row in enumerate(self.rows):
            for c, color in enumerate(row):
                selected = (r, c) == (self.row, self.column)
                marker = ">" if selected else " "
                style = "reverse bold" if selected else ""
                hex_color = self.swatches.get(color)
                fragments.append((style, marker + (" [x] " if color in self.checked else " [ ] ") if self.multiple else marker + " "))
                fragments.append((f"fg:{hex_color}" if hex_color else "", "■ " if color not in ("inherit", "custom") else "  "))
                fragments.append((style, f"{color:<18}"))
            fragments.append(("", "\n"))
        fragments.append(("italic", "Arrow keys: move · " + ("Space: toggle · Enter: confirm" if self.multiple else "Enter: choose") + " · Ctrl-C/Esc: cancel"))
        return FormattedText(fragments)

    def unsafe_ask(self, input=None, output=None):
        bindings = KeyBindings()
        for key, row, column in (("up", -1, 0), ("down", 1, 0), ("left", 0, -1), ("right", 0, 1)):
            def move(event, row=row, column=column):
                self.move(row, column)
            bindings.add(key)(move)
        @bindings.add(" ")
        def toggle(event):
            if self.multiple:
                self.toggle()
        @bindings.add("enter")
        def choose(event):
            if self.multiple:
                if self.checked:
                    event.app.exit(result=self.selected_values)
            else:
                event.app.exit(result=self.selected)
        @bindings.add("c-c")
        @bindings.add("c-d")
        @bindings.add("escape")
        def cancel(event):
            event.app.exit(exception=KeyboardInterrupt())
        control = FormattedTextControl(self.formatted_text, focusable=True)
        app = Application(layout=Layout(Window(control), focused_element=control), key_bindings=bindings, input=input, output=output, erase_when_done=True)
        result = app.run()
        print(f"{self.message}: {', '.join(result) if isinstance(result, list) else result}")
        return result


def scheme_rows(choices, columns):
    """Keep variants together using registry families, including non-prefix names."""
    from .schemes import registry
    schemes = registry()
    families = {}
    for name in dict.fromkeys(choices):
        family = schemes.get(name, {}).get('family', name)
        families.setdefault(family, []).append(name)
    return [names[start:start + columns]
            for names in families.values() for start in range(0, len(names), columns)]


class SchemeQuestion(ColorQuestion):
    """Select a scheme from family rows with terminal-width-aware columns."""
    def __init__(self, message, choices, default, columns=None):
        from shutil import get_terminal_size
        super().__init__(message, choices, default, colors={})
        self.cell_width = max(map(len, choices)) + 3
        columns = max(1, get_terminal_size().columns // self.cell_width) if columns is None else max(1, columns)
        self.rows = scheme_rows(choices, columns)
        self.row, self.column = next((r, row.index(default)) for r, row in enumerate(self.rows) if default in row)

    def formatted_text(self):
        fragments = [('bold', self.message + '\n')]
        for r, row in enumerate(self.rows):
            for c, name in enumerate(row):
                selected = (r, c) == (self.row, self.column)
                if selected:
                    fragments.append(('[SetCursorPosition]', ''))
                label = ('> ' if selected else '  ') + name
                fragments.append(('reverse bold' if selected else '', label.ljust(self.cell_width) if c < len(row) - 1 else label))
            fragments.append(('', '\n'))
        fragments.append(('italic', 'Arrow keys: move · Enter: choose · Ctrl-C/Esc: cancel'))
        return FormattedText(fragments)
