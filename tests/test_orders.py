"""Synthetic order identifiers. One order can occur in multiple imports."""
import unittest
from src.orders import count


class ImportTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count([]), 0)

    def test_distinct(self):
        self.assertEqual(count(["A", "B", "C"]), 3)

    def test_repeated_import(self):
        self.assertEqual(count(["42", "8", "42"]), 2)

    def test_unicode(self):
        self.assertEqual(count(["caf\u00e9", "CAF\u00c9", "caf\u00e9"]), 2)

    def test_no_mutation(self):
        original = ["1", "3", "1"]
        count(original)
        self.assertEqual(original, ["1", "3", "1"])
