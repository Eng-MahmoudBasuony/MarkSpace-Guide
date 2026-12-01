from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest
from update_store_version import extract_version, update_file

PREFIX = '<title>MarkSpace</title><link href="hchbjfgdblmjefgmemealomnbmpnleoa">'
class StoreVersionTests(unittest.TestCase):
    def test_published_listing(self):
        self.assertEqual(extract_version(PREFIX + '<div class="label">Version</div><div class="value">0.29.2</div>'), '0.29.2')
    def test_whitespace_and_four_parts(self):
        self.assertEqual(extract_version(PREFIX + '<div> Version </div>\n<div> 1.2.3.4 </div>'), '1.2.3.4')
    def test_missing_or_ambiguous_metadata_is_not_guessed(self):
        for html in [PREFIX + 'Version 0.30.0', PREFIX + '<div>Version</div><div>0.30.0</div><div>Version</div><div>0.29.2</div>', '<title>Other extension</title><div>Version</div><div>1.2.3</div>']:
            with self.assertRaises(ValueError): extract_version(html)
    def test_invalid_version(self):
        with self.assertRaises(ValueError): extract_version(PREFIX + '<div>Version</div><div>999999.0.0</div>')
    def test_unchanged_version_does_not_create_repeat_commits(self):
        with TemporaryDirectory() as directory:
            file = Path(directory) / 'release.json'
            self.assertTrue(update_file('0.29.2', file, '2026-12-01T00:00:00Z'))
            before = file.read_bytes()
            self.assertFalse(update_file('0.29.2', file, '2026-12-01T01:00:00Z'))
            self.assertEqual(before, file.read_bytes())
            self.assertTrue(update_file('0.30.0', file, '2026-12-02T00:00:00Z'))
            self.assertEqual(json.loads(file.read_text())['version'], '0.30.0')

if __name__ == '__main__': unittest.main()
