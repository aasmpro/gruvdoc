"""Shared configuration generation and runtime defaults."""
from copy import deepcopy
from importlib.resources import files
import math
import re
import tomllib
from urllib.parse import quote_plus

import tomli_w

from .palette import NAMED_COLORS, COLORS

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


def resolve_style(config):
    """Resolve site borders and shared diagram inheritance before palette expansion."""
    import re

    project = config["project"]
    theme = project.get("theme")
    if not isinstance(theme, dict):
        return config
    if theme.get("name") != "deltadocs" and "style" not in theme and "diagrams" not in theme:
        return config
    style = theme.get("style", {})
    if not isinstance(style, dict) or set(style) - {"border", "diagram_border"}:
        raise ValueError("theme.style accepts border and diagram_border tables")
    defaults = {"size": "0", "radius": "0.2rem"}
    length = r"(?:0|(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?:px|rem|em|ex|ch|cap|ic|lh|rlh|vw|vh|vi|vb|vmin|vmax|svw|svh|lvw|lvh|dvw|dvh|cm|mm|q|in|pt|pc))"

    def border(value, path):
        if not isinstance(value, dict) or set(value) - {"size", "color", "radius"}:
            raise ValueError(f"{path} accepts size, color, and radius")
        for key in ("size", "radius"):
            if key not in value:
                continue
            pattern = length if key == "size" else rf"(?:{length}|(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)%)"
            if not isinstance(value[key], str) or not re.fullmatch(pattern, value[key], re.IGNORECASE):
                raise ValueError(f"{path}.{key} must be a non-negative CSS length string")
        if "color" in value:
            color = value["color"]
            if not isinstance(color, str) or not (color in (*NAMED_COLORS, "background", "primary", "accent")
                    or re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})", color)):
                raise ValueError(f"{path}.color must be background, primary, accent, a palette name, or a hex color; omit color to follow text")
        return value

    shared = {**defaults, **border(style.get("border", {}), "theme.style.border")}
    diagrams = theme.setdefault("diagrams", {})
    if not isinstance(diagrams, dict):
        raise ValueError("theme.diagrams must be a table")
    # Accept the previous shared location as a compatibility fallback. The
    # canonical diagram override wins, and omitted fields inherit site borders.
    legacy = border(diagrams.get("border", {}), "theme.diagrams.border")
    override = border(style.get("diagram_border", {}), "theme.style.diagram_border")
    for diagram_type, options in diagrams.items():
        if diagram_type not in {"border", "palette", "font", "themeVariables", "options"} and isinstance(options, dict) and "border" in options:
            border(options["border"], f"theme.diagrams.{diagram_type}.border")
    diagrams["border"] = {**shared, **legacy, **override}
    if theme.get("name") == "deltadocs":
        project.setdefault("extra", {}).setdefault("deltadocs", {})["style"] = {"border": shared}
    return config


def palette_tints(palette, path="theme.palette"):
    """Validate shared or mode-specific tint percentages for one palette."""
    tints = {}
    for key in ("colored_bg_tint", "colored_fg_tint", "diagram_colored_bg_tint", "diagram_colored_fg_tint"):
        if key not in palette:
            continue
        modes = color_modes(palette[key], f"{path}.{key}")
        for mode, value in modes.items():
            if (isinstance(value, bool) or not isinstance(value, (int, float))
                    or not 0 <= value <= 100 or not math.isfinite(value)):
                raise ValueError(f"{path}.{key}.{mode} must be a number from 0 to 100")
        tints[key] = modes
    return tints


