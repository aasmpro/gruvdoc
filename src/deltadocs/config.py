"""Shared configuration generation and runtime defaults."""
from copy import deepcopy
from importlib.resources import files
import tomllib
from urllib.parse import quote_plus

import tomli_w

from .palette import NAMED_COLORS, COLORS, RELATIVE, resolve_name

from .schemes import SCHEMES, resolve as resolve_scheme
PALETTES = {name: COLORS for name in SCHEMES}
FONTS = ("JetBrains Mono", "Inter", "Roboto", "Roboto Mono", "Fira Code", "Source Code Pro")


def normalize(config):
    """Accept short section names and the older nested project layout."""
    if "project" not in config:
        config = {"project": config}
    project = deepcopy(config["project"])
    for key, value in config.items():
        if key != "project":
            project[key] = merge(project.get(key, {}), value) if isinstance(value, dict) and isinstance(project.get(key, {}), dict) else deepcopy(value)
    for short in ("name", "url", "author", "description"):
        if short in project:
            project[f"site_{short}"] = project.pop(short)
    return {"project": project}


def defaults():
    return normalize(tomllib.loads(files("deltadocs").joinpath("resources/defaults.toml").read_text()))


def merge(base, overrides):
    result = deepcopy(base)
    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = merge(result[key], value)
        else:
            result[key] = deepcopy(value)
    return result


def resolve_fonts(config):
    project = config["project"]
    if not isinstance(project.get("theme"), dict):
        return config
    theme_font = project.get("theme", {}).get("font", {})
    family = theme_font.get("diagram") if isinstance(theme_font, dict) else None
    if family:
        family = family.split(",", 1)[0].strip().strip("\"\'")
    theme_font = project.get("theme", {}).get("font", {})
    families = [family]
    for override in project.get("theme", {}).get("diagrams", {}).values():
        if isinstance(override, dict) and isinstance(override.get("font"), str):
            families.append(override["font"].strip())
    for family in families:
        if family and isinstance(theme_font, dict) and family not in (theme_font.get("text"), theme_font.get("code")):
            url = "https://fonts.googleapis.com/css2?family=" + quote_plus(family) + ":wght@400;700&display=swap"
            styles = project.setdefault("extra_css", [])
            if url not in styles:
                styles.append(url)
    return config


def resolve_links(config):
    """Adapt footer and social sections to Zensical's extra settings."""
    project = config["project"]
    footer = project.pop("footer", {})
    if not isinstance(footer, dict) or set(footer) - {"note", "social", "copyright", "generator"}:
        raise ValueError("footer accepts note, social, copyright, and generator")
    if "copyright" in footer:
        project["copyright"] = footer["copyright"]
    if "generator" in footer:
        project.setdefault("extra", {})["generator"] = footer["generator"]
    for key, target in (("note", "footer"), ("social", "social")):
        if key in footer:
            if not isinstance(footer[key], list):
                raise ValueError(f"footer.{key} must be a list")
            entries = deepcopy(footer[key])
            for entry in entries:
                if isinstance(entry, dict) and "url" in entry:
                    entry["link"] = entry.pop("url")
            project.setdefault("extra", {})[target] = entries
    return config


def resolve_nav(config):
    """Adapt grouped navigation settings to Zensical."""
    project = config["project"]
    nav = project.get("nav")
    if not isinstance(nav, dict):
        return config
    unknown = set(nav) - {"features", "items", "exclude"}
    if unknown:
        raise ValueError(f"Unknown nav settings: {', '.join(sorted(unknown))}")
    project.pop("nav")
    if "items" in nav:
        project["nav"] = nav["items"]
    if "exclude" in nav:
        project["not_in_nav"] = nav["exclude"]
    if "features" in nav:
        features = nav["features"]
        if not isinstance(features, list) or not all(isinstance(item, str) and item for item in features):
            raise ValueError("nav.features must be a list of feature names")
        theme = project.setdefault("theme", {})
        theme["features"] = [item for item in theme.get("features", []) if not item.startswith(("navigation.", "toc."))] + [item if item.startswith(("navigation.", "toc.")) else f"navigation.{item}" for item in features]
    return config


def resolve_repo(config):
    """Adapt grouped repository settings to Zensical's native fields."""
    project = config["project"]
    repo = project.pop("repo", {})
    if not isinstance(repo, dict):
        raise ValueError("project.repo must be a table")
    fields = {"name": "repo_name", "url": "repo_url", "edit_uri": "edit_uri", "edit_uri_template": "edit_uri_template", "remote_branch": "remote_branch", "remote_name": "remote_name"}
    for key in repo:
        if key not in (*fields, "position"):
            raise ValueError(f"Unknown project.repo setting: {key}")
    for key, target in fields.items():
        if key in repo:
            project[target] = repo[key]
    position = repo.get("position", "header")
    if position not in ("header", "footer"):
        raise ValueError("project.repo.position must be header or footer")
    # Custom theme keys are omitted from Zensical's template context.
    if position == "footer":
        project.setdefault("extra", {}).setdefault("deltadocs", {})["repo_position"] = position
    return config


