import json
import unittest
from pathlib import Path
from gate import check

class GateTests(unittest.TestCase):
    def fixture(self, name):
        return json.loads(Path(__file__).with_name(name).read_text())

    def test_safe(self):
        self.assertEqual(check(self.fixture("safe.json")), [])

    def test_unsafe(self):
        self.assertGreaterEqual(len(check(self.fixture("unsafe.json"))), 7)

    def test_wrong_kind(self):
        self.assertTrue(check({"kind": "Service"}))

    def test_second_container_checked(self):
        doc = self.fixture("safe.json")
        doc["spec"]["template"]["spec"]["containers"].append({"name": "sidecar"})
        self.assertTrue(any("sidecar" in e for e in check(doc)))

if __name__ == "__main__":
    unittest.main()
