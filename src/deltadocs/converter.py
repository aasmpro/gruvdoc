"""Convert Zensical TOML to the DeltaDocs configuration layout."""
from copy import deepcopy
from pathlib import Path
import tomllib

from .config import serialize

REPO_FIELDS = {
    "repo_name": "name", "repo_url": "url", "edit_uri": "edit_uri",
    "edit_uri_template": "edit_uri_template", "remote_name": "remote_name",
    "remote_branch": "remote_branch",
}


def convert_data(raw):
    """Preserve native values without importing DeltaDocs feature defaults."""
    project = deepcopy(raw.get("project", raw))
    if not isinstance(project, dict):
        raise ValueError("Zensical project must be a table")
    if "project" in raw and set(raw) != {"project"}:
        raise ValueError("Expected a Zensical config with all settings under [project]")
    project["defaults"] = False
    repo = {short: project.pop(native) for native, short in REPO_FIELDS.items() if native in project}
    if repo:
        project["repo"] = repo
    theme = project.get("theme")
    if isinstance(theme, str):
        theme = project["theme"] = {"name": theme}
    nav = {}
    if "nav" in project:
        nav["items"] = project.pop("nav")
    if "not_in_nav" in project:
        nav["exclude"] = project.pop("not_in_nav")
    if isinstance(theme, dict) and "features" in theme:
        features = theme["features"]
        if isinstance(features, list):
            nav["features"] = [name.removeprefix("navigation.") if name.startswith("navigation.") else name for name in features if name.startswith(("navigation.", "toc."))]
            theme["features"] = [name for name in features if not name.startswith(("navigation.", "toc."))]
    if nav:
        project["nav"] = nav
    footer = {}
    if "copyright" in project:
        footer["copyright"] = project.pop("copyright")
    extra = project.get("extra", {})
    if isinstance(extra, dict):
        for native, short in (("social", "social"), ("footer", "note")):
            if native in extra:
                entries = extra.pop(native)
                if isinstance(entries, list):
                    for entry in entries:
                        if isinstance(entry, dict) and "link" in entry:
                            entry["url"] = entry.pop("link")
                footer[short] = entries
        if "generator" in extra:
            footer["generator"] = extra.pop("generator")
        if not extra:
            project.pop("extra", None)
    if footer:
        project["footer"] = footer
    return {"project": project}


def convert_file(source, destination):
    source, destination = Path(source), Path(destination)
    if source.resolve() == destination.resolve():
        raise ValueError("Source and output must be different files")
    if source.suffix.lower() != ".toml":
        raise ValueError("Conversion expects a Zensical .toml configuration")
    if source.parent.resolve() != destination.parent.resolve():
        raise ValueError("Keep the output beside the source config so relative paths retain their meaning")
    with source.open("rb") as stream:
        raw = tomllib.load(stream)
    return serialize(convert_data(raw))
