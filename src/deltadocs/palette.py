"""Gruvbox colors from morhetz/gruvbox, colors/gruvbox.vim.

Upstream: https://github.com/morhetz/gruvbox/blob/master/colors/gruvbox.vim
Use DeltaDocs color names; resolve relative names per display mode.
"""

SOURCE_URL = "https://raw.githubusercontent.com/morhetz/gruvbox/ef8864bb42bf244f0295d1c5a403b27e3d139695/colors/gruvbox.vim"

HUES = ("red", "green", "yellow", "blue", "purple", "aqua", "orange")
GLOBAL_COLORS = {"black": "#000000", "white": "#ffffff"}

ABSOLUTE = {
    'dark-gray': '#7c6f64',
    'gray': '#928374',
    'light-gray': '#a89984',
    'dark-red': '#9d0006',
    'red': '#cc241d',
    'light-red': '#fb4934',
    'dark-green': '#79740e',
    'green': '#98971a',
    'light-green': '#b8bb26',
    'dark-yellow': '#b57614',
    'yellow': '#d79921',
    'light-yellow': '#fabd2f',
    'dark-blue': '#076678',
    'blue': '#458588',
    'light-blue': '#83a598',
    'dark-purple': '#8f3f71',
    'purple': '#b16286',
    'light-purple': '#d3869b',
    'dark-aqua': '#427b58',
    'aqua': '#689d6a',
    'light-aqua': '#8ec07c',
    'dark-orange': '#af3a03',
    'orange': '#d65d0e',
    'light-orange': '#fe8019',
    'dark-0': '#1d2021',
    'dark-1': '#282828',
    'dark-2': '#32302f',
    'dark-3': '#3c3836',
    'dark-4': '#504945',
    'dark-5': '#665c54',
    'dark-6': '#7c6f64',
    'light-0': '#f9f5d7',
    'light-1': '#fbf1c7',
    'light-2': '#f2e5bc',
    'light-3': '#ebdbb2',
    'light-4': '#d5c4a1',
    'light-5': '#bdae93',
    'light-6': '#a89984',
}
NAMED_COLORS = {**ABSOLUTE, **GLOBAL_COLORS}

RELATIVE = tuple(f"{role}{i}" for role in ("bg", "fg") for i in range(7))


def resolve_name(name, mode):
    """Return an absolute color name; unknown names are left for validation."""
    if name.startswith(("bg", "fg")) and name in RELATIVE:
        scale = "dark" if (name.startswith("bg") == (mode == "dark")) else "light"
        return scale + "-" + name[2:]
    return name


# Offer each hue once per shade, followed by neutral scales and relative colors.
COLORS = tuple(dict.fromkeys((
    *(prefix + color for color in ("gray", *HUES) for prefix in ("dark-", "", "light-")),
    *(f"{scale}-{i}" for scale in ("dark", "light") for i in range(7)),
    *RELATIVE, *GLOBAL_COLORS,
)))
