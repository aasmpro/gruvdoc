"""Run with the Python interpreter of an isolated wheel installation."""
from pathlib import Path
import socket
import subprocess
import time
import sys
import tempfile
import tomllib

from deltadocs.config import normalize, serialize


# Direct Zensical usage bypasses the DeltaDocs configuration adapter.
with tempfile.TemporaryDirectory() as temporary:
    directory = Path(temporary)
    (directory / 'docs').mkdir()
    (directory / 'docs/index.md').write_text('# Direct theme installation\n')
    (directory / 'deltadocs.toml').write_text(
        '[project]\nsite_name = "Direct theme"\n[project.theme]\nname = "deltadocs"\n'
    )
    result = subprocess.run(
        [str(Path(sys.executable).parent / 'zensical'), 'build', '--strict', '--config-file', 'deltadocs.toml'],
        cwd=directory, text=True, capture_output=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    html = (directory / 'site/index.html').read_text()
    assert 'assets/stylesheets/styles.css' in html
    assert 'assets/javascripts/tablesort.js' in html
    assert 'data-default-mode="auto"' in html or 'data-default-mode=auto' in html
    print('Installed-wheel direct Zensical theme build passed')


def run(directory, *args):
    result = subprocess.run([sys.executable, '-c', 'from deltadocs import main; main()', *args], cwd=directory, text=True, capture_output=True)
    if result.returncode:
        raise AssertionError(result.stdout + result.stderr)
    return result


with tempfile.TemporaryDirectory() as temporary:
    root = Path(temporary)
    for mode in ('basic', 'full'):
        directory = root / mode
        directory.mkdir()
        run(directory, 'export', 'config', mode)
        path = directory / 'deltadocs.toml'
        config = normalize(tomllib.loads(path.read_text()))
        config['project']['theme']['font']['diagram'] = 'Roboto Mono'
        path.write_text(serialize(config))
        (directory / 'docs').mkdir()
        (directory / 'docs/index.md').write_text('# Wheel smoke\n\n```mermaid\ngraph LR\n A --> B\n```\n')
        run(directory, 'build', '--strict')
        html = (directory / 'site/index.html').read_text()
        assert 'mermaid' in html and 'gruvbox' in html
        external = directory / 'site/assets/external'
        assert list(external.rglob('*.woff*')), 'Expected locally served fonts'
        assert any('Roboto Mono' in p.read_text() for p in external.rglob('*.css'))
        run(directory, 'export', 'theme', 'overrides')
        run(directory, 'export', 'workflow')
        assert (directory / 'overrides/main.html').exists()
        assert 'deltadocs build --strict' in (directory / '.github/workflows/deltadocs.yml').read_text()
        print(f'{mode}: installed-wheel build, diagram font, and exports passed')

# Preview must re-read the user's original config on rebuild.
with tempfile.TemporaryDirectory() as temporary:
    directory = Path(temporary)
    (directory / 'docs').mkdir()
    (directory / 'docs/index.md').write_text('# Preview\n')
    path = directory / 'deltadocs.toml'
    path.write_text('[project]\nsite_name="Reload Before"\n[project.theme]\nfont=false\n[project.plugins.privacy]\nenabled=false\n')
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    with (directory / 'serve.log').open('w') as log:
        process = subprocess.Popen([sys.executable, '-c', 'from deltadocs import main; main()', 'serve', '--dev-addr', f'127.0.0.1:{port}'], cwd=directory, stdout=log, stderr=log)
        try:
            for expected in ('Reload Before', 'Reload After'):
                if expected.endswith('After'):
                    path.write_text(path.read_text().replace('Reload Before', 'Reload After'))
                for _ in range(150):
                    page = directory / 'site/index.html'
                    if page.exists() and expected in page.read_text():
                        break
                    if process.poll() is not None:
                        raise AssertionError((directory / 'serve.log').read_text())
                    time.sleep(.1)
                else:
                    raise AssertionError('Preview did not render ' + expected)
            print('Preview initial build and configuration reload passed')
        finally:
            process.terminate()
            process.wait(timeout=10)

# Migration must work from the installed wheel and retain native palette forms.
with tempfile.TemporaryDirectory() as temporary:
    directory = Path(temporary)
    source = directory / 'zensical.toml'
    source.write_text('''[project]
site_name = "Migrated native site"
[project.theme]
name = "zensical"
font = false
[[project.theme.palette]]
scheme = "default"
primary = "indigo"
toggle = {icon = "material/weather-night", name = "Dark"}
[[project.theme.palette]]
scheme = "slate"
primary = "pink"
toggle = {icon = "material/weather-sunny", name = "Light"}
''')
    before = source.read_bytes()
    (directory / 'docs').mkdir()
    (directory / 'docs/index.md').write_text('# Migrated site\n')
    run(directory, 'migrate', 'zensical.toml')
    assert source.read_bytes() == before
    converted = tomllib.loads((directory / 'deltadocs.toml').read_text())
    assert converted['project']['defaults'] is False
    assert isinstance(converted['theme']['palette'], list)
    assert converted['theme']['font'] is False
    run(directory, 'build', '--strict')
    assert 'Migrated native site' in (directory / 'site/index.html').read_text()
    print('Installed-wheel conversion and native multi-palette build passed')

# Setup discovery/prefilling also works with MkDocs from the installed wheel.
from types import SimpleNamespace
from unittest.mock import patch
from deltadocs.cli import setup
with tempfile.TemporaryDirectory() as temporary:
    directory = Path(temporary)
    source = directory / 'mkdocs.yml'
    source.write_text('''site_name: Imported setup
site_url: https://example.com/
docs_dir: manual
theme:
  name: zensical
  font: false
  palette:
    - scheme: default
    - scheme: slate
plugins: [search]
''')
    before = source.read_bytes()
    (directory / 'manual').mkdir()
    page = directory / 'manual/index.md'
    page.write_text('# Keep this page\n')
    previous = Path.cwd()
    try:
        import os
        os.chdir(directory)
        def prompt(message, **options):
            if message == 'AI coding agents':
                options['default'] = [choice.value for choice in options['choices'] if choice.checked]
            return SimpleNamespace(message=message, **options)
        with patch('sys.stdin.isatty', return_value=True), patch('questionary.text', side_effect=prompt), patch('questionary.select', side_effect=prompt), patch('deltadocs.cli.SchemeQuestion', side_effect=prompt), patch('questionary.confirm', side_effect=prompt), patch('questionary.checkbox', side_effect=prompt), patch('deltadocs.cli.ask', side_effect=lambda question: question.default):
            setup()
    finally:
        os.chdir(previous)
    output = tomllib.loads((directory / 'deltadocs.toml').read_text())
    assert output['project']['name'] == 'Imported setup'
    assert output['project']['defaults'] is False
    assert output['theme']['font'] is False
    assert isinstance(output['theme']['palette'], list)
    assert page.read_text() == '# Keep this page\n'
    assert source.read_bytes() == before
    run(directory, 'build', '--strict')
    print('Installed-wheel MkDocs setup discovery/prefilling and strict build passed')


# Skill resources/lifecycle must work offline with only the installed wheel.
from deltadocs import skills
with tempfile.TemporaryDirectory() as temporary:
    directory = Path(temporary)
    with patch('socket.socket', side_effect=AssertionError('Skill installation attempted network access')):
        report = skills.install(directory, list(skills.AGENTS))
        assert all(item['state'] in ('current', 'linked') for item in report)
        for name, content in skills.bundled().items():
            assert (directory / skills.SHARED / name).read_bytes() == content
        skills.update(directory)
        skills.export(directory / 'portable')
        skills.remove(directory)
    assert not (directory / skills.SHARED).exists()
    run(directory, 'setup', '--non-interactive', '--agents', 'codex,claude-code')
    before = (directory / 'deltadocs.toml').read_bytes()
    run(directory, 'setup', '--non-interactive')
    assert (directory / 'deltadocs.toml').read_bytes() == before
    assert (directory / '.claude/skills/deltadocs/references/setup.md').is_file()
    print('Installed-wheel offline skill lifecycle, export and non-interactive setup passed')

# Use the existing llmstxt engine integration and exclude production drafts.
with tempfile.TemporaryDirectory() as temporary:
    directory = Path(temporary)
    (directory / 'docs/drafts').mkdir(parents=True)
    (directory / 'docs/index.md').write_text('# Public guide\n\nPublic content.\n')
    (directory / 'docs/drafts/private.md').write_text('# Private draft\n\nDRAFT_SENTINEL_NOT_FOR_PUBLICATION\n')
    (directory / 'deltadocs.toml').write_text('[project]\nname="LLM smoke"\nurl="https://example.com/docs/"\n[theme]\nfont=false\n[plugins.privacy]\nenabled=false\n')
    run(directory, 'build', '--strict')
    for name in ('llms.txt', 'llms-full.txt'):
        content = (directory / 'site' / name).read_text()
        assert 'Public guide' in content
        assert 'DRAFT_SENTINEL_NOT_FOR_PUBLICATION' not in content
        assert 'private' not in content
        if name == 'llms.txt':
            assert 'https://example.com/docs/' in content
    print('Installed-wheel LLM index/full output and production draft exclusion passed')
