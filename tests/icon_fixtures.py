"""Local SVG stand-ins so build tests never depend on an external API."""
from pathlib import Path
from deltadocs.icon_assets import REMOTE_SETS


def cache_icons(root):
    root = Path(root)
    for selected in REMOTE_SETS:
        names = {'heart-add' if selected == 'hugeicons' else 'heart-line' if selected == 'remix' else 'heart'}
        for name in names:
            path = root / selected / f'{name}.svg'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" data-icon="{selected}/{name}"><path d="M0 0h24v24H0z"/></svg>')
