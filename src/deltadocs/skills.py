"""Offline, project-local installation of the bundled Agent Skill."""
from hashlib import sha256
from importlib.metadata import version
from importlib.resources import files
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import tempfile

SHARED = '.agents/skills/deltadocs'
# Shared discovery is verified in skills CLI 1.10.1 and agent documentation.
AGENTS = {
    'codex': SHARED,
    'claude-code': '.claude/skills/deltadocs',
    'cursor': SHARED,
    'gemini-cli': SHARED,
    'opencode': '.opencode/skills/deltadocs',
}
MARKER = '.deltadocs-skill.json'


def bundled():
    """Read Traversable resources without assuming an unpacked wheel."""
    def walk(directory, prefix=''):
        result = {}
        for child in directory.iterdir():
            name = prefix + child.name
            if child.is_dir():
                result.update(walk(child, name + '/'))
            elif child.is_file():
                result[name] = child.read_bytes()
        return result
    return walk(files('deltadocs').joinpath('resources/skills/deltadocs'))


def digest(content):
    return sha256(content).hexdigest()


def metadata(payload):
    import yaml
    header = yaml.safe_load(payload['SKILL.md'].decode().split('---', 2)[1])
    return {'format': 1, 'name': 'deltadocs', 'source': 'deltadocs-python',
            'skill_version': header['metadata']['version'], 'deltadocs_version': version('deltadocs'),
            'hashes': {name: digest(content) for name, content in payload.items()}}


def selected_agents(agents=None):
    selected = list(dict.fromkeys(agents or ['codex']))
    unknown = set(selected) - AGENTS.keys()
    if unknown:
        raise ValueError('Unknown agents: ' + ', '.join(sorted(unknown)))
    return selected


def detect_agents(root=Path('.')):
    hints = {'codex': '.codex', 'claude-code': '.claude', 'cursor': '.cursor',
             'gemini-cli': '.gemini', 'opencode': '.opencode'}
    return [agent for agent, directory in hints.items() if (root / directory).is_dir()]


def safe_path(root, relative):
    """Reject symlink parents, including links that stay inside the project."""
    part = PurePosixPath(relative)
    if part.is_absolute() or not part.parts or any(p in ('.', '..') or ':' in p for p in part.parts) or '\\' in relative:
        raise ValueError(f'Unsafe skill path: {relative}')
    path = root.joinpath(*part.parts)
    for parent in path.parents:
        if parent == root:
            break
        if parent.is_symlink():
            raise ValueError(f'Symlink parent is not allowed: {parent}')
    return path


def read_manifest(path):
    marker = path / MARKER
    if not marker.exists() and not marker.is_symlink():
        return None
    if marker.is_symlink() or not marker.is_file():
        raise ValueError(f'Unsafe skill manifest: {marker}')
    try:
        data = json.loads(marker.read_text(encoding='utf-8'))
        if (not isinstance(data, dict) or data.get('format') != 1 or data.get('name') != 'deltadocs'
                or data.get('source') != 'deltadocs-python' or not isinstance(data.get('hashes'), dict)
                or not data['hashes'] or 'SKILL.md' not in data['hashes']
                or not all(isinstance(data.get(key), str) for key in ('skill_version', 'deltadocs_version'))):
            raise ValueError('unsupported manifest format')
        for name, hash_value in data['hashes'].items():
            safe_path(path, name)
            if name == MARKER or not isinstance(hash_value, str) or len(hash_value) != 64:
                raise ValueError('invalid managed file')
        return data
    except (ValueError, TypeError) as error:
        raise ValueError(f'Invalid skill manifest at {marker}: {error}') from error


def differences(path, manifest):
    changed = []
    for name, expected in manifest['hashes'].items():
        target = safe_path(path, name)
        if target.is_dir() and not target.is_symlink():
            raise ValueError(f'Conflicting managed file directory: {target}')
        if target.is_symlink() or not target.is_file() or digest(target.read_bytes()) != expected:
            changed.append(name)
    return changed


def inspect(root, relative, payload):
    path = safe_path(root, relative)
    if path.is_symlink():
        expected = os.path.relpath(root / SHARED, path.parent)
        if relative != SHARED and os.readlink(path) == expected:
            return {'path': relative, 'state': 'linked' if path.is_dir() else 'broken-link'}
        return {'path': relative, 'state': 'conflict'}
    if not path.exists():
        return {'path': relative, 'state': 'missing'}
    if not path.is_dir():
        return {'path': relative, 'state': 'conflict'}
    try:
        manifest = read_manifest(path)
        if manifest is None:
            return {'path': relative, 'state': 'unmanaged'}
        changed = differences(path, manifest)
    except ValueError as error:
        return {'path': relative, 'state': 'conflict', 'error': str(error)}
    state = 'modified' if changed else ('current' if manifest == metadata(payload) else 'outdated')
    return {'path': relative, 'state': state, 'changed': changed,
            'skill_version': manifest.get('skill_version'), 'deltadocs_version': manifest.get('deltadocs_version')}


def status(root=Path('.'), agents=None):
    root = Path(root).resolve()
    payload = bundled()
    selected = selected_agents(agents or list(AGENTS))
    paths = list(dict.fromkeys([SHARED, *(AGENTS[agent] for agent in selected)]))
    return [inspect(root, relative, payload) for relative in paths]


def _check_tree(path):
    # Never traverse an unexpected link while staging or removing a directory.
    for child in path.rglob('*'):
        if child.is_symlink() or (not child.is_file() and not child.is_dir()):
            raise ValueError(f'Unexpected file type in skill installation: {child}')


