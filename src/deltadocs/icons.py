"""Semantic interface mappings for packaged icon sets."""
from .config import merge

ICON_SETS = ("lucide", "material", "fontawesome", "octicons", "tabler", "hugeicons", "phosphor", "remix")
# Columns follow ICON_SETS. Font Awesome includes a style directory.
ROLES = {
    "chevron_right": ("chevron-right", "chevron-right", "solid/chevron-right", "chevron-right-24", "chevron-right", "arrow-right-01", "caret-right", "arrow-right-s-line"),
    "chevron_left": ("chevron-left", "chevron-left", "solid/chevron-left", "chevron-left-24", "chevron-left", "arrow-left-01", "caret-left", "arrow-left-s-line"),
    "return": ("corner-down-left", "keyboard-return", "solid/arrow-turn-down", "arrow-down-left-24", "corner-down-left", "arrow-turn-backward", "arrow-elbow-down-left", "corner-down-left-line"),
    "select": ("text-select", "select-all", "solid/i-cursor", "typography-24", "cursor-text", "text-selection", "text-aa", "text"),
    "check": ("check", "check", "solid/check", "check-24", "check", "tick-02", "check", "check-line"),
    "square": ("square", "checkbox-blank-outline", "regular/square", "square-24", "square", "square", "square", "checkbox-blank-line"),
    "checked": ("square-check", "checkbox-marked", "regular/square-check", "checkbox-24", "checkbox", "checkmark-square-02", "check-square", "checkbox-line"),
    "tag.default": ("tag", "tag", "solid/tag", "tag-24", "tag", "tag-01", "tag", "price-tag-line"),
    "pin": ("pin", "pin", "solid/thumbtack", "pin-24", "pin", "pin", "push-pin", "pushpin-line"),
    "sort": ("arrow-up-down", "sort", "solid/sort", "arrow-switch-24", "arrows-sort", "arrow-up-down", "arrows-down-up", "arrow-up-down-line"),
    "sort_up": ("arrow-up", "sort-ascending", "solid/sort-up", "arrow-up-24", "arrow-up", "arrow-up-02", "arrow-up", "sort-asc"),
    "sort_down": ("arrow-down", "sort-descending", "solid/sort-down", "arrow-down-24", "arrow-down", "arrow-down-02", "arrow-down", "sort-desc"),
    "source.updated": ("clock", "clock-edit-outline", "solid/clock", "clock-24", "clock", "clock-01", "clock", "time-line"),
    "source.created": ("calendar-plus", "clock-plus-outline", "solid/calendar-plus", "calendar-24", "calendar-plus", "calendar-add-01", "calendar-plus", "calendar-event-line"),
    "source.author": ("user", "account", "solid/user", "person-24", "user", "user", "user", "user-line"),
    "source.authors": ("users", "account-group", "solid/users", "people-24", "users", "user-group", "users", "group-line"),
    "source.github": ("git-branch", "github", "brands/github", "mark-github-24", "brand-github", "github", "github-logo", "github-line"),
    "source.gitlab": ("git-merge", "gitlab", "brands/gitlab", "code-square-24", "brand-gitlab", "gitlab", "gitlab-logo", "gitlab-line"),
    "source.forks": ("git-fork", "source-fork", "solid/code-fork", "repo-forked-24", "git-fork", "git-fork", "git-fork", "git-fork-line"),
    "source.stars": ("star", "star", "solid/star", "star-24", "star", "star", "star", "star-line"),
    "source.version": ("tag", "tag", "solid/tag", "tag-24", "tag", "tag-01", "tag", "price-tag-line"),
    "logo": ("book-open", "book-open-variant", "solid/book-open", "book-24", "book", "book-open-01", "book-open", "book-open-line"),
    "edit": ("pen", "pencil", "solid/pen", "pencil-24", "pencil", "pencil-edit-01", "pencil", "pencil-line"),
    "view": ("file-code-2", "file-eye-outline", "solid/file-code", "file-code-24", "file-code", "file-code", "file-code", "file-code-line"),
    "repo": ("git-branch", "source-branch", "solid/code-branch", "git-branch-24", "git-branch", "git-branch", "git-branch", "git-branch-line"),
    "menu": ("menu", "menu", "solid/bars", "three-bars-24", "menu", "menu-01", "list", "menu-line"),
    "search": ("search", "magnify", "solid/magnifying-glass", "search-24", "search", "search-01", "magnifying-glass", "search-line"),
    "close": ("x", "close", "solid/xmark", "x-24", "x", "cancel-01", "x", "close-line"),
    "top": ("circle-arrow-up", "arrow-up-circle", "solid/circle-arrow-up", "arrow-up-24", "circle-arrow-up", "arrow-up-02", "arrow-circle-up", "arrow-up-circle-line"),
    "previous": ("arrow-left", "arrow-left", "solid/arrow-left", "arrow-left-24", "arrow-left", "arrow-left-02", "arrow-left", "arrow-left-line"),
    "next": ("arrow-right", "arrow-right", "solid/arrow-right", "arrow-right-24", "arrow-right", "arrow-right-02", "arrow-right", "arrow-right-line"),
    "alternate": ("languages", "translate", "solid/language", "globe-24", "language", "language-circle", "translate", "translate-2"),
    "share": ("share-2", "share-variant", "solid/share-nodes", "share-24", "share", "share-08", "share-network", "share-line"),
    "copy": ("copy", "content-copy", "solid/copy", "copy-24", "copy", "copy-01", "copy", "file-copy-line"),
    "annotation": ("circle-plus", "plus-circle", "solid/circle-plus", "plus-circle-24", "circle-plus", "add-circle", "plus-circle", "add-circle-line"),
    "sun": ("sun", "weather-sunny", "solid/sun", "sun-24", "sun", "sun-01", "sun", "sun-line"),
    "moon": ("moon", "weather-night", "solid/moon", "moon-24", "moon", "moon-02", "moon", "moon-line"),
    "admonition.note": ("notebook-pen", "pencil", "solid/pen", "pencil-24", "notes", "note-edit", "notebook", "sticky-note-line"),
    "admonition.abstract": ("clipboard-list", "clipboard-text", "solid/clipboard-list", "paste-24", "clipboard-list", "clipboard", "clipboard-text", "clipboard-line"),
    "admonition.info": ("info", "information", "solid/circle-info", "info-24", "info-circle", "information-circle", "info", "information-line"),
    "admonition.tip": ("lightbulb", "lightbulb", "solid/lightbulb", "light-bulb-24", "bulb", "idea-01", "lightbulb", "lightbulb-line"),
    "admonition.success": ("circle-check", "check-circle", "solid/circle-check", "check-circle-24", "circle-check", "checkmark-circle-02", "check-circle", "checkbox-circle-line"),
    "admonition.question": ("circle-help", "help-circle", "solid/circle-question", "question-24", "help-circle", "help-circle", "question", "question-line"),
    "admonition.warning": ("triangle-alert", "alert", "solid/triangle-exclamation", "alert-24", "alert-triangle", "alert-02", "warning", "alert-line"),
    "admonition.failure": ("circle-x", "close-circle", "solid/circle-xmark", "x-circle-24", "circle-x", "cancel-circle", "x-circle", "close-circle-line"),
    "admonition.danger": ("zap", "lightning-bolt", "solid/bolt", "zap-24", "bolt", "flash", "lightning", "flashlight-line"),
    "admonition.bug": ("bug", "bug", "solid/bug", "bug-24", "bug", "bug-01", "bug", "bug-line"),
    "admonition.example": ("flask-conical", "flask", "solid/flask", "beaker-24", "flask", "test-tube-01", "flask", "flask-line"),
    "admonition.quote": ("quote", "format-quote-close", "solid/quote-right", "quote-24", "quote", "quote-down", "quotes", "double-quotes-r"),
    "admonition.idea": ("lightbulb", "lightbulb", "solid/lightbulb", "light-bulb-24", "bulb", "idea-01", "lightbulb", "lightbulb-line"),
    "blog.back": ("arrow-left", "arrow-left", "solid/arrow-left", "arrow-left-24", "arrow-left", "arrow-left-02", "arrow-left", "arrow-left-line"),
    "blog.date": ("calendar-days", "calendar", "solid/calendar-days", "calendar-24", "calendar", "calendar-03", "calendar", "calendar-line"),
    "blog.date_updated": ("calendar-clock", "calendar-clock", "solid/calendar-check", "calendar-24", "calendar-time", "calendar-03", "calendar-check", "calendar-check-line"),
    "blog.categories": ("library", "bookshelf", "solid/book", "book-24", "books", "library", "books", "book-shelf-line"),
    "blog.readtime": ("clock", "clock-outline", "solid/clock", "clock-24", "clock", "clock-01", "clock", "time-line"),
}


