import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from wiki_health_summary import MAX_BODY_BYTES, summarize

RUN = 'https://github.com/owner/repo/actions/runs/123'
REPORT = '**120** English pages: ✅ 100 complete · 🟡 15 draft · 🔴 5 stub\n**8** pages have no explicit review date\n3 entries on 2 page(s).\n'
LYCHEE = '| 🔍 Total | 420 |\n| ❌ Errors | 2 |\n'


class HealthSummary(unittest.TestCase):
    def test_normal(self):
        body = summarize(REPORT, LYCHEE, '2', RUN)
        for expected in ('120 (100 complete, 15 draft, 5 stub)', 'unknown: 8', '3 on 2', 'Total: 420', 'Errors: 2', RUN):
            self.assertIn(expected, body)
        self.assertIn('reported success', summarize(REPORT, '', '0', RUN))

    def test_large_unicode_files_unchanged(self):
        detail = '- [繁體中文資料連結](https://example.com/原始連結)\n' * 6000
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            files = {'report.md': REPORT + detail, 'lychee.md': LYCHEE + detail}
            for name, value in files.items():
                (root / name).write_text(value, encoding='utf-8')
            env = dict(os.environ, GITHUB_SERVER_URL='https://github.com', GITHUB_REPOSITORY='owner/repo', GITHUB_RUN_ID='123', LYCHEE_EXIT_CODE='2')
            subprocess.run([sys.executable, str(Path(__file__).with_name('wiki_health_summary.py').resolve())], cwd=root, env=env, check=True)
            body = (root / 'body.md').read_bytes()
            self.assertLessEqual(len(body), MAX_BODY_BYTES)
            self.assertNotIn('原始連結'.encode(), body)
            self.assertIn(RUN.encode(), body)
            for name, value in files.items():
                self.assertGreater(len(value), 65536)
                self.assertEqual((root / name).read_bytes(), value.encode())

    def test_missing_counts(self):
        body = summarize('', '', '', RUN)
        self.assertIn('counts unavailable', body)
        self.assertIn('status unavailable', body)


if __name__ == '__main__':
    unittest.main()
