"""Configure, export, build, and preview DeltaDocs sites."""
import argparse
from importlib.resources import as_file, files
import os
from pathlib import Path
import shutil
import shlex
import sys
import tempfile
from urllib.parse import urlsplit

from .config import FONTS, PALETTES, generate
from .icons import ICON_SETS
from .schemes import registry, swatches as scheme_swatches
from .color_picker import ColorQuestion


def ask(question):
    answer = question.unsafe_ask()
    if answer is None:
        raise KeyboardInterrupt
    return answer


def confirm(message):
    import questionary
    return sys.stdin.isatty() and ask(questionary.confirm(message, default=False))


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            stream.write(content)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)
    print(f"Wrote {path}")


def workflow():
    return files("deltadocs").joinpath("resources/deltadocs.yml").read_text()


def mode_prompt():
    import questionary
    return ask(questionary.select(
        "Config file mode",
        choices=[
            questionary.Choice("Basic — writes common settings and setup choices; inherits other defaults", value="basic"),
            questionary.Choice("Full — writes defaults explicitly and adds commented optional examples", value="full"),
        ],
        default="basic",
    ))


def setup():
    import questionary as q
    if not sys.stdin.isatty():
        raise ValueError("setup requires an interactive terminal")
    from .setup_config import discover, prefill, setup_content, starter_path
    source, existing, ignored = discover()
    current = prefill(existing)
    if source:
        print(f"Using {source}; existing settings will be preserved in either mode.")
        if ignored:
            print("Other configs left untouched: " + ", ".join(str(path) for path in ignored))
    theme = current.get("theme", {})
    if isinstance(theme, str):
        theme = {"name": theme}
    def step(number, title, section):
        print(f"\nStep {number}/6 · {title} [{section}]")

    step(1, "Project", "project")
    mode = mode_prompt()
    name = ask(q.text("Project name", default=str(current.get("site_name", "DeltaDocs")), validate=lambda value: bool(value.strip()) or "Enter a project name"))
    def valid_url(value):
        try:
            parsed = urlsplit(value)
            return not value or (parsed.scheme in ("http", "https") and bool(parsed.hostname)) or "Enter an absolute HTTP/HTTPS URL"
        except ValueError:
            return "Enter an absolute HTTP/HTTPS URL"
    url = ask(q.text("Site URL (optional)", default=str(current.get("site_url") or ""), validate=valid_url))
    author = ask(q.text("Author (optional)", default=str(current.get("site_author") or "")))
    description = ask(q.text("Description (optional)", default=str(current.get("site_description") or "")))
    step(2, "Repository", "repo")
    repo = dict(current.get("repo", {}))
    repo["name"] = ask(q.text("Repository name (optional)", default=str(repo.get("name", ""))))
    repo["url"] = ask(q.text("Repository URL (optional)", default=str(repo.get("url", "")), validate=valid_url))
    repo["position"] = ask(q.select("Repository position", choices=["header", "footer"], default=repo.get("position", "header")))
    step(3, "Theme", "theme")
    surface_mode = ask(q.select("Theme mode", choices=["translucent", "opaque"], default=theme.get("mode", "translucent")))
    icon_set = ask(q.select("Icon set", choices=list(ICON_SETS), default=theme.get("icon_set", "lucide")))
    step(4, "Palette", "theme.palette")
    configured_palette = theme.get("palette", {})
    keep_palettes = "Keep existing palette list"
    keep_mode_palette = isinstance(configured_palette, dict) and any(isinstance(configured_palette.get(key), dict) for key in ("primary", "accent", "diagram"))
    if isinstance(configured_palette, list) or keep_mode_palette:
        palette = ask(q.select("Palette", choices=[keep_palettes, *PALETTES], default=keep_palettes))
    else:
        configured_scheme = configured_palette.get("scheme", "gruvbox")
        palette = ask(q.select("Palette", choices=list(dict.fromkeys([configured_scheme, *PALETTES])), default=configured_scheme))
    if palette == keep_palettes:
        palette_settings = configured_palette
    else:
        old_palette = configured_palette if isinstance(configured_palette, dict) else {}
        old_palette = {key: value for key, value in old_palette.items() if key != "variant"}
        same_scheme = palette == old_palette.get("scheme", "gruvbox")
        family = registry().get(palette, registry()["gruvbox"])
        swatches = scheme_swatches(palette) if palette in PALETTES else None
        primary_default = old_palette.get("primary", family["primary"]) if same_scheme else family["primary"]
        accent_default = old_palette.get("accent", family["accent"]) if same_scheme else family["accent"]
        if isinstance(primary_default, dict):
            primary_default = primary_default["dark"]
        if isinstance(accent_default, dict):
            accent_default = accent_default["dark"]
        primary = ask(ColorQuestion("Primary color", choices=list(dict.fromkeys([primary_default, *PALETTES.get(palette, PALETTES["gruvbox"])])), default=primary_default, colors=swatches))
        accent = ask(ColorQuestion("Accent color", choices=list(dict.fromkeys([accent_default, *PALETTES.get(palette, PALETTES["gruvbox"])])), default=accent_default, colors=swatches))
        palette_settings = {**(old_palette if same_scheme else {}), "scheme": palette, "primary": primary, "accent": accent}
    if isinstance(palette_settings, dict) and not (keep_mode_palette and palette == keep_palettes):
        diagram_colors = PALETTES.get(palette_settings.get("scheme"), PALETTES["gruvbox"])
        configured_diagram = palette_settings.get("diagram", "inherit")
        diagram_default = ["inherit"]
        custom_default = ""
        if isinstance(configured_diagram, list):
            custom_default = ", ".join(configured_diagram)
            diagram_default = configured_diagram if configured_diagram and all(color in diagram_colors for color in configured_diagram) else ["custom"]
        def valid_colors(value):
            from .config import resolve_diagram_palette
            try:
                colors = [color.strip() for color in value.split(",") if color.strip()]
                resolve_diagram_palette({"project": {"theme": {"name": "deltadocs", "palette": {"diagram": colors}}}})
                return True
            except ValueError as error:
                return str(error)
        diagram = ask(ColorQuestion("Diagram colors", choices=[*diagram_colors, "inherit", "custom"], default=diagram_default, multiple=True, colors=scheme_swatches(palette_settings.get("scheme", "gruvbox")) if palette_settings.get("scheme", "gruvbox") in PALETTES else None))
        if isinstance(diagram, str):
            diagram = [diagram]
        if "custom" in diagram:
            custom = ask(q.text("Custom diagram colors (comma-separated names or hex)", default=custom_default, validate=valid_colors))
            palette_settings["diagram"] = [color.strip() for color in custom.split(",") if color.strip()]
        else:
            palette_settings["diagram"] = "inherit" if "inherit" in diagram else diagram
        palette_settings["diagram_mode"] = ask(q.select("Diagram palette mode", choices=[
            q.Choice("Palette — selected colors first, then remaining palette colors", value="palette"),
            q.Choice("Strict — use only the selected colors", value="strict"),
            q.Choice("Shades — selected colors plus lighter and darker variants", value="shades"),
        ], default=palette_settings.get("diagram_mode", "palette")))
    else:
        print("Keeping diagram colors in the existing palette list.")
    step(5, "Fonts", "theme.font")
    configured_fonts = theme.get("font", {})
    keep_fonts_disabled = configured_fonts is False and ask(q.confirm("Keep theme fonts disabled?", default=True))
    fonts = []
    if not keep_fonts_disabled:
        for role, key in (("Text", "text"), ("Code", "code"), ("Diagram", "diagram")):
            default_font = configured_fonts.get(key, "JetBrains Mono") if isinstance(configured_fonts, dict) else "JetBrains Mono"
            font = ask(q.select(f"{role} font", choices=list(dict.fromkeys([default_font, *FONTS, "Custom Google Font"])), default=default_font))
            if font == "Custom Google Font":
                font = ask(q.text("Google Font family", default=default_font, validate=lambda value: bool(value.strip()) or "Enter a font family")).strip()
            fonts.append(font)
    step(6, "Workflow and save", "workflow")
    copy_workflow = ask(q.confirm("Install GitHub Pages workflow?", default=True))
    settings = {"project": {
        "site_name": name.strip(), "site_url": url, "site_author": author, "site_description": description,
        "repo": repo,
        "theme": {"palette": palette_settings, "font": False if keep_fonts_disabled else {"text": fonts[0], "code": fonts[1], "diagram": fonts[2]}, "mode": surface_mode, "icon_set": icon_set},
    }}
    content = setup_content(mode, existing, settings)
    print(f"\n{mode.capitalize()} configuration → deltadocs.toml")
    config_path = Path("deltadocs.toml")
    index = starter_path(existing)
    workflow_path = Path(".github/workflows/deltadocs.yml")
    print(f"{index}: {'preserve' if index.exists() else 'create'}")
    if copy_workflow:
        print(f"Workflow → {workflow_path}")
    if config_path.exists() and not confirm("Replace existing deltadocs.toml?"):
        print("Preserved deltadocs.toml; setup cancelled.")
        return
    workflow_allowed = copy_workflow and (not workflow_path.exists() or confirm(f"Replace {workflow_path}?"))
    if not ask(q.confirm("Write these files?", default=True)):
        return
    write(config_path, content)
    if not index.exists():
        write(index, f"# {name}\n\n{description}\n\nEdit this page to start your documentation.\n")
    else:
        print(f"Preserved {index}")
    if workflow_allowed:
        write(workflow_path, workflow())
    elif copy_workflow:
        print(f"Preserved {workflow_path}")
    print("\nPreview: uv run deltadocs serve\nBuild: uv run deltadocs build --strict")
    if workflow_allowed:
        print("Commit pyproject.toml and uv.lock; select GitHub Actions as your GitHub Pages source.")


