"""Verify native neutral anchors against pinned source snapshots.

Run `uv run python scripts/audit_palette_sources.py` for an offline audit;
add `--online` to also verify that pinned upstream files match the snapshots.
"""
import argparse
import colorsys
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import math
from pathlib import Path
import re
from urllib.request import urlopen

from deltadocs.schemes import neutral_scales, registry

SNAPSHOTS = Path(__file__).resolve().parents[1] / 'tests/fixtures/palette_sources'


def native_expressions(text):
    """Evaluate the two source-defined color-expression formats we import."""
    results = set()
    variables = {name: float(value) for name, value in re.findall(
        r'@(syntax-(?:hue|saturation|brightness)):\s*([\d.]+)', text)}
    for expression in re.findall(r'@[-\w]+:\s*hsl\((.*?)\)', text):
        expression = re.sub(r'@([-\w]+)', lambda match: str(variables[match[1]]), expression)
        hue, saturation, lightness = [float(part.strip().rstrip('%')) for part in expression.split(',')]
        rgb = colorsys.hls_to_rgb(hue / 360, lightness / 100, saturation / 100)
        results.add('#' + ''.join(f'{math.floor(value * 255 + .5):02x}' for value in rgb))
    bases = dict(re.findall(r'local (bg|fg) = C\("(#[\da-fA-F]{6})"\)', text))
    for variable, amount in re.findall(r'\b(bg|fg):brighten\((-?[\d.]+)\)', text):
        rgb = [int(bases[variable][i:i + 2], 16) / 255 for i in (1, 3, 5)]
        hue, saturation, value = colorsys.rgb_to_hsv(*rgb)
        rgb = colorsys.hsv_to_rgb(hue, saturation, max(0, min(1, value + float(amount) / 100)))
        results.add('#' + ''.join(f'{math.floor(channel * 255 + .5):02x}' for channel in rgb))
    if bases and 'bg:blend(fg, 0.4)' in text:
        results.add('#' + ''.join(f'{math.floor(int(bases["bg"][i:i + 2],16) * .6 + int(bases["fg"][i:i + 2],16) * .4 + .5):02x}' for i in (1,3,5)))
    return results


def audit(online=False):
    manifest = json.loads((SNAPSHOTS / 'manifest.json').read_text())
    snapshots = {}
    for url, record in manifest.items():
        text = (SNAPSHOTS / record['file']).read_text()
        if hashlib.sha256(text.encode()).hexdigest() != record['sha256']:
            raise ValueError(f'Source snapshot changed: {url}')
        if not re.search(r'/[a-f0-9]{40}/', url):
            raise ValueError(f'Unpinned palette source: {url}')
        snapshots[url] = text
    if online:
        def verify(url):
            with urlopen(url, timeout=30) as response:
                text = response.read().decode()
            if text != snapshots[url]:
                raise ValueError(f'Pinned upstream source differs from snapshot: {url}')
        with ThreadPoolExecutor(max_workers=8) as executor:
            list(executor.map(verify, snapshots))
    rows = []
    for scheme, entry in registry().items():
        urls = [source['url'] for source in entry['neutral_sources']]
        texts = [snapshots[url] for url in urls]
        expressions = set().union(*(native_expressions(text) for text in texts))
        source_colors = {value[:7] for value in re.findall(r'#[\da-fA-F]{6}(?:[\da-fA-F]{2})?\b', '\n'.join(texts).lower()) if len(value) == 7 or value.endswith('ff')}
        # Tomorrow's Vim files store RGB strings without a leading '#'.
        source_colors.update('#' + value.lower() for value in re.findall(
            r"['\"]([\da-fA-F]{6})['\"]", '\n'.join(texts)))
        for record in entry['modes'].values():
            for role, color in record.get('colors', {}).items():
                if color not in source_colors and color not in expressions:
                    raise ValueError(f'{scheme}: base color {role}={color} is absent from its source')
        values, generated = neutral_scales(scheme)
        for side, anchors in entry['neutrals'].items():
            if not 1 <= len(anchors) <= 7:
                raise ValueError(f'{scheme}: invalid {side} anchor count')
            for color in anchors:
                if color not in source_colors and color not in expressions:
                    raise ValueError(f'{scheme}: native {side} anchor {color} is absent from its source')
                native = {value for name, value in values.items() if name.startswith(side + '-') and name not in generated}
                if color not in native:
                    raise ValueError(f'{scheme}: source anchor {color} was replaced or transformed')
        rows.append((scheme, len(entry['neutrals']['dark']), len(entry['neutrals']['light']), len(generated)))
    return rows, len(snapshots)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--online', action='store_true')
    args = parser.parse_args()
    rows, sources = audit(args.online)
    for scheme, dark, light, generated in rows:
        print(f'{scheme}: {dark} native dark anchors, {light} native light anchors; {generated} generated levels')
    print(f'Passed: {len(rows)} schemes, {sources} pinned source snapshots' + (' and upstream verification.' if args.online else '.'))


if __name__ == '__main__':
    main()
