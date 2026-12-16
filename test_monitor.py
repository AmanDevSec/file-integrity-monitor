import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from monitor import snapshot, compare

class MonitorTests(unittest.TestCase):
    def test_changes(self):
        with TemporaryDirectory() as d:
            p = Path(d)
            (p/'old').write_text('old')
            (p/'edit').write_text('before')
            before = snapshot(p)
            (p/'old').unlink()
            (p/'edit').write_text('after')
            (p/'new').write_text('new')
            self.assertEqual(compare(before,snapshot(p)), {'added':['new'],'removed':['old'],'modified':['edit']})
    def test_unchanged(self):
        self.assertEqual(compare({'a':'hash'},{'a':'hash'}), {'added':[], 'removed':[], 'modified':[]})