def palette_color(value, path, mode="light", scheme="gruvbox"):
    """Resolve a DeltaDocs color name or a CSS hex color safely."""
    import re
    if isinstance(value, str):
        name = value
        if name in NAMED_COLORS:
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
        schemes = color_modes(scheme, "theme.palette.scheme")
        for mode, selected in schemes.items():
            if not isinstance(selected, str) or selected not in SCHEMES:
                raise ValueError(f"theme.palette.scheme.{mode} must be a bundled scheme name")
        tints = palette_tints(entry, f"theme.palette[{index}]" if isinstance(palette, list) else "theme.palette")
        resolved = {mode: resolve_scheme(selected)[mode] for mode, selected in schemes.items()}
        modes = {"dark": {}, "light": {}}
        for mode, colors in resolved.items():
            if schemes[mode] != "gruvbox":
                modes[mode].update(background=colors["background"], text=colors["text"])
            if schemes[mode] != "gruvbox":
                modes[mode]["variables"] = colors["variables"]
            for key in ("primary", "accent"):
                modes[mode][key] = palette_color(colors[key], f"theme.palette.{key}", mode)
        for key in ("primary", "accent", "background", "text", "text_accent"):
            if key not in entry:
                continue
            for mode, value in color_modes(entry[key], f"theme.palette.{key}").items():
                modes[mode][key] = palette_color(value, f"theme.palette.{key}.{mode}", mode, schemes[mode])
        for key in ("primary", "accent"):
            entry[key] = color_modes(entry.get(key, resolved["dark"][key]), f"theme.palette.{key}")["dark"]
        code_modes = color_modes(entry.get("code", "inherit"), "theme.palette.code")
        code = {}
        for mode, selected in code_modes.items():
            if selected == "inherit":
                continue
            if not isinstance(selected, str) or selected not in SCHEMES:
                raise ValueError(f"theme.palette.code.{mode} must be inherit or a bundled scheme name")
            syntax = resolve_scheme(selected)[mode]
            values = syntax["variables"]
            code[mode] = {
                "fg": syntax["text"], "bg": syntax["background"],
                "hl-number": values["purple"], "hl-special": values["blue"],
                "hl-function": values["yellow"], "hl-constant": values["orange"],
                "hl-keyword": values["red"], "hl-string": values["green"],
                "hl-operator": values["red"], "hl-comment": values["gray"],
                **{f"hl-{token}": syntax["text"] for token in
                   ("name", "generic", "variable", "punctuation")},
            }
        diagram_theme = deepcopy(theme)
        diagram_theme["palette"] = deepcopy(entry)
        diagram_theme["name"] = "deltadocs"
        diagram_config = resolve_diagram_palette({"project": {"theme": diagram_theme}})
        entry_diagrams = diagram_config["project"]["theme"].get("diagrams", {})
        selector = scheme
        if isinstance(palette, list) or isinstance(scheme, dict):
            selector = f"deltadocs-{index}"
            entry["scheme"] = selector
        entries.append({"scheme": selector, "family": SCHEMES[schemes["dark"]]["family"], "modes": modes,
                        "diagrams": entry_diagrams, "code": code,
                        "adapted": {mode: colors["adapted"] for mode, colors in resolved.items()}})
        if tints:
            entries[-1]["tints"] = tints
    if entries:
        extra = project.setdefault("extra", {}).setdefault("deltadocs", {})
        extra["palette_entries"] = entries
        extra["palette_modes"] = entries[0]["modes"]
        extra["palette_names"] = list(NAMED_COLORS)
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
    if isinstance(theme, dict) and theme.get("name", "deltadocs") == "deltadocs":
        palette = theme.get("palette", {})
        entries = palette if isinstance(palette, list) else [palette]
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            scheme = entry.get("scheme", "gruvbox")
            if isinstance(scheme, str) and scheme not in PALETTES:
                continue
            for key in ("scheme", "primary", "accent", "background", "text", "text_accent", "code", "diagram",
                        "colored_bg_tint", "colored_fg_tint", "diagram_colored_bg_tint", "diagram_colored_fg_tint"):
                if key in entry:
                    entry[key] = color_modes(entry[key], f"theme.palette.{key}")
    groups = {}
    if isinstance(theme, dict):
        if isinstance(theme.get("palette"), dict):
            groups["theme.palette"] = theme.pop("palette")
        groups.update({f"theme.{name}": theme.pop(name) for name in ("style", "diagrams", "admonitions") if name in theme})
    for name in ("markdown_extensions", "plugins"):
        if isinstance(project.get(name), dict):
            groups[name] = project.pop(name)
    sections = {key: project.pop(key) for key in ("repo", "nav", "theme", "footer", "extra", "validation", "plugins", "markdown_extensions") if key in project}
    for short in ("name", "url", "author", "description"):
        if f"site_{short}" in project:
            project[short] = project.pop(f"site_{short}")
    # Root values must precede tables or TOML attaches them to the last table.
    root_values = {key: value for key, value in sections.items() if not isinstance(value, dict)}
    result = tomli_w.dumps(root_values) + "\n" if root_values else ""
    result += tomli_w.dumps({"project": project})
    for section in ("repo", "nav", "theme", "footer", "extra", "validation", "plugins", "markdown_extensions"):
        if section in sections and section not in root_values:
            result += "\n" + tomli_w.dumps({section: sections[section]})
        for name, entries in groups.items():
            if name.split(".", 1)[0] != section:
                continue
            result += f"\n[{name}]\n"
            for key, value in entries.items():
                encoded_key = tomli_w.dumps({key: 0}).partition(" = ")[0]
                result += f"{encoded_key} = {_inline_value(value)}\n"
    return result


