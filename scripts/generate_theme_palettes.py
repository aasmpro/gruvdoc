"""Generate theme reference tables from the same resolver used by configs.

Run: uv run python scripts/generate_theme_palettes.py [--check]
"""
import argparse
from pathlib import Path

from deltadocs.palette import HUES
from deltadocs.schemes import contrast, registry, resolve

ROOT = Path(__file__).resolve().parents[1] / 'docs/themes'
START = '<!-- generated-palette:start -->'
END = '<!-- generated-palette:end -->'


def cell(name, colors, generated=()):
    value = colors[name]
    text = max(('#000000', '#ffffff'), key=lambda c: contrast(c, value))
    marker = ' <small>generated</small>' if name in generated else ''
    return (f'<td class="deltadocs-color-cell" style="background-color:{value};color:{text}">'
            f'<code>{value}</code> · <code>{name}</code>{marker}</td>')


def table(headers, rows, colors, generated=()):
    result = ['<table>', '<thead><tr>' + ''.join(f'<th>{h}</th>' for h in headers) + '</tr></thead>', '<tbody>']
    for label, names in rows:
        result.append('<tr>' + (f'<th scope="row">{label}</th>' if label else '')
                      + ''.join(cell(name, colors, generated) if name else '<td>—</td>' for name in names) + '</tr>')
    return '\n'.join([*result, '</tbody>', '</table>'])


def section(scheme, family):
    result = [START, '## Complete palette', '',
              'Each scheme appears once. Hue tables use its native display modes;',
              'both dark and light neutral scales use the scheme’s own source colors.',
              'Native anchors are kept exact. Only missing intermediate levels are',
              'interpolated and marked **generated**. These are colors before user overrides.', '',
              '`black` (`#000000`) and `white` (`#ffffff`) are global colors, available',
              'with every palette. They are omitted from these palette-specific tables.', '']
    for identifier, entry in family.items():
        supported = entry['modes']
        modes = resolve(identifier)
        result += [f'### {identifier}', '']
        hue_names = tuple(prefix + hue for hue in (*HUES, 'gray') for prefix in ('dark-', '', 'light-'))
        first = next(iter(supported))
        shared_hues = len(supported) > 1 and all(
            all(modes[mode]['variables'][name] == modes[first]['variables'][name] for name in hue_names)
            for mode in supported)
        if shared_hues:
            result += ['Native display modes: **' + ', '.join(supported) + '**.', '']
        for mode in ([first] if shared_hues else supported):
            colors = modes[mode]['variables']
            if not shared_hues:
                if len(supported) > 1:
                    result += [f'#### {mode.capitalize()}', '']
                else:
                    result += [f'Display mode: **{mode}**.', '']
            result += [table(('Color', 'Dark', 'Base', 'Light'),
                             [(h.title(), ('dark-' + h, h, 'light-' + h)) for h in (*HUES, 'gray')], colors), '']
        result += ['Neutral scales:', '',
                   table(('Scale', '0', '1', '2', '3', '4', '5', '6'),
                         [(mode.title(),
                           tuple(f'{mode}-{i}' for i in range(7))) for mode in ('dark', 'light')],
                         modes[first]['variables'], modes[first]['generated_neutrals']), '']
    result += ['Use `bg0`–`bg6` and `fg0`–`fg6` for display-relative colors. They follow',
               'the active mode; see [color settings](../docs/colors.md) for usage.', '', END]
    return '\n'.join(result)


def generate(scheme, family):
    path = ROOT / f'{scheme}.md'
    text = path.read_text()
    generated = section(scheme, family)
    if START in text:
        before, remaining = text.split(START, 1)
        _, after = remaining.split(END, 1)
        return path, before + generated + after
    if '## Complete palette' in text:
        before, remaining = text.split('## Complete palette', 1)
        following = remaining.find('\n## ')
        after = remaining[following:] if following >= 0 else '\n'
        return path, before + generated + '\n' + after
    if '## Sources' in text:
        return path, text.replace('## Sources', generated + '\n\n## Sources', 1)
    return path, text.rstrip() + '\n\n' + generated + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    stale = []
    families = {}
    for identifier, entry in registry().items():
        families.setdefault(entry['family'], {})[identifier] = entry
    for scheme, family in families.items():
        path, text = generate(scheme, family)
        if args.check:
            if path.read_text() != text:
                stale.append(str(path))
        else:
            path.write_text(text)
    if stale:
        parser.exit(1, 'Palette tables need regeneration:\n' + '\n'.join(stale) + '\n')
    print(('Checked' if args.check else 'Updated') + ' complete palette tables for 21 themes.')


if __name__ == '__main__':
    main()
