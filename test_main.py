import unittest, json
from pathlib import Path
from main import run


class Checks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("sample.json").read_text(encoding="utf8"))

    def test_demo(self):
        result = run(self.data)
        self.assertTrue(result)
        json.dumps(result, allow_nan=False)

    def test_cross_role(self):
        top = run(self.data)["review"][0]
        self.assertEqual((top["user"], top["grant"]), ("buyer7", "payments"))

    def test_rank(self):
        self.data["rank"] = 0
        self.assertRaises(ValueError, run, self.data)
