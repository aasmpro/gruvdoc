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
from .color_picker import ColorQuestion, SchemeQuestion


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


def finish_setup(content, name, description, existing, *, replace_config=False, copy_workflow=False, agents=None):
    """Apply the same setup operations after interactive or scripted choices."""
    from .setup_config import starter_path
    from .skills import safe_path
    root = Path.cwd().resolve()
    config_path = safe_path(root, "deltadocs.toml")
    index = safe_path(root, starter_path(existing).as_posix())
    workflow_path = safe_path(root, ".github/workflows/deltadocs.yml")
    if config_path.is_symlink() or index.is_symlink() or workflow_path.is_symlink():
        raise ValueError("Setup destinations must not be symbolic links")
    if not config_path.exists() or replace_config:
        write(config_path, content)
    else:
        print("Preserved deltadocs.toml")
    if not index.exists():
        write(index, f"# {name}\n\n{description}\n\nEdit this page to start your documentation.\n")
    else:
        print(f"Preserved {index}")
    if copy_workflow:
        write(workflow_path, workflow())
    if agents is not None:
        from .skills import install
        try:
            for item in install(agents=agents):
                print(f"Skill: {item['path']} ({item['state']})")
        except (OSError, ValueError) as error:
            print(f"Documentation setup completed; optional skill installation failed: {error}", file=sys.stderr)
    print("\nPreview: uv run deltadocs serve\nBuild: uv run deltadocs build --strict")
    if copy_workflow:
        print("Commit pyproject.toml and uv.lock; select GitHub Actions as your GitHub Pages source.")


