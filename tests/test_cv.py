"""Responsibility: Verify the institutional CV release and shared action contract.
Boundaries: No production content, deployment or analytical execution.
"""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from support import ROOT
from institutional import institutional_cv_paths, institutional_data
from presentation import environment


class CVTests(unittest.TestCase):
    def test_file_contract_in_both_release_states(self):
        data = institutional_data(ROOT)
        with TemporaryDirectory() as folder:
            root = Path(folder)
            paths = [root / name for name in data['cv']['files'].values()]
            for path in paths:
                path.parent.mkdir(parents=True, exist_ok=True)
            valid = b'%PDF-1.4\nfixture\n%%EOF\n'
            for ready in (False, True):
                data['cv']['ready'] = ready
                for path in paths:
                    path.write_bytes(valid)
                self.assertEqual(institutional_cv_paths(root, data), data['cv']['files'] if ready else {})
                for invalid in (None, b'invalid\n%%EOF', b'%PDF-1.4\nmissing EOF'):
                    if invalid is None:
                        paths[0].unlink()
                    else:
                        paths[0].write_bytes(invalid)
                    with self.subTest(ready=ready, invalid=invalid), self.assertRaises(ValueError):
                        institutional_cv_paths(root, data)
                    paths[0].write_bytes(valid)

    def test_pending_and_release(self):
        data = institutional_data(ROOT)
        with TemporaryDirectory() as folder:
            root = Path(folder)
            for path in data['cv']['files'].values():
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(b'%PDF-1.4\nCV_PLACEHOLDER\n%%EOF\n')
            data['cv']['ready'] = False
            self.assertEqual(institutional_cv_paths(root, data), {})
            data['cv']['ready'] = True
            with self.assertRaisesRegex(ValueError, 'Provisional CV'):
                institutional_cv_paths(root, data)
            for path in data['cv']['files'].values():
                (root / path).write_bytes(b'%PDF-1.4\nfixture\n%%EOF\n')
            self.assertEqual(institutional_cv_paths(root, data), data['cv']['files'])
            alternative = 'assets/cv/alternate_en.pdf'
            (root / alternative).write_bytes(b'%PDF-1.4\nfixture\n%%EOF\n')
            data['cv']['files']['en'] = alternative
            self.assertEqual(institutional_cv_paths(root, data)['en'], alternative)
            data['cv']['files']['en'] = data['cv']['files']['pt-BR']
            with self.assertRaisesRegex(ValueError, 'Duplicate CV paths'):
                institutional_cv_paths(root, data)
            data['cv']['files']['en'] = '../unsafe.pdf'
            with self.assertRaises(ValueError):
                institutional_cv_paths(root, data)

    def test_current_release(self):
        data = institutional_data(ROOT)
        self.assertIs(data['cv']['ready'], True)
        self.assertEqual(institutional_cv_paths(ROOT, data), {
            'en': 'assets/cv/eduardo_pereira_cv_en.pdf',
            'pt-BR': 'assets/cv/eduardo_pereira_cv_pt_br.pdf',
        })

    def test_action(self):
        env = environment()
        template = env.from_string("{% import 'components/web/buttons.html' as b %}{{ b.cv_action() }}")
        env.globals['cv_download'] = {}
        html = template.render()
        self.assertIn('data-ui-notice="shared.action.cv_pending"', html)
        self.assertNotIn('href=', html)
        env = environment()
        template = env.from_string("{% import 'components/web/buttons.html' as b %}{{ b.cv_action() }}")
        env.globals['cv_download'] = {'en':'../shared/assets/cv/eduardo_pereira_cv_en.pdf','pt-BR':'../shared/assets/cv/eduardo_pereira_cv_pt_br.pdf'}
        html = template.render()
        self.assertIn('href="../shared/assets/cv/eduardo_pereira_cv_en.pdf"', html)
        self.assertIn('data-ui-href-en="../shared/assets/cv/eduardo_pereira_cv_en.pdf"', html)
        self.assertIn('data-ui-href-pt-br="../shared/assets/cv/eduardo_pereira_cv_pt_br.pdf"', html)
        self.assertIn(' download>', html)
        self.assertNotIn('data-ui-notice', html)