def main():
    arguments = sys.argv[1:]
    if arguments and arguments[0] in ("build", "serve"):
        from .runtime import run
        run(arguments[0], arguments[1:])
        return
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("setup", help="Configure a documentation site interactively")
    commands.add_parser("build", help="Build with DeltaDocs defaults")
    commands.add_parser("serve", help="Preview with DeltaDocs defaults")
    migration = commands.add_parser("migrate", help="Migrate Zensical TOML to DeltaDocs format")
    migration.add_argument("source", type=Path)
    migration.add_argument("-o", "--output", type=Path)
    exports = commands.add_parser("export", help="Export packaged resources").add_subparsers(dest="resource", required=True)
    exports.add_parser("theme").add_argument("directory", type=Path)
    exports.add_parser("workflow")
    exports.add_parser("config").add_argument("mode", nargs="?", choices=("basic", "full"))
    args = parser.parse_args(arguments)
    try:
        if args.command == "setup":
            setup()
        elif args.command == "migrate":
            from .converter import convert_file
            destination = args.output or args.source.with_name("deltadocs.toml")
            content = convert_file(args.source, destination)
            if destination.exists() and not confirm(f"Replace existing {destination}?"):
                raise ValueError(f"preserved existing {destination}")
            write(destination, content)
            print(f"Source preserved. Build with: uv run deltadocs build --config-file {shlex.quote(str(destination))}")
            print("Conversion preserves the source theme and disables DeltaDocs defaults. Set defaults = true under [project] to opt in.")
        elif args.resource == "theme":
            args.directory.mkdir()
            try:
                with as_file(files("deltadocs").joinpath("overrides")) as source:
                    shutil.copytree(source, args.directory, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            except OSError:
                shutil.rmtree(args.directory)
                raise
            print(f"Exported theme to {args.directory}")
        elif args.resource == "workflow":
            path = Path(".github/workflows/deltadocs.yml")
            if path.exists():
                raise FileExistsError(f"{path} already exists")
            write(path, workflow())
            print("Commit pyproject.toml and uv.lock; select GitHub Actions as your GitHub Pages source.")
        else:
            if args.mode is None and not sys.stdin.isatty():
                raise ValueError("specify basic or full when running without an interactive terminal")
            mode = args.mode or mode_prompt()
            path = Path("deltadocs.toml")
            if path.exists() and not confirm("Replace existing deltadocs.toml?"):
                raise ValueError("preserved existing deltadocs.toml")
            write(path, generate(mode, {}))
    except (OSError, ValueError) as error:
        parser.exit(1, f"deltadocs: {error}\n")
    except (KeyboardInterrupt, EOFError):
        parser.exit(130, "\nCancelled.\n")
