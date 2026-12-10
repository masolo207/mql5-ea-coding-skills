import tempfile
import unittest
from pathlib import Path
from scripts.compare_traces import compare


class TraceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.a = Path(self.temp.name) / "a.csv"
        self.b = Path(self.temp.name) / "b.csv"

    def run_pair(self, a, b, ignore=()):
        self.a.write_text(a, encoding="utf-8")
        self.b.write_text(b, encoding="utf-8")
        return compare(self.a, self.b, ["id"], ignore)

    def test_equal(self):
        self.assertTrue(self.run_pair("id,price\n1,2\n", "id,price\n1,2\n")["equal"])

    def test_changed(self):
        result = self.run_pair("id,price\n1,2\n", "id,price\n1,3\n")
        self.assertEqual(result["first_difference_in_input_order"]["fields"], {"price": ["2", "3"]})

    def test_missing(self):
        self.assertEqual(self.run_pair("id,p\n1,2\n", "id,p\n")["first_difference_in_input_order"]["kind"], "missing_right")

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            self.run_pair("id,p\n1,2\n1,3\n", "id,p\n")

    def test_order(self):
        result = self.run_pair("id,p\n1,2\n2,3\n", "id,p\n2,3\n1,2\n")
        self.assertFalse(result["equal"])
        self.assertFalse(result["order_equal"])

    def test_ignore(self):
        self.assertTrue(self.run_pair("id,ticket\n1,2\n", "id,ticket\n1,3\n", ["ticket"])["equal"])

    def test_schema(self):
        with self.assertRaises(ValueError):
            self.run_pair("id,p\n1,2\n", "id,q\n1,2\n")
