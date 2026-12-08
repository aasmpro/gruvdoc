"""Bundled palette registry and derived DeltaDocs color scales.

Native base colors and neutral anchors are bundled. Only missing neutral levels
and hue shades are derived; the browser receives hex values for diagram use.
"""
from copy import deepcopy
from functools import lru_cache
from importlib.resources import files
import json

from .palette import ABSOLUTE, HUES, RELATIVE, SOURCE_URL, resolve_name


@lru_cache(maxsize=1)
def _registry():
    data = json.loads(files('deltadocs').joinpath('resources/palettes/schemes.json').read_text())
    return {'gruvbox': {
        'family': 'gruvbox', 'primary': 'dark-green', 'accent': 'dark-green',
        'modes': {mode: {'adapted': False} for mode in ('dark', 'light')},
        'neutrals': {side: [ABSOLUTE[f'{side}-{i}'] for i in range(7)] for side in ('dark', 'light')},
        'neutral_sources': [{'url': SOURCE_URL}],
        'neutral_note': 'Native Gruvbox dark and light background ramps; every level is source-defined.',
    }, **data}



def registry():
    """Return independent metadata so callers cannot mutate the registry."""
    return deepcopy(_registry())


def mix(color, other, amount):
    """Blend sRGB hex colors; amount is the fraction of the second color."""
    a = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(other[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x * (1 - amount) + y * amount):02x}' for x, y in zip(a, b))


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(a * b for a, b in zip(linear, (.2126, .7152, .0722)))


def contrast(color, background):
    light, dark = sorted((luminance(color), luminance(background)), reverse=True)
    return (light + .05) / (dark + .05)


def readable(color, background, minimum=4.5):
    target = '#000000' if luminance(background) > .179 else '#ffffff'
    for step in range(101):
        candidate = mix(color, target, step / 100)
        if contrast(candidate, background) >= minimum:
            return candidate
    return target


def neutral_scales(scheme):
    """Preserve native neutral anchors; interpolate only unprovided levels."""
    entry = _registry()[scheme]
    values, generated = {}, []
    for side in ('dark', 'light'):
        anchors = entry['neutrals'][side]
        if len(anchors) == 1:
            # Keep the one native endpoint and derive missing shades toward the
            # palette's own opposite endpoint, never a foreign theme or white.
            positions = {0: anchors[0]}
            opposite = entry['neutrals']['light' if side == 'dark' else 'dark'][0]
            endpoints = {0: anchors[0], 6: mix(anchors[0], opposite, .35)}
        else:
            positions = {round(i * 6 / (len(anchors) - 1)): color for i, color in enumerate(anchors)}
            endpoints = positions
        stops = sorted(endpoints)
        for i in range(7):
            name = f'{side}-{i}'
            if i in positions:
                values[name] = positions[i]
            else:
                left = max(index for index in stops if index <= i)
                right = min(index for index in stops if index >= i)
                values[name] = endpoints[left] if left == right else mix(
                    endpoints[left], endpoints[right], (i - left) / (right - left))
                generated.append(name)
    return values, generated


def _base(scheme, mode, neutrals):
    entry = _registry()[scheme]['modes']
    if mode in entry:
        return dict(entry[mode]['colors']), False
    colors = dict(entry[next(iter(entry))]['colors'])
    colors['bg0'] = neutrals[f'{mode}-0']
    opposite = 'light' if mode == 'dark' else 'dark'
    colors['fg0'] = neutrals[f'{opposite}-0']
    return colors, True


def resolve(scheme='gruvbox'):
    """Resolve both modes, emitting only DeltaDocs color names."""
    data = _registry()
    if not isinstance(scheme, str) or scheme not in data:
        raise ValueError(f"Unknown theme.palette.scheme {scheme!r}; choose from {', '.join(data)}")
    family = data[scheme]
    neutrals, generated = neutral_scales(scheme)
    modes = {}
    for mode in ('dark', 'light'):
        if scheme == 'gruvbox':
            values = dict(ABSOLUTE)
            background = values[f'{mode}-0']
            text = values['light-3' if mode == 'dark' else 'dark-3']
            adapted = False
            values.update({name: values[resolve_name(name, mode)] for name in RELATIVE})
        else:
            base, adapted = _base(scheme, mode, neutrals)
            background = base['bg0']
            text = readable(base['fg0'], background)
            values = dict(neutrals)
            for hue in (*HUES, 'gray'):
                color = base[hue]
                values[hue] = color
                values['dark-' + hue] = mix(values[hue], '#000000', .18)
                values['light-' + hue] = mix(values[hue], '#ffffff', .18)
            opposite = 'light' if mode == 'dark' else 'dark'
            for i in range(7):
                values[f'bg{i}'] = background if i == 0 else neutrals[f'{mode}-{i}']
                values[f'fg{i}'] = text if i == 0 else neutrals[f'{opposite}-{i}']
        defaults = {key: family[key] for key in ('primary', 'accent')}
        if scheme != 'gruvbox':
            # Keep source palette colors intact. Contrast adjustments belong to
            # semantic UI defaults, not to the named palette variables.
            for key, name in defaults.items():
                if contrast(values[name], background) < 4.5:
                    defaults[key] = readable(values[name], background)
        modes[mode] = {'variables': values, 'background': background, 'text': text,
                       **defaults,
                       'adapted': adapted, 'generated_neutrals': list(generated)}
    return modes


def swatches(scheme):
    """Use native colors when previewing a standalone scheme in setup."""
    entry = _registry()[scheme]
    mode = next(iter(entry['modes']))
    return resolve(scheme)[mode]['variables']


# Setup's public registry contains the same portable names for every family.
SCHEMES = _registry()