def color_modes(value, path):
    """Expand a shared value or validate a pair of mode-specific values."""
    if isinstance(value, dict):
        if set(value) != {"dark", "light"}:
            raise ValueError(f"{path} must contain dark and light")
        return value
    return {"dark": value, "light": value}


def palette_color(value, path, mode="light", scheme="gruvbox"):
    """Resolve a DeltaDocs color name or a CSS hex color safely."""
    import re
    if isinstance(value, str):
        name = value if scheme != "gruvbox" and value in RELATIVE else resolve_name(value, mode)
        if name in NAMED_COLORS or (scheme != "gruvbox" and name in RELATIVE):
            return f"var(--color-{name})"
    if isinstance(value, str) and re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", value):
        return value
    raise ValueError(f"{path} must be a DeltaDocs color name or hex color")


def resolve_palette(config):
    """Resolve each bundled palette entry independently before renderer setup."""
    project = config["project"]
    theme = project.get("theme")
    if not isinstance(theme, dict):
        return config
    palette = theme.get("palette")
    if not isinstance(palette, (dict, list)):
        return config
    entries = []
    palettes = palette if isinstance(palette, list) else [palette]
    for index, entry in enumerate(palettes):
        if not isinstance(entry, dict):
            raise ValueError("theme.palette entries must be tables")
        scheme = entry.get("scheme", "gruvbox")
        if (not isinstance(scheme, str) or scheme not in PALETTES) and theme.get("name") not in ("deltadocs",):
            continue
        if "variant" in entry:
            raise ValueError("theme.palette.variant is no longer supported; select a named scheme such as catppuccin-mocha with theme.palette.scheme")
        resolved = resolve_scheme(scheme)
        modes = {"dark": {}, "light": {}}
        for mode, colors in resolved.items():
            if scheme != "gruvbox":
                modes[mode].update(background=colors["background"], text=colors["text"])
            if scheme != "gruvbox":
                modes[mode]["variables"] = colors["variables"]
            modes[mode]["named_colors"] = {
                name: (f"var(--color-{name})" if scheme != "gruvbox" else palette_color(name, f"theme.palette.{name}", mode))
                for name in RELATIVE
            }
            for key in ("primary", "accent"):
                modes[mode][key] = palette_color(colors[key], f"theme.palette.{key}", mode)
        for key in ("primary", "accent", "background", "text"):
            if key not in entry:
                continue
            for mode, value in color_modes(entry[key], f"theme.palette.{key}").items():
                modes[mode][key] = palette_color(value, f"theme.palette.{key}.{mode}", mode, scheme)
        for key in ("primary", "accent"):
            entry[key] = color_modes(entry.get(key, resolved["dark"][key]), f"theme.palette.{key}")["dark"]
        diagram_theme = deepcopy(theme)
        diagram_theme["palette"] = deepcopy(entry)
        diagram_theme["name"] = "deltadocs"
        diagram_config = resolve_diagram_palette({"project": {"theme": diagram_theme}})
        entry_diagrams = diagram_config["project"]["theme"].get("diagrams", {})
        selector = scheme
        if isinstance(palette, list):
            selector = f"deltadocs-{index}"
            entry["scheme"] = selector
        entries.append({"scheme": selector, "family": SCHEMES[scheme]["family"], "modes": modes,
                        "diagrams": entry_diagrams,
                        "adapted": {mode: colors["adapted"] for mode, colors in resolved.items()}})
    if entries:
        extra = project.setdefault("extra", {}).setdefault("deltadocs", {})
        extra["palette_entries"] = entries
        extra["palette_modes"] = entries[0]["modes"]
        extra["palette_names"] = list(dict.fromkeys((*NAMED_COLORS, *RELATIVE)))
    return config