# CSS-rendered controls must use the same assets as template-rendered controls.
CSS_ICONS = {
    "clipboard": "copy", "code-copy": "copy", "code-select": "select",
    "details": "chevron_right", "footnotes": "return",
    "nav-icon--next": "chevron_right", "nav-icon--prev": "chevron_left",
    "path": "chevron_right", "post-pin": "pin", "search": "search",
    "source-forks": "source.forks", "source-repositories": "repo",
    "source-stars": "source.stars", "source-version": "source.version",
    "tabbed-icon--next": "chevron_right", "tabbed-icon--prev": "chevron_left",
    "tag": "tag.default", "tasklist": "square", "tasklist-icon--checked": "checked",
    "toc": "chevron_right", "typeset-preview": "view",
    "typeset-table-sort": "sort", "typeset-table-sort-icon--asc": "sort_up",
    "typeset-table-sort-icon--desc": "sort_down", "version": "chevron_right",
    "annotation": "annotation", "annotation-bg": "annotation",
}


def resolve_icons(config):
    """Expand icon_set before engine defaults, preserving explicit overrides."""
    theme = config["project"].get("theme")
    if not isinstance(theme, dict) or "icon_set" not in theme:
        return config
    selected = theme.pop("icon_set")
    if selected not in ICON_SETS:
        raise ValueError(f"theme.icon_set must be one of: {', '.join(ICON_SETS)}")
    overrides = theme.get("icon", {})
    if not isinstance(overrides, dict):
        raise ValueError("theme.icon must be a table")
    icons = {}
    column = ICON_SETS.index(selected)
    for role, names in ROLES.items():
        group, _, key = role.partition(".")
        target = icons.setdefault(group, {}) if key else icons
        target[key or group] = f"{selected}/{names[column]}"
    theme["icon"] = merge(icons, overrides)
    config["project"].setdefault("extra", {}).setdefault("deltadocs", {})["icons"] = theme["icon"]
    for name, options in theme.get("admonitions", {}).items():
        if isinstance(options, dict) and name in theme["icon"]["admonition"]:
            options.setdefault("icon", theme["icon"]["admonition"][name])
    return config


def twemoji(options, md):
    """Index local icons and lazily resolve content icons from optional sets."""
    from pathlib import Path
    from pymdownx import twemoji_db
    from .icon_assets import IconIndex, engine_icons

    directory = options.get("icon_cache", str(Path.cwd() / '.cache/deltadocs/icon-theme/.icons'))
    # The engine's index mutates twemoji_db.emoji when adding custom paths.
    # Keep each project's index independent, including across preview rebuilds.
    emojis = {key: value for key, value in twemoji_db.emoji.items() if 'unicode' in value}
    for root in options.get('custom_icons', []):
        root = Path(root)
        for path in root.rglob('*.svg'):
            name = ':' + path.relative_to(root).with_suffix('').as_posix().replace('/', '-') + ':'
            if name not in twemoji_db.aliases:
                emojis.setdefault(name, {'name': name, 'path': str(path)})
    for name, icon in engine_icons().items():
        emojis.setdefault(name, icon)
    return {"name": "twemoji", "aliases": dict(twemoji_db.aliases), "emoji": IconIndex(emojis, directory)}
