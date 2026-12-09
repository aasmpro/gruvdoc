"""Generate docs-only theme preview data using the package's palette resolver.

Run: uv run python scripts/generate_theme_preview.py [--check]
"""
import argparse
import json
import re
from pathlib import Path
from pprint import pformat

from deltadocs.config import resolve_palette
from deltadocs.schemes import registry
from deltadocs.icons import ICON_SETS, ROLES
from deltadocs.icon_assets import engine_icons

ROOT = Path(__file__).resolve().parents[1]


def generate():
    entries = []
    for identifier in registry():
        config = {"project": {"theme": {
            "name": "deltadocs", "palette": {"scheme": identifier},
        }}}
        resolve_palette(config)
        entry = config["project"]["extra"]["deltadocs"]["palette_entries"][0]
        code_config = {"project": {"theme": {
            "name": "deltadocs", "palette": {"scheme": identifier, "code": identifier},
        }}}
        resolve_palette(code_config)
        entry["syntax"] = code_config["project"]["extra"]["deltadocs"]["palette_entries"][0]["code"]
        entry.update(identifier=identifier, scheme=f"deltadocs-preview-{identifier}")
        entries.append(entry)
    main_template = (ROOT / "src/deltadocs/overrides/main.html").read_text()
    main_template = main_template.replace(
        '{% extends "base.html" %}',
        '{% extends "base.html" %}\n{# Generated docs-only preview data. #}\n'
        '{% set preview_entries = ' + pformat(entries, width=120) + ' %}',
    ).replace(
        'deltadocs_theme.palette_entries | default([], true) | tojson',
        '((deltadocs_theme.palette_entries | default([], true)) + preview_entries) | tojson',
    ).replace(
        '{% block scripts %}',
        '{% block scripts %}\n<script id="deltadocs-theme-previews" type="application/json">'
        '{{ preview_entries | tojson }}</script>',
    )
    main_template = main_template.replace(
        '  <script src="{{ \'assets/javascripts/mermaid-theme.js\' | url }}"></script>',
        '  <script src="{{ \'assets/javascripts/playground-runtime.js\' | url }}"></script>\n'
        '  <script src="{{ \'assets/javascripts/mermaid-theme.js\' | url }}"></script>',
    )
    main_template = main_template.replace(
        '<script id="deltadocs-theme-previews"',
        '<script id="deltadocs-playground-defaults" type="application/json">'
        '{{ {"font": config.theme.font, "icons": config.theme.icon, "theme": config.extra.deltadocs} | tojson }}</script>\n'
        '<script id="deltadocs-theme-previews"',
    )
    available = engine_icons()
    icon_sets = {}
    for index, name in enumerate(ICON_SETS):
        icon_sets[name] = {}
        for role, variants in ROLES.items():
            shortcode = ':' + f'{name}/{variants[index]}'.replace('/', '-') + ':'
            icon_sets[name][role] = Path(available[shortcode]['path']).read_text()
    css_roles = {}
    template = (ROOT / 'src/deltadocs/overrides/partials/icon-set.html').read_text()
    for role, block in re.findall(r"{% if icons\['([^']+)'\] %}([\s\S]*?){% endif %}", template):
        for property_name in re.findall(r'(--md-[\w-]+): url', block):
            css_roles[property_name] = role
    icon_data = 'window.deltadocsPlaygroundIcons = ' + json.dumps({"sets": icon_sets, "css": css_roles}, separators=(',', ':')) + ';\n'
    palette_template = (ROOT / "src/deltadocs/overrides/partials/palette.html").read_text().replace(
        'deltadocs_theme.palette_entries | default([], true)',
        '(deltadocs_theme.palette_entries | default([], true)) + preview_entries',
    )
    palette_template = palette_template.replace(
        '{% set deltadocs_theme = config.extra.deltadocs | default({}, true) %}',
        '{% set deltadocs_theme = config.extra.deltadocs | default({}, true) %}\n'
        '{% set preview_tints = (deltadocs_theme.palette_entries | first).tints | default({}, true) %}',
    ).replace(
        'entry.tints | default({}, true)',
        'entry.tints | default(preview_tints if entry.identifier else {}, true)',
    )
    return {
        ROOT / "docs/assets/javascripts/playground-icons.js": icon_data,
        ROOT / "docs/overrides/main.html": main_template,
        ROOT / "docs/overrides/partials/palette.html": palette_template,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, content in generate().items():
        if args.check:
            if not path.exists() or path.read_text() != content:
                parser.exit(1, "Docs preview assets need regeneration.\n")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)



if __name__ == "__main__":
    main()