def resolve_diagram_palette(config):
    """Translate the public palette settings to the renderer's palette."""
    theme = config["project"].get("theme")
    if not isinstance(theme, dict):
        return config
    palette = theme.get("palette", {})
    if isinstance(palette, list):
        palette = palette[0] if palette else {}
    if not isinstance(palette, dict):
        return config
    colors = palette.get("diagram", "inherit")
    if isinstance(colors, dict):
        resolved = {}
        for color_mode, selected in color_modes(colors, "theme.palette.diagram").items():
            temporary = {"project": {"theme": {"name": "deltadocs", "palette": {
                **palette, "diagram": selected,
            }}}}
            resolved[color_mode] = resolve_diagram_palette(temporary)["project"]["theme"]["diagrams"]["palette"]
        # Resolve shared options and per-diagram overrides through the same path.
        palette["diagram"] = colors["dark"]
        resolve_diagram_palette(config)
        palette["diagram"] = colors
        theme["diagrams"]["palette"]["modes"] = resolved
        return config
    mode = palette.get("diagram_mode", "palette")
    if palette.get("scheme") != "gruvbox" and theme.get("name") not in ("deltadocs",) and "diagram" not in palette and "diagram_mode" not in palette:
        return config
    if mode not in ("palette", "strict", "shades"):
        raise ValueError("theme.palette.diagram_mode must be palette, strict, or shades")
    inherited = isinstance(colors, str) and colors in ("inherit", "inherite")
    if inherited:
        colors = [palette.get("primary", "green"), palette.get("accent", "green")]
        colors = ["blue" if color == "black" else color for color in colors]
    elif not isinstance(colors, list) or not colors:
        raise ValueError("theme.palette.diagram must be inherit or a nonempty color list")
    import re
    for color in ([] if inherited else colors):
        if not isinstance(color, str) or not (color in (*COLORS, *NAMED_COLORS) or re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?", color)):
            raise ValueError(f"Invalid diagram color: {color!r}")
    theme.setdefault("diagrams", {})["palette"] = {
        "colors": [] if inherited else list(dict.fromkeys(colors)),
        "strict": mode != "palette",
        "shades": mode == "shades",
    }
    if inherited:
        theme["diagrams"]["palette"]["inherit"] = True
    diagrams = theme["diagrams"]
    reserved = {"palette", "border", "font", "themeVariables", "options"}
    for diagram_type, override in list(diagrams.items()):
        if diagram_type in reserved or not isinstance(override, dict):
            continue
        if "palette" in override or "palette_mode" in override:
            selected = override.get("palette", "inherit" if inherited else colors)
            selected_mode = override.pop("palette_mode", mode)
            temporary = {"project": {"theme": {"palette": {
                "diagram": selected, "diagram_mode": selected_mode,
            }}}}
            temporary["project"]["theme"]["name"] = "deltadocs"
            override["palette"] = resolve_diagram_palette(temporary)["project"]["theme"]["diagrams"]["palette"]
        if "font" in override and (not isinstance(override["font"], str) or not override["font"].strip()):
            raise ValueError(f"theme.diagrams.{diagram_type}.font must be a font name string")
    return config


def _inline_value(value):
    """Keep nested extension/plugin options inside their entry's inline table."""
    if isinstance(value, dict):
        entries = []
        for key, item in value.items():
            encoded_key = tomli_w.dumps({key: 0}).partition(" = ")[0]
            entries.append(f"{encoded_key} = {_inline_value(item)}")
        return "{ " + ", ".join(entries) + " }" if entries else "{}"
    if isinstance(value, list):
        return "[" + ", ".join(_inline_value(item) for item in value) + "]"
    return tomli_w.dumps({"value": value}).partition(" = ")[2].strip()


def serialize(config):
    """Group extensions and plugins under their parent tables."""
    config = deepcopy(config)
    project = config["project"]
    theme = project.get("theme", {})
    groups = {}
    if isinstance(theme, dict):
        groups.update({f"theme.{name}": theme.pop(name) for name in ("diagrams", "admonitions") if name in theme})
    for name in ("markdown_extensions", "plugins"):
        if isinstance(project.get(name), dict):
            groups[name] = project.pop(name)
    sections = {key: project.pop(key) for key in ("repo", "nav", "theme", "footer", "extra", "validation", "plugins", "markdown_extensions") if key in project}
    for short in ("name", "url", "author", "description"):
        if f"site_{short}" in project:
            project[short] = project.pop(f"site_{short}")
    result = tomli_w.dumps({"project": project, **sections})
    for name, entries in groups.items():
        result += f"\n[{name}]\n"
        for key, value in entries.items():
            encoded_key = tomli_w.dumps({key: 0}).partition(" = ")[0]
            result += f"{encoded_key} = {_inline_value(value)}\n"
    return result


def generate(mode, settings):
    config = merge(defaults(), settings)
    if mode == "basic":
        project = config["project"]
        theme = project["theme"]
        config = {"project": {
            **{key: project[key] for key in ("site_name", "site_url", "site_author", "site_description") if project.get(key)},
            "repo": project["repo"],
            "theme": {
                **{key: theme[key] for key in ("name", "palette", "font", "mode", "icon_set")},
                **{key: theme[key] for key in ("icon",) if key in theme},
            },
        }}
    else:
        resolve_fonts(config)
    output = serialize(config)
    if mode == "full":
        output += files("deltadocs").joinpath("resources/options.toml").read_text()
    return output
