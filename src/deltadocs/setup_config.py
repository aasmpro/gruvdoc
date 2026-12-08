"""Discover existing documentation settings and preserve them during setup."""
import os
from pathlib import Path
import tomllib
from importlib.resources import files

import yaml

from .config import defaults, generate, merge, normalize, serialize
from .converter import convert_data

CONFIG_NAMES = ("deltadocs.toml", "zensical.toml", "mkdocs.yml", "mkdocs.yaml")


class ConfigLoader(yaml.SafeLoader):
    """Read configuration tags as data, without importing Python objects."""


def _python_name(loader, suffix, node):
    loader.construct_scalar(node)
    return suffix


def _environment(loader, node):
    values = loader.construct_sequence(node) if isinstance(node, yaml.SequenceNode) else [loader.construct_scalar(node)]
    if not values:
        raise ValueError("!ENV requires an environment variable name")
    names = values[:-1] if len(values) > 1 else values
    for name in names:
        if str(name) in os.environ:
            raw = os.environ[str(name)]
            parsed = yaml.safe_load(raw)
            return raw if isinstance(parsed, (dict, list)) else parsed
    if len(values) > 1:
        return values[-1]
    raise ValueError(f"Environment variable {values[0]} is not set")


ConfigLoader.add_multi_constructor("tag:yaml.org,2002:python/name:", _python_name)
ConfigLoader.add_constructor("!ENV", _environment)


def _yaml_config(path, seen=()):
    path = path.resolve()
    if path in seen:
        raise ValueError(f"Configuration inheritance cycle at {path}")
    try:
        with path.open(encoding="utf-8") as stream:
            data = yaml.load(stream, Loader=ConfigLoader)
    except yaml.YAMLError as error:
        raise ValueError(f"Cannot read {path.name}: {error}") from error
    if not isinstance(data, dict):
        raise ValueError(f"{path.name} must contain a configuration mapping")
    if "INHERIT" in data:
        parent = data.pop("INHERIT")
        if not isinstance(parent, str):
            raise ValueError("INHERIT must be a configuration file path")
        data = merge(_yaml_config(path.parent / parent, (*seen, path)), data)
    # MkDocs uses null for an enabled plugin with no options.
    plugins = data.get("plugins")
    if isinstance(plugins, dict):
        data["plugins"] = {key: {} if value is None else value for key, value in plugins.items()}
    elif isinstance(plugins, list):
        data["plugins"] = [{key: {} if value is None else value for key, value in entry.items()} if isinstance(entry, dict) else entry for entry in plugins]
    # Null core settings mean use the engine default, and TOML has no null value.
    return {key: value for key, value in data.items() if value is not None}


def _check_serializable(value, path="config"):
    if value is None:
        raise ValueError(f"{path} is null; set an explicit value before importing into TOML")
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError(f"{path} contains a non-string key")
            _check_serializable(item, f"{path}.{key}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            _check_serializable(item, f"{path}[{index}]")


def discover(directory=Path(".")):
    found = [directory / name for name in CONFIG_NAMES if (directory / name).is_file()]
    if not found:
        return None, None, []
    source = found[0]
    if source.suffix == ".toml":
        with source.open("rb") as stream:
            raw = tomllib.load(stream)
    else:
        raw = _yaml_config(source)
    if not isinstance(raw, dict):
        raise ValueError(f"{source.name} must contain a configuration mapping")
    _check_serializable(raw)
    existing = normalize(raw if source.name == "deltadocs.toml" else convert_data(raw))
    # Detect unrepresentable values before asking questions or creating files.
    try:
        serialize(existing)
    except TypeError as error:
        raise ValueError(f"{source.name} contains a value that TOML cannot represent: {error}") from error
    return source, existing, found[1:]


def prefill(existing):
    return merge(defaults(), existing or {})["project"]


def setup_content(mode, existing, answers):
    if existing is None:
        if mode == "basic":
            basic = normalize(tomllib.loads(generate(mode, answers)))
            return serialize(merge(basic, answers))
        return generate(mode, answers)
    settings = merge(existing, answers)
    if existing["project"].get("defaults", True) is False:
        content = serialize(settings)
        if mode == "full":
            content += files("deltadocs").joinpath("resources/options.toml").read_text()
        return content
    if mode == "full":
        return generate(mode, settings)
    basic = normalize(tomllib.loads(generate("basic", settings)))
    return serialize(merge(basic, settings))


def starter_path(existing):
    directory = (existing or {}).get("project", {}).get("docs_dir", "docs")
    if not isinstance(directory, str) or Path(directory).is_absolute():
        raise ValueError("docs_dir must be a relative directory")
    index = Path(directory) / "index.md"
    if not index.resolve().is_relative_to(Path.cwd().resolve()):
        raise ValueError("docs_dir must stay inside the project directory")
    return index