def _write_payload(directory, payload):
    for name, content in payload.items():
        path = safe_path(directory, name)
        if path.exists() and not path.is_file():
            raise ValueError(f'Conflicting skill file: {path}')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    (directory / MARKER).write_text(json.dumps(metadata(payload), indent=2) + '\n', encoding='utf-8')


def _commit(changes):
    """Stage every target first; restore previous targets on a failed rename."""
    backups, installed = [], []
    try:
        for target, staged in changes:
            if target.exists() or target.is_symlink():
                backup = staged.with_name(staged.name + '-previous')
                target.rename(backup)
                backups.append((target, backup))
            staged.rename(target)
            installed.append(target)
    except (OSError, KeyboardInterrupt):
        for target in reversed(installed):
            if target.is_symlink():
                target.unlink()
            else:
                shutil.rmtree(target)
        for target, backup in reversed(backups):
            backup.rename(target)
        raise


def install(root=Path('.'), agents=None, *, copy=False, force=False, dry_run=False):
    root = Path(root).resolve()
    selected = selected_agents(agents)
    payload = bundled()
    paths = list(dict.fromkeys([SHARED, *(AGENTS[agent] for agent in selected)]))
    report = [inspect(root, relative, payload) for relative in paths]
    for item in report:
        state = item['state']
        if state in ('conflict', 'unmanaged') or (state == 'modified' and not force):
            raise ValueError(f"Preserved {item['path']}: {state}; inspect it before proceeding" + (' (use --force for managed edits)' if state == 'modified' else ''))
        path = safe_path(root, item['path'])
        if path.is_dir() and not path.is_symlink():
            _check_tree(path)
            manifest = read_manifest(path)
            for name in payload.keys() - manifest['hashes'].keys():
                incoming = safe_path(path, name)
                if incoming.exists():
                    raise ValueError(f'Preserved untracked skill file: {incoming}')
    if dry_run:
        return report
    changes = []
    # A temporary sibling allows atomic replacement on the same filesystem.
    with tempfile.TemporaryDirectory(prefix='.deltadocs-skill-', dir=root) as temporary:
        staging = Path(temporary)
        for index, item in enumerate(report):
            relative, state = item['path'], item['state']
            target = safe_path(root, relative)
            if state == 'current' or (target.is_symlink() and state == 'linked' and not copy):
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            staged = staging / str(index)
            if relative != SHARED and not copy and state in ('missing', 'broken-link', 'linked'):
                try:
                    staged.symlink_to(os.path.relpath(root / SHARED, target.parent), target_is_directory=True)
                except OSError:
                    staged.mkdir()
                    _write_payload(staged, payload)
            else:
                if target.is_dir() and not target.is_symlink():
                    shutil.copytree(target, staged)
                    old = read_manifest(target)
                    for name in old['hashes'].keys() - payload.keys():
                        safe_path(staged, name).unlink(missing_ok=True)
                else:
                    staged.mkdir()
                _write_payload(staged, payload)
            changes.append((target, staged))
        _commit(changes)
    return status(root, selected)


def update(root=Path('.'), agents=None, **options):
    root = Path(root).resolve()
    if agents is None:
        agents = [agent for agent, relative in AGENTS.items()
                  if (root / relative).exists() or (root / relative).is_symlink()]
        if not agents:
            raise ValueError('No skill installation found; use skill install')
    return install(root, agents, **options)


def remove(root=Path('.'), agents=None, *, force=False, dry_run=False):
    root = Path(root).resolve()
    selected = selected_agents(agents or list(AGENTS))
    paths = set(AGENTS[agent] for agent in selected)
    # A shared skill stays while an unselected alias still points at it.
    if SHARED in paths:
        for relative in set(AGENTS.values()) - paths:
            target = safe_path(root, relative)
            if target.is_symlink() and os.readlink(target) == os.path.relpath(root / SHARED, target.parent):
                paths.remove(SHARED)
                break
    report = [inspect(root, relative, bundled()) for relative in sorted(paths)]
    for item in report:
        if item['state'] in ('conflict', 'unmanaged') or (item['state'] == 'modified' and not force):
            raise ValueError(f"Preserved {item['path']}: {item['state']}")
        target = safe_path(root, item['path'])
        if target.is_dir() and not target.is_symlink():
            _check_tree(target)
    if dry_run:
        return report
    # Remove aliases before their shared source. Only recorded files are deleted.
    for item in sorted(report, key=lambda item: item['path'] == SHARED):
        target = safe_path(root, item['path'])
        if target.is_symlink():
            target.unlink()
        elif target.is_dir():
            manifest = read_manifest(target)
            for name in manifest['hashes']:
                safe_path(target, name).unlink(missing_ok=True)
            (target / MARKER).unlink()
            managed_directories = set()
            for name in manifest['hashes']:
                for parent in safe_path(target, name).parents:
                    if parent == target:
                        break
                    managed_directories.add(parent)
            for directory in sorted(managed_directories, key=lambda p: len(p.parts), reverse=True):
                if directory.is_dir() and not any(directory.iterdir()):
                    directory.rmdir()
            if not any(target.iterdir()):
                target.rmdir()
    return report


def export(directory):
    """Export a portable unmanaged skill into a new directory."""
    directory = Path(directory)
    if directory.is_absolute():
        # An absolute export explicitly selects its parent, like --directory.
        # Resolve platform aliases such as macOS /var before checking the leaf.
        directory = directory.parent.resolve() / directory.name
    else:
        directory = safe_path(Path.cwd().resolve(), directory.as_posix())
    if directory.exists() or directory.is_symlink():
        raise FileExistsError(f'{directory} already exists')
    directory.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.deltadocs-export-', dir=directory.parent) as temporary:
        staged = Path(temporary) / 'skill'
        staged.mkdir()
        _write_payload(staged, bundled())
        (staged / MARKER).unlink()
        staged.rename(directory)
    return directory