def setup(non_interactive=False, *, skill=None, agents=None, mode="basic", name=None, site_url=None, install_workflow=False):
    import questionary as q
    if not non_interactive and not sys.stdin.isatty():
        raise ValueError("setup requires an interactive terminal; use --non-interactive for automation")
    from .setup_config import discover, prefill, setup_content, starter_path
    source, existing, ignored = discover()
    current = prefill(existing)
    from .skills import AGENTS, detect_agents, selected_agents
    if agents is not None:
        agents = selected_agents([agent.strip() for agent in agents])
    if non_interactive:
        answers = {"project": {}}
        if name is not None:
            if not name.strip():
                raise ValueError("Project name must not be empty")
            answers["project"]["site_name"] = name.strip()
        if site_url is not None:
            parsed = urlsplit(site_url)
            if site_url and (parsed.scheme not in ("http", "https") or not parsed.hostname):
                raise ValueError("Site URL must be an absolute HTTP/HTTPS URL")
            answers["project"]["site_url"] = site_url
        if source and source.name == "deltadocs.toml" and any(current.get(key) != value for key, value in answers["project"].items()):
            raise ValueError("Existing deltadocs.toml preserved; edit it directly to change settings")
        content = setup_content(mode, existing, answers)
        project = {**current, **answers["project"]}
        workflow_path = Path(".github/workflows/deltadocs.yml")
        finish_setup(content, project.get("site_name", "DeltaDocs"), project.get("site_description", ""), existing,
                     copy_workflow=install_workflow and not workflow_path.exists(),
                     agents=(agents or detect_agents() or ["codex"]) if skill is not False else None)
        return
    if source:
        print(f"Using {source}; existing settings will be preserved in either mode.")
        if ignored:
            print("Other configs left untouched: " + ", ".join(str(path) for path in ignored))
    theme = current.get("theme", {})
    if isinstance(theme, str):
        theme = {"name": theme}
    def step(number, title, section):
        print(f"\nStep {number}/7 · {title} [{section}]")

    step(1, "Project", "project")
    print("Choices stay in memory until you review and confirm the final write.")
    mode = mode_prompt()
    print("Project name appears in the site title. Site URL is the published HTTP/HTTPS address; leave it blank if unknown.")
    name = ask(q.text("Project name", default=str(current.get("site_name", "DeltaDocs")), validate=lambda value: bool(value.strip()) or "Enter a project name"))
    def valid_url(value):
        try:
            parsed = urlsplit(value)
            return not value or (parsed.scheme in ("http", "https") and bool(parsed.hostname)) or "Enter an absolute HTTP/HTTPS URL"
        except ValueError:
            return "Enter an absolute HTTP/HTTPS URL"
    url = ask(q.text("Site URL (optional)", default=str(current.get("site_url") or ""), validate=valid_url))
    print("Author and description provide optional site metadata; leave them blank to omit them.")
    author = ask(q.text("Author (optional)", default=str(current.get("site_author") or "")))
    description = ask(q.text("Description (optional)", default=str(current.get("site_description") or "")))
    step(2, "Repository", "repo")
    print("Repository name labels the source link; Repository URL sets its destination. Leave the URL blank to omit the link.")
    print("Repository position places that link in the header or footer.")
    repo = dict(current.get("repo", {}))
    repo["name"] = ask(q.text("Repository name (optional)", default=str(repo.get("name", ""))))
    repo["url"] = ask(q.text("Repository URL (optional)", default=str(repo.get("url", "")), validate=valid_url))
    repo["position"] = ask(q.select("Repository position", choices=["header", "footer"], default=repo.get("position", "header")))
    step(3, "Theme", "theme")
    print("Display mode: auto follows the visitor’s system preference; dark or light sets the initial appearance.")
    display_mode = ask(q.select("Default display mode", choices=["auto", "dark", "light"], default=theme.get("mode", "auto")))
    print("Display mode switching adds a control so visitors can change between dark and light.")
    switchable = ask(q.confirm("Allow display mode switching?", default=theme.get("switchable", True)))
    print("Surface mode: translucent lets the background show through theme surfaces; opaque blends them with the page background.")
    surface_mode = ask(q.select("Surface mode", choices=["translucent", "opaque"], default=theme.get("surface_mode", "translucent")))
    print("Icon set chooses the site’s default interface icons; individual icon overrides are preserved.")
    icon_set = ask(q.select("Icon set", choices=list(ICON_SETS), default=theme.get("icon_set", "lucide")))
    step(4, "Palette", "theme.palette")
    print("Palette sets the site’s dark and light colors. Use arrow keys to browse schemes and Enter to choose.")
    configured_palette = theme.get("palette", {})
    keep_palettes = "Keep existing palette list"
    keep_mode_palette = isinstance(configured_palette, dict) and any(isinstance(configured_palette.get(key), dict) for key in ("scheme", "primary", "accent", "diagram"))
    if isinstance(configured_palette, list) or keep_mode_palette:
        palette = ask(SchemeQuestion("Palette", choices=[keep_palettes, *PALETTES], default=keep_palettes))
    else:
        configured_scheme = configured_palette.get("scheme", "gruvbox")
        palette = ask(SchemeQuestion("Palette", choices=list(dict.fromkeys([configured_scheme, *PALETTES])), default=configured_scheme))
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
        print("Primary colors theme surfaces; accent colors highlight links and interactive elements.")
        print("Use arrow keys to browse color swatches and Enter to choose.")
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
        print("Diagram colors apply to Mermaid diagrams. Space toggles colors; Enter confirms their order.")
        print("inherit uses primary/accent colors; custom accepts comma-separated color names or hex values.")
        print("Selecting inherit or custom clears individual color selections.")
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
    print("Text font styles page text; code font styles code blocks; diagram font styles Mermaid labels.")
    print("Choose a preset or enter a Google Font family. The default privacy plugin downloads fonts to serve locally.")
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
    step(6, "AI integration", "skill")
    print("The bundled skill helps coding agents configure, write, and review DeltaDocs projects offline.")
    print("Installation adds project-local skill files for the selected agents; it needs no network or Node.js.")
    enabled = skill if skill is not None else ask(q.confirm("Install the official DeltaDocs skill?", default=True))
    if enabled and agents is None:
        detected = detect_agents() or ["codex"]
        agents = ask(q.checkbox("AI coding agents", choices=[q.Choice(agent, checked=agent in detected) for agent in AGENTS]))
        if not agents:
            enabled = False
    step(7, "Workflow and save", "workflow")
    print("Adds .github/workflows/deltadocs.yml to build and publish through GitHub Actions when triggered.")
    print("Setup does not deploy or change GitHub settings; existing workflow replacement requires confirmation.")
    copy_workflow = ask(q.confirm("Install GitHub Pages workflow?", default=True))
    settings = {"project": {
        "site_name": name.strip(), "site_url": url, "site_author": author, "site_description": description,
        "repo": repo,
        "theme": {"palette": palette_settings, "font": False if keep_fonts_disabled else {"text": fonts[0], "code": fonts[1], "diagram": fonts[2]}, "mode": display_mode, "switchable": switchable, "surface_mode": surface_mode, "icon_set": icon_set},
    }}
    content = setup_content(mode, existing, settings)
    print("\nReview setup")
    print(f"Project: {name.strip()}")
    print(f"Site URL: {url or '(not set)'}")
    print(f"Repository: {repo['url'] or '(not set)'}")
    print(f"Theme: {theme.get('name', 'deltadocs')} · {display_mode} · {surface_mode} · {icon_set}")
    if palette == keep_palettes:
        print("Palette: keep existing configuration")
    else:
        print(f"Palette: {palette} · primary {primary} · accent {accent}")
    print("Fonts: " + ("disabled" if keep_fonts_disabled else ", ".join(fonts)))
    print(f"{mode.capitalize()} configuration → deltadocs.toml")
    config_path = Path("deltadocs.toml")
    index = starter_path(existing)
    workflow_path = Path(".github/workflows/deltadocs.yml")
    print(f"{index}: {'preserve' if index.exists() else 'create'}")
    if copy_workflow:
        print(f"Workflow → {workflow_path}")
    if enabled:
        from .skills import SHARED
        print("Skill → " + ", ".join(dict.fromkeys([SHARED, *(AGENTS[agent] for agent in agents)])))
    if config_path.exists() and not confirm("Replace existing deltadocs.toml?"):
        print("Preserved deltadocs.toml; setup cancelled.")
        return
    workflow_allowed = copy_workflow and (not workflow_path.exists() or confirm(f"Replace {workflow_path}?"))
    if copy_workflow and not workflow_allowed:
        print(f"Preserved {workflow_path}")
    print("Preview shows the exact deltadocs.toml before saving. The final confirmation writes the listed files.")
    print("A starter homepage is created only if missing; existing pages are preserved.")
    if ask(q.confirm("Preview generated configuration?", default=False)):
        print("\n--- deltadocs.toml ---")
        print(content.rstrip())
        print("--- end configuration ---\n")
    if not ask(q.confirm("Write these files?", default=True)):
        print("Setup cancelled; no files written.")
        return
    finish_setup(content, name, description, existing, replace_config=True,
                 copy_workflow=workflow_allowed, agents=agents if enabled else None)



