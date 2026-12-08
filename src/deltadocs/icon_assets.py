"""Download individual optional icons into a writable project cache."""
from email.utils import parsedate_to_datetime
from functools import cache
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from threading import Lock
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree

REMOTE_SETS = {"tabler": "tabler", "hugeicons": "hugeicons", "phosphor": "ph", "remix": "ri"}
ICON_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")

# Interface and Markdown downloads share the same limit and cooldown. A lock
# also prevents concurrent pages from downloading the same uncached icon twice.
_DOWNLOAD_LOCK = Lock()
_REQUEST_INTERVAL = 0.25
_MAX_ATTEMPTS = 5
_MAX_RETRY_DELAY = 60
_next_request = 0.0


def _retry_delay(error, attempt):
    value = error.headers.get('Retry-After') if error.headers else None
    if value:
        try:
            return max(0.0, float(value))
        except ValueError:
            try:
                return max(0.0, parsedate_to_datetime(value).timestamp() - time.time())
            except (TypeError, ValueError, OverflowError):
                pass
    return float(2 ** attempt)


def _download_svg(url):
    """Pace requests and retry temporary failures without bypassing cooldowns."""
    global _next_request
    for attempt in range(_MAX_ATTEMPTS):
        delay = _next_request - time.monotonic()
        if delay > _MAX_RETRY_DELAY:
            raise ValueError(
                f"Icon provider is cooling down; retry the build in {delay:.0f} seconds. "
                "Downloaded icons remain cached."
            )
        if delay > 0:
            time.sleep(delay)
        try:
            with urlopen(Request(url, headers={"User-Agent": "DeltaDocs/2.0 (icon cache)"}), timeout=20) as response:
                return response.read(1024 * 1024 + 1)
        except HTTPError as error:
            error.close()
            if error.code not in (429, 502, 503, 504):
                raise
            delay = _retry_delay(error, attempt)
            # Keep the cooldown even when retries are exhausted, so another
            # Markdown page cannot immediately hit the rate limit again.
            _next_request = time.monotonic() + max(_REQUEST_INTERVAL, delay)
            if attempt == _MAX_ATTEMPTS - 1 or delay > _MAX_RETRY_DELAY:
                raise
        except (URLError, TimeoutError, OSError):
            if attempt == _MAX_ATTEMPTS - 1:
                raise
            _next_request = time.monotonic() + 2 ** attempt
        finally:
            _next_request = max(_next_request, time.monotonic() + _REQUEST_INTERVAL)


def remote_icon(value):
    """Return the remote collection and name for a supported safe path."""
    if not isinstance(value, str):
        return None
    selected, separator, name = value.partition("/")
    if selected in REMOTE_SETS and separator and ICON_NAME.fullmatch(name):
        return selected, name
    return None


def ensure_icon(value, directory):
    """Fetch one SVG atomically; cached icons never require network access."""
    parts = remote_icon(value)
    if parts is None:
        raise ValueError(f"Invalid downloadable icon: {value!r}")
    selected, name = parts
    destination = Path(directory) / selected / f"{name}.svg"
    if destination.is_file():
        return destination
    with _DOWNLOAD_LOCK:
        if destination.is_file():
            return destination
        return _fetch_icon(value, directory, selected, name, destination)


def _fetch_icon(value, directory, selected, name, destination):
    url = f"https://api.iconify.design/{REMOTE_SETS[selected]}/{name}.svg"
    try:
        svg = _download_svg(url)
    except HTTPError as error:
        if error.code == 429:
            retry_after = error.headers.get('Retry-After') if error.headers else None
            wait = f" Retry-After: {retry_after}." if retry_after else " Try again shortly."
            raise ValueError(
                f"Icon provider rate limit reached while downloading {value!r}.{wait} "
                f"Downloaded icons are preserved in {directory}; rerun the build to resume."
            ) from error
        raise ValueError(f"Could not download icon {value!r}: {error}") from error
    except (URLError, TimeoutError, OSError) as error:
        raise ValueError(
            f"Could not download icon {value!r}: {error}. "
            f"An internet connection is needed on first use; cached SVGs in {directory} work offline."
        ) from error
    try:
        root = ElementTree.fromstring(svg)
        if root.tag != '{http://www.w3.org/2000/svg}svg' or len(svg) > 1024 * 1024:
            raise ValueError("response is not an SVG")
    except (ElementTree.ParseError, ValueError) as error:
        raise ValueError(f"Invalid SVG response for icon {value!r}") from error
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with NamedTemporaryFile(dir=destination.parent, suffix='.tmp', delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(svg)
        temporary.replace(destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return destination


@cache
def engine_icons():
    """Index packaged interface and engine SVGs without changing emoji data."""
    from importlib.resources import files
    from zensical_ui import get_theme_dir

    roots = [Path(str(files('deltadocs').joinpath('overrides/.icons'))), Path(get_theme_dir()) / '.icons']
    result = {}
    for root in roots:
        for path in root.rglob('*.svg'):
            name = ':' + path.relative_to(root).with_suffix('').as_posix().replace('/', '-') + ':'
            result.setdefault(name, {'name': name, 'path': str(path)})
    return result


class IconIndex(dict):
    """Resolve remote shortcodes only when the Markdown parser encounters one."""

    def __init__(self, base, directory):
        super().__init__(base)
        self.directory = directory

    def __missing__(self, key):
        if isinstance(key, str) and key.startswith(':') and key.endswith(':'):
            selected, separator, name = key[1:-1].partition('-')
            value = f'{selected}/{name}'
            if separator and remote_icon(value):
                icon = {'name': key, 'path': str(ensure_icon(value, self.directory))}
                self[key] = icon
                return icon
        raise KeyError(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default


def configure_icons(config, config_path):
    """Expose cached configured icons as a theme layer and Markdown assets."""
    directory = Path(config_path).resolve().parent / '.cache/deltadocs/icon-theme'
    icons = directory / '.icons'
    directory.mkdir(parents=True, exist_ok=True)
    theme_dirs = config['theme_dirs']

    def values(value):
        if isinstance(value, dict):
            for item in value.values():
                yield from values(item)
        elif isinstance(value, list):
            for item in value:
                yield from values(item)
        elif remote_icon(value):
            yield value

    # Respect local overrides before attempting a download.
    requested = set(values(config.get('theme', {}))) | set(values(config.get('extra', {})))
    missing = [value for value in sorted(requested) if not any(
        (Path(root) / '.icons' / f'{value}.svg').is_file() for root in theme_dirs
    )]
    for value in missing:
        ensure_icon(value, icons)
    # Appending preserves the precedence of the user's custom theme directories.
    theme_dirs.append(str(directory))
    emoji = config.get('mdx_configs', {}).get('pymdownx.emoji')
    if isinstance(emoji, dict):
        from zensical.extensions.emoji import twemoji as upstream_twemoji
        from .icons import twemoji

        # Older full exports explicitly selected the engine index. Extend that
        # known index too; preserve any unrelated custom index the user chose.
        if emoji.get('emoji_index') in (upstream_twemoji, 'zensical.extensions.emoji.twemoji'):
            emoji['emoji_index'] = twemoji
        options = emoji.setdefault('options', {})
        options['icon_cache'] = str(icons)
