import json
import subprocess
import sys
import unittest
from pathlib import Path
from policy import violations

ROOT = Path(__file__).resolve().parent

class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.safe = json.loads((ROOT / "secure.json").read_text())

    def test_secure(self):
        self.assertEqual(violations(self.safe), [])

    def test_unsafe(self):
        self.assertEqual(len(violations(json.loads((ROOT / "unsafe.json").read_text()))), 5)

    def test_missing_controls(self):
        for key in self.safe:
            with self.subTest(key=key):
                self.assertEqual(len(violations({k:v for k,v in self.safe.items() if k != key})), 1)

    def test_wrong_boolean_type(self):
        self.assertTrue(violations(dict(self.safe, allowBlobPublicAccess=0)))

    def test_invalid_shape(self):
        self.assertTrue(violations([]))

    def test_cli(self):
        for name, expected in [("secure.json", 0), ("unsafe.json", 1), ("missing.json", 2)]:
            with self.subTest(name=name):
                result = subprocess.run([sys.executable, str(ROOT / "policy.py"), str(ROOT / name)], capture_output=True)
                self.assertEqual(result.returncode, expected)

if __name__ == "__main__":
    unittest.main()
