"""Responsibility: Verify canonical runtime resource selection and single-copy output.
Boundaries: No source mutation, visual review, project artifact publication or network requests.
"""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from resources import resource_paths, _copy_selected_resources, shell_images
from presentation import ROOT, DEPENDENCIES


class ResourceTests(unittest.TestCase):
    def test_dependency_category_mismatch(self):
        from copy import deepcopy
        cases = [(None, 'styles', 'scripts/theme.js'), (None, 'head_scripts', 'styles/foundations.css'),
                 (None, 'defer_scripts', 'styles/foundations.css')]
        cases += [(name, category, wrong) for name in ('landing', 'legal')
                  for category, wrong in (('styles', 'scripts/theme.js'), ('defer_scripts', 'styles/foundations.css'))]
        for conditional, category, wrong in cases:
            ui = deepcopy(DEPENDENCIES)
            group = ui if conditional is None else ui['conditional'][conditional]
            # A nonexisting wrong-category name ensures the category guard, not duplicate detection, fails first.
            group[category] = [wrong.replace('.', '_wrong.')]
            with self.subTest(conditional=conditional, category=category), self.assertRaisesRegex(ValueError, 'Unexpected dependency'):
                resource_paths(ui_data=ui, landing=conditional is not None)

    def test_manifest_and_notices(self):
        paths = resource_paths()
        self.assertEqual(paths, sorted(set(paths)))
        for name in DEPENDENCIES['styles'] + DEPENDENCIES['head_scripts'] + DEPENDENCIES['defer_scripts']:
            self.assertIn(name, paths)
        self.assertIn('LICENSE.md', paths)
        fonts = {
            'assets/fonts/IBMPlexMono-Regular.ttf',
            'assets/fonts/Inter-Italic.ttf',
            'assets/fonts/Inter.ttf',
            'assets/fonts/Manrope.ttf',
            'assets/fonts/SourceSerif4.ttf',
        }
        self.assertEqual({p for p in paths if p.startswith('assets/fonts/')}, fonts)
        self.assertEqual({p.relative_to(ROOT).as_posix() for p in (ROOT / 'assets/fonts').iterdir()}, fonts)
        notices = (ROOT / 'LICENSE.md').read_text(encoding='utf-8')
        for notice in (
            'Copyright 2014 The Source Serif 4 Project Authors',
            'Copyright © 2017 IBM Corp. with Reserved Font Name "Plex"',
        ):
            self.assertIn(notice, notices)
        self.assertNotIn('LICENSE.pt-BR.md', paths)
        for name in ('assets/vendor/lottie/LICENSE.md', 'assets/vendor/plotly/LICENSE', 'LICENSE-BRAND.md', 'LICENSE-CODE.txt', 'LICENSE-CONTENT.md', 'THIRD-PARTY-NOTICES.md', 'docs/LICENSE-SCIENTIFIC-COLOUR-MAPS.txt'):
            self.assertNotIn(name, paths)
        self.assertFalse(any(p.startswith(('tools/', 'tests/', 'components/', 'config/')) for p in paths))
        self.assertFalse(any('/originals/' in p for p in paths))

    def test_badges_are_explicit_resources(self):
        badge = 'assets/badges/technologies/python.svg'
        self.assertNotIn(badge, resource_paths())
        license_badge = 'assets/badges/licenses/mit.svg'
        self.assertNotIn(license_badge, resource_paths())
        self.assertIn(license_badge, resource_paths(report_badges=[license_badge]))
        self.assertNotIn(badge, resource_paths(landing=True))
        for name in (
            'contributions/issues_open.svg',
            'contributions/prs_welcome.svg',
            'security/codeql_enabled.svg',
            'security/dependabot_enabled.svg',
            'security/private_reporting_enabled.svg',
        ):
            path = 'assets/badges/' + name
            self.assertNotIn(path, resource_paths())
            with self.subTest(institutional=path), self.assertRaises(ValueError):
                resource_paths(report_badges=[path])
        for retired in (badge, 'assets/badges/status/passed_en.svg', 'assets/badges/monochrome/technologies/python.svg'):
            with self.subTest(retired=retired), self.assertRaises(ValueError):
                resource_paths(report_badges=[retired])

    def test_institutional_media_provenance(self):
        from hashlib import sha256
        from institutional import institutional_data, institutional_media_paths
        from validation import read_json
        data = institutional_data(ROOT)
        paths = institutional_media_paths(ROOT, data)
        entries = read_json(ROOT / 'assets/media_provenance.json')['assets']
        from resources import open_graph_paths
        brand = read_json(ROOT / 'config/brand.json')
        config = brand['open_graph']
        social = open_graph_paths(ROOT, brand, [
            config['landing_image'], config['default_image'],
            *config['project_images'].values()
        ])
        self.assertEqual(set(paths) | set(social), set(entries))
        self.assertFalse(set(paths) & set(social))
        self.assertTrue(set(social).issubset(resource_paths(open_graph=social)))
        self.assertFalse(set(social) & set(resource_paths()))
        self.assertEqual(len(paths), 8)
        self.assertFalse(any(p.startswith('assets/logos/academic/') for p in entries))
        self.assertFalse(any((ROOT / 'assets/logos/academic').glob('*.png')))
        for name in paths:
            self.assertEqual(sha256((ROOT / name).read_bytes()).hexdigest(), entries[name]['sha256'])
            if name.startswith('assets/images/'):
                self.assertTrue(name.endswith('.webp'))
        self.assertFalse(any(p.startswith('assets/linkedin_profile/') for p in resource_paths(landing=True)))

    def test_media_rejects_missing_entries_and_changed_bytes(self):
        import json
        from shutil import copyfile
        from institutional import institutional_data, institutional_media_paths
        from resources import open_graph_paths
        from validation import read_json

        data = institutional_data(ROOT)
        brand = read_json(ROOT / 'config/brand.json')
        og = brand['open_graph']['landing_image']
        manifest = 'assets/media_provenance.json'
        cases = (
            (data['media']['portrait'], data['media'].values(),
             lambda root: institutional_media_paths(root, data)),
            (og, [og], lambda root: open_graph_paths(root, brand, [og])),
        )
        for name, files, validate in cases:
            with self.subTest(name=name), TemporaryDirectory() as folder:
                root = Path(folder)
                for path in files:
                    (root / path).parent.mkdir(parents=True, exist_ok=True)
                    copyfile(ROOT / path, root / path)
                entries = read_json(ROOT / manifest)
                del entries['assets'][name]
                (root / manifest).write_text(json.dumps(entries), encoding='utf-8')
                with self.assertRaisesRegex(ValueError, 'provenance mismatch'):
                    validate(root)
                copyfile(ROOT / manifest, root / manifest)
                raw = (root / name).read_bytes()
                # Keep the JPEG frame header and end marker intact.
                (root / name).write_bytes(raw[:-3] + bytes([raw[-3] ^ 1]) + raw[-2:])
                with self.assertRaisesRegex(ValueError, 'provenance mismatch'):
                    validate(root)

    def test_og_geometry_and_empty_selection(self):
        import json
        from hashlib import sha256
        from resources import open_graph_paths
        from validation import read_json

        brand = read_json(ROOT / 'config/brand.json')
        name = brand['open_graph']['landing_image']
        with TemporaryDirectory() as folder:
            root = Path(folder)
            self.assertEqual(open_graph_paths(root, brand, []), [])
            # Minimal frame header for the dimension reader, width 1199 and height 630.
            raw = bytes.fromhex('ffd8 ffc0 000b 08 0276 04af 01 011100 ffd9')
            (root / name).parent.mkdir(parents=True)
            (root / name).write_bytes(raw)
            entry = {'sha256': sha256(raw).hexdigest()}
            (root / 'assets/media_provenance.json').write_text(
                json.dumps({'assets': {name: entry}}), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, '1200 x 630'):
                open_graph_paths(root, brand, [name])

    def test_single_copy_and_byte_integrity(self):
        with TemporaryDirectory(prefix='ui-resource-test-', dir=Path.home() / 'Downloads') as folder:
            out = Path(folder)
            paths = resource_paths()
            published = _copy_selected_resources(out, ROOT, paths)
            actual = {p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file()}
            self.assertEqual(actual, published)
            for name in paths:
                self.assertEqual((ROOT / name).read_bytes(), (out / 'shared' / name).read_bytes())
            with self.assertRaises(FileExistsError):
                _copy_selected_resources(out, ROOT, paths)

    def test_symlink_destinations_rejected_before_any_copy(self):
        with TemporaryDirectory(prefix='ui-resource-test-', dir=Path.home() / 'Downloads') as folder:
            root = Path(folder)
            outside = root / 'outside'
            outside.mkdir()
            for mode in ('output', 'shared', 'nested', 'file'):
                with self.subTest(mode=mode):
                    out = root / mode
                    if mode == 'output':
                        out.symlink_to(outside, target_is_directory=True)
                    else:
                        out.mkdir()
                        shared = out / 'shared'
                        if mode == 'shared':
                            shared.symlink_to(outside, target_is_directory=True)
                        else:
                            shared.mkdir()
                            if mode == 'nested':
                                (shared / 'styles').symlink_to(outside, target_is_directory=True)
                            else:
                                (shared / 'styles').mkdir()
                                (shared / 'styles/foundations.css').symlink_to(outside / 'missing.css')
                    with self.assertRaises(ValueError):
                        _copy_selected_resources(out, ROOT, ['LICENSE.md', 'styles/foundations.css'])
                    self.assertFalse(list(outside.iterdir()))
                    self.assertFalse((out / 'shared/LICENSE.md').exists())

    def test_shell_images_are_canonical_resources(self):
        from validation import read_json
        asset = read_json(ROOT / 'config/brand.json')['asset_root']
        images = shell_images(asset)
        self.assertEqual(set(images), {'logo_src', 'favicon_src', 'webclip_src'})
        self.assertTrue(set(images.values()).issubset(resource_paths()))

    def test_selection_excludes_configuration_and_copy_rejects_duplicates(self):
        self.assertNotIn('config/brand.json', resource_paths())
        with TemporaryDirectory(prefix='ui-resource-test-', dir=Path.home() / 'Downloads') as folder:
            out = Path(folder)
            with self.assertRaisesRegex(ValueError, 'Duplicate canonical resource'):
                _copy_selected_resources(out, ROOT, ['LICENSE.md', 'LICENSE.md'])
            self.assertFalse(list(out.iterdir()))

    def test_standalone_selection_validates_supplied_institutional_media(self):
        from institutional import institutional_data
        data = institutional_data(ROOT)
        data['media']['portrait'] = 'config/brand.json'
        with self.assertRaisesRegex(ValueError, 'Unsafe institutional media'):
            resource_paths(landing=True, institutional=data)

    def test_missing_and_traversal(self):
        with TemporaryDirectory(prefix='ui-resource-test-', dir=Path.home() / 'Downloads') as folder:
            out = Path(folder)
            for path in ('../README.md', 'does-not-exist.js'):
                with self.subTest(path=path), self.assertRaises(ValueError):
                    _copy_selected_resources(out, ROOT, [path])
            self.assertFalse(list(out.rglob('*')))


if __name__ == '__main__':
    unittest.main()
