"""Vendor only semantic interface icons from a pinned Iconify snapshot.

Run `uv run scripts/bundle_icons.py`; --source-dir can reuse downloaded JSONs.
License notices are retained under deltadocs/resources/icon-licenses/.
"""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

from deltadocs.icons import ICON_SETS, ROLES
from deltadocs.icon_assets import REMOTE_SETS

REVISION = "57cb0e3173ca6bde52b55d3cc97cf1473fda374e"
ROOT = Path(__file__).resolve().parents[1] / 'src/deltadocs/overrides/.icons'


def bundle(source_dir=None):
    manifest = {}
    for selected, prefix in REMOTE_SETS.items():
        url = f'https://raw.githubusercontent.com/iconify/icon-sets/{REVISION}/json/{prefix}.json'
        if source_dir is not None:
            raw = (source_dir / f'{selected}.json').read_bytes()
        else:
            with urlopen(url, timeout=30) as response:
                raw = response.read()
        collection = json.loads(raw)
        column = ICON_SETS.index(selected)
        names = {names[column] for names in ROLES.values()}
        directory = ROOT / selected
        directory.mkdir(parents=True, exist_ok=True)
        for path in directory.glob('*.svg'):
            if path.stem not in names:
                path.unlink()
        for name in sorted(names):
            target = name
            while target in collection.get('aliases', {}):
                alias = collection['aliases'][target]
                if set(alias) != {'parent'}:
                    raise ValueError(f'Unsupported alias transform: {selected}/{name}')
                target = alias['parent']
            icon = collection['icons'][target]
            width = icon.get('width', collection.get('width', 24))
            height = icon.get('height', collection.get('height', 24))
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">{icon["body"]}</svg>\n'
            (directory / f'{name}.svg').write_text(svg, encoding='utf-8')
        manifest[selected] = {'source': url, 'sha256': hashlib.sha256(raw).hexdigest(),
                              'icons': sorted(names), 'info': collection['info']}
        print(f'{selected}: {len(names)} interface icons')
    (ROOT / 'sources.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir', type=Path)
    bundle(parser.parse_args().source_dir)