def main():
    arguments = sys.argv[1:]
    if arguments and arguments[0] in ("build", "serve"):
        from .runtime import run
        run(arguments[0], arguments[1:])
        return
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    from importlib.metadata import version
    parser.add_argument("--version", action="version", version=f"DeltaDocs {version('deltadocs')}")
    wizard = commands.add_parser("setup", help="Configure a documentation site")
    wizard.add_argument("--non-interactive", action="store_true", help="Use defaults; preserve existing config and pages; never prompt")
    integration = wizard.add_mutually_exclusive_group()
    integration.add_argument("--skill", action="store_true", dest="skill", default=None, help="Install the bundled skill (default)")
    integration.add_argument("--no-skill", action="store_false", dest="skill", help="Skip optional skill installation")
    wizard.add_argument("--agents", help="Comma-separated agents; defaults to detected project agents or codex")
    wizard.add_argument("--mode", choices=("basic", "full"), default="basic", help="Non-interactive config mode")
    wizard.add_argument("--name", help="Non-interactive project name for a new config")
    wizard.add_argument("--site-url", help="Non-interactive published URL for a new config")
    wizard.add_argument("--workflow", action="store_true", help="Create a missing Pages workflow in non-interactive setup")
    from .skills import AGENTS
    skills = commands.add_parser("skill", help="Manage the bundled project-local Agent Skill").add_subparsers(dest="action", required=True)
    for action in ("install", "update", "status", "remove"):
        command = skills.add_parser(action)
        selection = command.add_mutually_exclusive_group()
        selection.add_argument("--agent", action="append", choices=list(AGENTS), help="Select agent; repeat for multiple agents")
        selection.add_argument("--all", action="store_true", help="Select every supported agent")
        command.add_argument("--directory", type=Path, default=Path("."), help="Project root (default: current directory)")
        command.add_argument("--json", action="store_true", help="Print structured status or planned changes")
        if action != "status":
            command.add_argument("--dry-run", action="store_true", help="Inspect without filesystem changes")
            command.add_argument("--force", action="store_true", help="Replace/remove modified managed files; preserve unmanaged files")
        if action in ("install", "update"):
            command.add_argument("--copy", action="store_true", help="Copy agent aliases instead of relative links")
    commands.add_parser("build", help="Build with DeltaDocs defaults")
    commands.add_parser("serve", help="Preview with DeltaDocs defaults")
    migration = commands.add_parser("migrate", help="Migrate Zensical TOML to DeltaDocs format")
    migration.add_argument("source", type=Path)
    migration.add_argument("-o", "--output", type=Path)
    exports = commands.add_parser("export", help="Export packaged resources").add_subparsers(dest="resource", required=True)
    exports.add_parser("theme").add_argument("directory", type=Path)
    exports.add_parser("workflow")
    exports.add_parser("skill", help="Export the complete skill to a new directory").add_argument("directory", type=Path)
    exports.add_parser("config").add_argument("mode", nargs="?", choices=("basic", "full"))
    args = parser.parse_args(arguments)
    try:
        if args.command == "setup":
            if not args.non_interactive and (args.name is not None or args.site_url is not None or args.workflow or args.mode != "basic"):
                raise ValueError("--name, --site-url, --workflow and --mode require --non-interactive")
            if args.skill is False and args.agents:
                raise ValueError("--agents cannot be combined with --no-skill")
            setup(args.non_interactive, skill=args.skill,
                  agents=args.agents.split(",") if args.agents else None, mode=args.mode,
                  name=args.name, site_url=args.site_url, install_workflow=args.workflow)
        elif args.command == "skill":
            import json
            from . import skills
            selected = list(skills.AGENTS) if args.all else args.agent
            options = {} if args.action == "status" else {"force": args.force, "dry_run": args.dry_run}
            if args.action in ("install", "update"):
                options["copy"] = args.copy
            result = getattr(skills, args.action)(args.directory, selected, **options)
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                for item in result:
                    print(f"{item['path']}: {item['state']}")
        elif args.command == "migrate":
            from .converter import convert_file
            destination = args.output or args.source.with_name("deltadocs.toml")
            content = convert_file(args.source, destination)
            if destination.exists() and not confirm(f"Replace existing {destination}?"):
                raise ValueError(f"preserved existing {destination}")
            write(destination, content)
            print(f"Source preserved. Build with: uv run deltadocs build --config-file {shlex.quote(str(destination))}")
            print("Conversion preserves the source theme and disables DeltaDocs defaults. Set defaults = true under [project] to opt in.")
        elif args.resource == "skill":
            from .skills import export
            print(f"Exported skill to {export(args.directory)}")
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