def commented_options(content):
    """Place examples for missing options beside their matching TOML table."""
    configured = tomllib.loads(content)
    default_values = tomllib.loads(serialize(defaults()))
    palette = configured.get("theme", {}).get("palette", {})
    palette_defaults = {}
    if isinstance(palette, dict):
        schemes = color_modes(palette.get("scheme", "gruvbox"), "theme.palette.scheme")
        if all(scheme in SCHEMES for scheme in schemes.values()):
            resolved = {mode: resolve_scheme(scheme)[mode] for mode, scheme in schemes.items()}
            for key in ("primary", "accent", "background", "text"):
                palette_defaults[key] = {}
                for mode, colors in resolved.items():
                    value = colors[key]
                    palette_defaults[key][mode] = next(
                        (name for name, color in colors["variables"].items() if color == value), value,
                    )
            palette_defaults["text_accent"] = {"dark": "light-4", "light": "dark-4"}
            palette_defaults["code"] = {"dark": "inherit", "light": "inherit"}
    reference = files("deltadocs").joinpath("resources/options.toml").read_text()
    parts = re.split(r"^# \[([\w.]+)\]\n", reference, flags=re.MULTILINE)
    for section, examples in zip(parts[1::2], parts[2::2]):
        present = configured
        section_defaults = default_values
        for key in section.split("."):
            section_defaults = section_defaults.get(key, {}) if isinstance(section_defaults, dict) else {}
            if not isinstance(present, dict):
                break
            present = present.get(key, {})
        if not isinstance(present, dict):
            continue
        missing = []
        for example in re.split(r'(?=^# (?:[\w-]+|"[^"]+")\s*=)', examples, flags=re.MULTILINE):
            if not example.strip():
                continue
            encoded_key = re.match(r'^# ([\w-]+|"[^"]+")\s*=', example)[1]
            key = encoded_key
            key = tomllib.loads(f'{key} = 0').popitem()[0]
            if key not in present:
                values = palette_defaults if section == "theme.palette" and key in palette_defaults else section_defaults
                if isinstance(values, dict) and key in values:
                    example = f"# {encoded_key} = {_inline_value(values[key])}"
                missing.append(example.strip())
        examples = "\n".join(missing)
        if not examples:
            continue
        header = f"[{section}]"
        lines = content.splitlines(keepends=True)
        start = next((index for index, line in enumerate(lines) if line.strip() == header), None)
        if start is None:
            order = ("project", "repo", "nav", "theme", "footer", "extra", "validation", "plugins", "markdown_extensions")
            rank = order.index(section.split(".", 1)[0])
            end = len(lines)
            for index, line in enumerate(lines):
                match = re.match(r"^(?:# )?\[([\w.]+)\]", line)
                if match and match[1].split(".", 1)[0] in order:
                    if order.index(match[1].split(".", 1)[0]) > rank:
                        end = index
                        break
            lines.insert(end, f"\n# {header}\n" + examples.strip() + "\n\n")
            content = "".join(lines)
            continue
        end = next((index for index in range(start + 1, len(lines)) if lines[index].startswith(("[", "# ["))), len(lines))
        lines.insert(end, "\n" + examples.strip() + "\n\n")
        content = "".join(lines)
    return content


def generate(mode, settings):
    config = merge(defaults(), settings)
    if mode == "basic":
        project = config["project"]
        theme = project["theme"]
        config = {"project": {
            **{key: project[key] for key in ("site_name", "site_url", "site_author", "site_description") if project.get(key)},
            "repo": project["repo"],
            "theme": {
                **{key: theme[key] for key in ("name", "palette", "font", "mode", "switchable", "surface_mode", "icon_set")},
                **{key: theme[key] for key in ("icon", "style") if key in theme},
            },
        }}
    else:
        resolve_fonts(config)
    output = serialize(config)
    if mode == "full":
        output = commented_options(output)
    return output
