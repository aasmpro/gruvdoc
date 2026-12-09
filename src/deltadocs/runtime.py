"""Adapter for the pinned Zensical configuration parser."""
from pathlib import Path
import tomllib

from .icons import resolve_icons
from .icon_assets import configure_icons
from .config import defaults, merge, resolve_fonts, resolve_diagram_palette, resolve_repo, normalize, resolve_nav, resolve_links, resolve_palette, resolve_style


def prepare(user):
    """Resolve the DeltaDocs layout without losing native engine settings."""
    user = normalize(user)
    inherit = user["project"].pop("defaults", True)
    if not isinstance(inherit, bool):
        raise ValueError("project.defaults must be true or false")
    effective = merge(defaults(), user) if inherit else user
    theme = effective["project"].get("theme")
    if isinstance(theme, str):
        effective["project"]["theme"] = {"name": theme}
    effective = resolve_style(resolve_icons(effective))
    effective = resolve_links(resolve_nav(resolve_repo(resolve_diagram_palette(resolve_palette(resolve_fonts(effective))))))
    project = effective["project"]
    theme = project.get("theme", {})
    if isinstance(theme, dict) and not isinstance(theme.get("switchable", True), bool):
        raise ValueError("theme.switchable must be true or false")
    if isinstance(theme, dict) and theme.get("mode", "auto") not in ("auto", "dark", "light"):
        raise ValueError("theme.mode must be auto, dark, or light")
    if isinstance(theme, dict) and theme.get("surface_mode", "translucent") not in ("translucent", "opaque"):
        raise ValueError("theme.surface_mode must be translucent or opaque")
    if isinstance(theme, dict) and theme.get("name") in ("deltadocs",):
        project.setdefault("extra", {}).setdefault("deltadocs", {})["switchable"] = theme.get("switchable", True)
        project.setdefault("extra", {}).setdefault("deltadocs", {})["mode"] = theme.get("mode", "auto")
        project.setdefault("extra", {}).setdefault("deltadocs", {})["surface_mode"] = theme.get("surface_mode", "translucent")
    if isinstance(theme, dict) and theme.get("diagrams"):
        project.setdefault("extra", {}).setdefault("deltadocs", {})["diagrams"] = theme["diagrams"]
    plugins = project.get("plugins", {})
    llmstxt = plugins.get("llmstxt") if isinstance(plugins, dict) else None
    if inherit and isinstance(llmstxt, dict) and not project.get("site_url") and "enabled" not in llmstxt:
        llmstxt["enabled"] = False
    return project


def run(command, arguments):
    import zensical.config as config
    from zensical.main import cli
    from click import ClickException

    arguments = list(arguments)
    explicit_config = any(arg in ("-f", "--config-file") or arg.startswith("--config-file=") or (arg.startswith("-f") and len(arg) > 2) for arg in arguments)
    if not explicit_config and Path("deltadocs.toml").is_file():
        arguments = ["--config-file", "deltadocs.toml", *arguments]

    original = config.parse_config

    def parse(path):
        if Path(path).suffix.lower() != ".toml":
            return original(path)
        with open(path, "rb") as stream:
            user = tomllib.load(stream)
        project = prepare(user)
        config._CONFIG = config._apply_defaults(project, path)
        configure_icons(config._CONFIG, path)
        return config._CONFIG

    config.parse_config = parse
    try:
        try:
            cli.main(args=[command, *arguments], prog_name="deltadocs", standalone_mode=False)
        except (RuntimeError, ValueError, OSError) as error:
            raise ClickException(str(error)) from error
    except ClickException as error:
        error.show()
        raise SystemExit(error.exit_code)
    finally:
        config.parse_config = original
