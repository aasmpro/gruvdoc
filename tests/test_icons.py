import tempfile
from pathlib import Path
from unittest.mock import patch
import tomllib
import unittest
from importlib.resources import files

from deltadocs.config import generate
from deltadocs.icons import CSS_ICONS, ICON_SETS
from deltadocs.runtime import prepare
from tests.icon_fixtures import cache_icons


class IconTests(unittest.TestCase):
    def setUp(self):
        for name, value in (('_next_request', 0.0), ('_REQUEST_INTERVAL', 0.0), ('time.sleep', lambda delay: None)):
            patcher = patch('deltadocs.icon_assets.' + name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_sets_resolve_to_supported_assets(self):
        root = files('zensical_ui').joinpath('templates/.icons')
        def paths(icons):
            for value in icons.values():
                if isinstance(value, dict):
                    yield from paths(value)
                else:
                    yield value
        for selected in ICON_SETS:
            with self.subTest(selected=selected):
                theme = prepare({'theme': {'icon_set': selected}})['theme']
                self.assertNotIn('icon_set', theme)
                for path in paths(theme['icon']):
                    self.assertTrue(path.startswith(selected + '/'), path)
                    self.assertTrue(any(base.joinpath(path + '.svg').is_file() for base in
                                        (root, files('deltadocs').joinpath('overrides/.icons'))), path)
                self.assertEqual(theme['admonitions']['note']['icon'], theme['icon']['admonition']['note'])
                self.assertEqual(theme['admonitions']['idea']['icon'], theme['icon']['admonition']['idea'])

    def test_default_and_overrides(self):
        self.assertEqual(prepare({})['theme']['icon']['menu'], 'lucide/menu')
        theme = prepare({'theme': {
            'icon_set': 'material',
            'icon': {'search': 'lucide/search', 'admonition': {'note': 'octicons/pencil-24'}},
            'admonitions': {'idea': {'icon': 'lucide/heart'}},
        }})['theme']
        self.assertEqual(theme['icon']['menu'], 'material/menu')
        self.assertEqual(theme['icon']['search'], 'lucide/search')
        self.assertEqual(theme['admonitions']['note']['icon'], 'octicons/pencil-24')
        self.assertEqual(theme['admonitions']['idea']['icon'], 'lucide/heart')

    def test_validation(self):
        for value in ('unknown', '', None, [], {}, True):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'theme.icon_set'):
                prepare({'theme': {'icon_set': value}})
        with self.assertRaisesRegex(ValueError, 'theme.icon must be a table'):
            prepare({'theme': {'icon': 'lucide'}})

    def test_without_defaults_and_nested_layout(self):
        result = prepare({'project': {'defaults': False, 'theme': {'icon_set': 'octicons'}}})
        self.assertEqual(result['theme']['icon']['search'], 'octicons/search-24')
        self.assertNotIn('icon', prepare({'project': {'defaults': False, 'theme': {}}})['theme'])

    def test_exports_preserve_selection(self):
        for mode in ('basic', 'full'):
            result = tomllib.loads(generate(mode, {'project': {'theme': {
                'icon_set': 'fontawesome', 'icon': {'search': 'lucide/search'},
            }}}))
            self.assertEqual(result['theme']['icon_set'], 'fontawesome')
            self.assertEqual(result['theme']['icon']['search'], 'lucide/search')

    def test_css_controls_render_selected_assets(self):
        from jinja2 import Environment, FileSystemLoader
        from urllib.parse import unquote

        root = files('deltadocs').joinpath('overrides')
        engine = files('zensical_ui').joinpath('templates')
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        cache = Path(temporary.name) / '.icons'
        cache_icons(cache)
        env = Environment(loader=FileSystemLoader([str(root), str(engine), temporary.name]))
        for selected in ICON_SETS:
            with self.subTest(selected=selected):
                project = prepare({'theme': {'icon_set': selected}})
                rendered = unquote(env.get_template('partials/icon-set.html').render(config=project))
                for name, role in CSS_ICONS.items():
                    variable = '--md-' + (name if '-icon--' in name else name + '-icon')
                    self.assertIn(variable + ': url(', rendered)
                    icon = project['theme']['icon']
                    for part in role.split('.'):
                        icon = icon[part]
                    asset = root.joinpath('.icons', icon + '.svg')
                    if not asset.is_file():
                        asset = engine.joinpath('.icons', icon + '.svg')
                    svg = asset.read_text().strip()
                    self.assertIn(svg, rendered)
                self.assertNotIn('lucide', rendered if selected != 'lucide' else '')

    def test_on_demand_shortcodes_and_custom_icons(self):
        from io import BytesIO
        from deltadocs.icons import twemoji

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'custom').mkdir()
            (root / 'custom/heart.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
            options = {'custom_icons': [temporary], 'icon_cache': str(root / 'cache')}
            with patch('deltadocs.icon_assets.urlopen', side_effect=lambda *a, **k: BytesIO(b'<svg xmlns="http://www.w3.org/2000/svg"/>')) as fetch:
                index = twemoji(options, None)['emoji']
                fetch.assert_not_called()
                for name in (':tabler-heart:', ':hugeicons-heart-add:', ':phosphor-heart:', ':remix-heart-line:'):
                    self.assertTrue(Path(index.get(name)['path']).is_file())
                self.assertEqual(fetch.call_count, 4)
                self.assertTrue(index.get(':custom-heart:'))
                self.assertTrue(index.get(':lucide-heart:'))
                self.assertIsNone(index.get(':not-a-real-emoji:'))
                self.assertEqual(fetch.call_count, 4)
            self.assertEqual(options['custom_icons'], [temporary])
            self.assertEqual(len(list((root / 'cache').rglob('*.svg'))), 4)

    def test_content_only_downloads_rendered_icons(self):
        from io import BytesIO
        import markdown
        from deltadocs.icons import twemoji
        from zensical.extensions.emoji import to_svg

        with tempfile.TemporaryDirectory() as temporary:
            with patch('deltadocs.icon_assets.urlopen', side_effect=lambda *a, **k: BytesIO(b'<svg xmlns="http://www.w3.org/2000/svg"/>')) as fetch:
                md = markdown.Markdown(extensions=['pymdownx.emoji', 'pymdownx.superfences'], extension_configs={
                    'pymdownx.emoji': {'emoji_index': twemoji, 'emoji_generator': to_svg, 'options': {'icon_cache': temporary}},
                })
                html = md.convert(':tabler-heart: :tabler-heart: `:tabler-star:`\n\n```\n:remix-heart-line:\n```')
                self.assertIn('<svg', html)
                self.assertEqual(fetch.call_count, 1)
                self.assertEqual([p.relative_to(temporary).as_posix() for p in Path(temporary).rglob('*.svg')], ['tabler/heart.svg'])
                # A fresh Markdown instance still reuses the on-disk cache offline.
                fetch.side_effect = OSError('offline')
                md.reset()
                self.assertIn('<svg', md.convert(':tabler-heart:'))
                self.assertEqual(fetch.call_count, 1)

    def test_download_errors_do_not_poison_cache(self):
        from io import BytesIO
        from deltadocs.icon_assets import ensure_icon

        with tempfile.TemporaryDirectory() as temporary:
            for response in (b'not svg', b'<html/>'):
                with patch('deltadocs.icon_assets.urlopen', return_value=BytesIO(response)):
                    with self.assertRaisesRegex(ValueError, 'Invalid SVG'):
                        ensure_icon('tabler/heart', temporary)
            with patch('deltadocs.icon_assets.urlopen', side_effect=OSError('offline')):
                with self.assertRaisesRegex(ValueError, 'first use'):
                    ensure_icon('tabler/heart', temporary)
            self.assertEqual(list(Path(temporary).rglob('*')), [])
            for path in ('tabler/../heart', 'tabler/heart?query', 'unknown/heart'):
                with self.assertRaisesRegex(ValueError, 'Invalid downloadable icon'):
                    ensure_icon(path, temporary)

    def test_cache_survives_fresh_index_and_local_overrides_win(self):
        from io import BytesIO
        from deltadocs.icons import twemoji

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            options = {'icon_cache': str(root / 'cache')}
            with patch('deltadocs.icon_assets.urlopen', return_value=BytesIO(b'<svg xmlns="http://www.w3.org/2000/svg"/>')):
                first = twemoji(options, None)['emoji'].get(':tabler-heart:')
            with patch('deltadocs.icon_assets.urlopen', side_effect=OSError('offline')) as fetch:
                second = twemoji(options, None)['emoji'].get(':tabler-heart:')
                self.assertEqual(first, second)
                custom = root / 'custom/tabler'
                custom.mkdir(parents=True)
                (custom / 'heart.svg').write_text('<svg/>')
                options['custom_icons'] = [str(root / 'custom')]
                local = twemoji(options, None)['emoji'].get(':tabler-heart:')
                self.assertEqual(local['path'], str(custom / 'heart.svg'))
                fetch.assert_not_called()

    def test_rate_limit_retry_after_and_cached_reuse(self):
        from io import BytesIO
        from urllib.error import HTTPError
        from deltadocs.icon_assets import ensure_icon

        clock = [100.0]
        def sleep(delay):
            clock[0] += delay
        with tempfile.TemporaryDirectory() as temporary:
            error = HTTPError('url', 429, 'Too Many Requests', {'Retry-After': '3'}, None)
            with patch('deltadocs.icon_assets.time.monotonic', side_effect=lambda: clock[0]), patch('deltadocs.icon_assets.time.sleep', side_effect=sleep) as wait, patch('deltadocs.icon_assets.urlopen', side_effect=[error, BytesIO(b'<svg xmlns="http://www.w3.org/2000/svg"/>')]) as fetch:
                path = ensure_icon('remix/close-line', temporary)
                self.assertTrue(path.is_file())
                self.assertEqual(fetch.call_count, 2)
                wait.assert_called_once_with(3.0)
                ensure_icon('remix/close-line', temporary)
                self.assertEqual(fetch.call_count, 2)
                self.assertEqual(wait.call_count, 1)

    def test_retry_after_date_and_backoff(self):
        from urllib.error import HTTPError
        from deltadocs.icon_assets import _retry_delay

        error = HTTPError('url', 429, 'Too Many Requests', {'Retry-After': 'Tue, 08 Dec 2026 12:00:10 GMT'}, None)
        from datetime import datetime, timezone
        now = datetime(2026, 12, 8, 12, 0, tzinfo=timezone.utc).timestamp()
        with patch('deltadocs.icon_assets.time.time', return_value=now):
            self.assertEqual(_retry_delay(error, 0), 10)
        error.close()
        for header in ({}, {'Retry-After': 'invalid'}):
            error = HTTPError('url', 429, 'Too Many Requests', header, None)
            self.assertEqual(_retry_delay(error, 2), 4)
            error.close()

    def test_rate_limit_exhaustion_and_non_retryable_errors(self):
        from urllib.error import HTTPError
        from deltadocs.icon_assets import ensure_icon

        with tempfile.TemporaryDirectory() as temporary:
            for code, headers, expected_calls, message in (
                (429, {}, 5, 'rate limit'),
                (429, {'Retry-After': '120'}, 1, 'Retry-After: 120'),
                (404, {}, 1, '404'),
            ):
                with self.subTest(code=code, headers=headers):
                    with patch('deltadocs.icon_assets._next_request', 0.0), patch('deltadocs.icon_assets.urlopen', side_effect=HTTPError('url', code, 'error', headers, None)) as fetch:
                        with self.assertRaisesRegex(ValueError, message):
                            ensure_icon('remix/close-line', temporary)
                        self.assertEqual(fetch.call_count, expected_calls)
                        self.assertEqual(list(Path(temporary).rglob('*')), [])

    def test_requests_share_pacing_and_duplicate_downloads_are_avoided(self):
        from concurrent.futures import ThreadPoolExecutor
        from io import BytesIO
        from deltadocs.icon_assets import ensure_icon

        clock = [100.0]
        def sleep(delay):
            clock[0] += delay
        with tempfile.TemporaryDirectory() as temporary:
            with patch('deltadocs.icon_assets._REQUEST_INTERVAL', 0.25), patch('deltadocs.icon_assets.time.monotonic', side_effect=lambda: clock[0]), patch('deltadocs.icon_assets.time.sleep', side_effect=sleep) as wait, patch('deltadocs.icon_assets.urlopen', side_effect=lambda *a, **k: BytesIO(b'<svg xmlns="http://www.w3.org/2000/svg"/>')) as fetch:
                with ThreadPoolExecutor(max_workers=4) as executor:
                    list(executor.map(lambda name: ensure_icon(name, temporary), ['remix/close-line'] * 4))
                self.assertEqual(fetch.call_count, 1)
                ensure_icon('tabler/heart', temporary)
                self.assertEqual(fetch.call_count, 2)
                wait.assert_called_once_with(0.25)

    def test_long_provider_cooldown_is_shared_without_more_requests(self):
        from urllib.error import HTTPError
        from deltadocs.icon_assets import ensure_icon

        with tempfile.TemporaryDirectory() as temporary:
            with patch('deltadocs.icon_assets.urlopen', side_effect=HTTPError('url', 429, 'rate limit', {'Retry-After': '120'}, None)) as fetch:
                with self.assertRaisesRegex(ValueError, 'Retry-After: 120'):
                    ensure_icon('remix/close-line', temporary)
                with self.assertRaisesRegex(ValueError, 'cooling down'):
                    ensure_icon('remix/heart-line', temporary)
                self.assertEqual(fetch.call_count, 1)

    def test_temporary_server_failure_retries_then_succeeds(self):
        from io import BytesIO
        from urllib.error import HTTPError
        from deltadocs.icon_assets import ensure_icon

        with tempfile.TemporaryDirectory() as temporary:
            with patch('deltadocs.icon_assets.urlopen', side_effect=[HTTPError('url', 503, 'unavailable', {}, None), BytesIO(b'<svg xmlns="http://www.w3.org/2000/svg"/>')]) as fetch:
                self.assertTrue(ensure_icon('remix/close-line', temporary).is_file())
                self.assertEqual(fetch.call_count, 2)

    def test_interface_icons_are_packaged_and_need_no_cache(self):
        import json
        from deltadocs.icon_assets import configure_icons
        from deltadocs.icons import ROLES, twemoji

        bundled = files('deltadocs').joinpath('overrides/.icons')
        manifest = json.loads(bundled.joinpath('sources.json').read_text())
        with tempfile.TemporaryDirectory() as temporary, patch('deltadocs.icon_assets.urlopen', side_effect=AssertionError('unexpected network request')):
            for selected in manifest:
                project = prepare({'theme': {'icon_set': selected}})
                project['theme_dirs'] = [str(files('deltadocs').joinpath('overrides'))]
                configure_icons(project, Path(temporary) / 'deltadocs.toml')
                index = twemoji({'icon_cache': temporary}, None)['emoji']
                names = {names[ICON_SETS.index(selected)] for names in ROLES.values()}
                actual = {path.name[:-4] for path in bundled.joinpath(selected).iterdir() if path.name.endswith('.svg')}
                self.assertEqual(actual, names)
                self.assertEqual(set(manifest[selected]['icons']), names)
                for name in names:
                    icon = index.get(f':{selected}-{name}:')
                    self.assertTrue(Path(icon['path']).is_file())
            self.assertEqual(list(Path(temporary).rglob('*.svg')), [])

    def test_legacy_engine_index_gains_bundled_icons(self):
        from deltadocs.icon_assets import configure_icons
        from deltadocs.icons import twemoji
        from zensical.extensions.emoji import twemoji as upstream_twemoji

        custom = lambda options, md: {}
        for original in (upstream_twemoji, 'zensical.extensions.emoji.twemoji', twemoji, custom):
            with self.subTest(original=original), tempfile.TemporaryDirectory() as temporary:
                config = {'theme_dirs': [], 'mdx_configs': {'pymdownx.emoji': {
                    'emoji_index': original, 'options': {'custom_icons': ['my-icons']},
                }}}
                configure_icons(config, Path(temporary) / 'deltadocs.toml')
                emoji = config['mdx_configs']['pymdownx.emoji']
                self.assertIs(emoji['emoji_index'], custom if original is custom else twemoji)
                self.assertEqual(emoji['options']['custom_icons'], ['my-icons'])
                if original is not custom:
                    index = emoji['emoji_index'](emoji['options'], None)['emoji']
                    for shortcode in (':tabler-star:', ':hugeicons-sun-01:', ':phosphor-star:', ':remix-close-line:'):
                        self.assertTrue(index.get(shortcode), shortcode)
