"""Unit tests for the CSV Data Quality Checker."""

import tempfile
import unittest
from pathlib import Path

from data_quality import inspect_csv


class DataQualityTests(unittest.TestCase):
    def check_csv(self, content):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.csv"
            path.write_text(content, encoding="utf-8")
            return inspect_csv(path)

    def test_duplicates_and_blanks(self):
        result = self.check_csv(
            "name,department,score\n"
            "Amira,Engineering,85\n"
            "Sam,Finance,\n"
            "Amira,Engineering,85\n"
        )
        self.assertEqual(result["valid_rows"], 3)
        self.assertEqual(result["duplicate_rows"], 1)
        self.assertEqual(result["columns"]["score"]["blank_values"], 1)
        self.assertEqual(result["columns"]["score"]["completeness_percent"], 66.7)

    def test_malformed_row(self):
        result = self.check_csv("name,score\nSam,90\nAlex\n")
        self.assertEqual(result["valid_rows"], 1)
        self.assertEqual(result["malformed_rows"], 1)

    def test_empty_csv(self):
        with self.assertRaises(ValueError):
            self.check_csv("")

    def test_no_data_rows(self):
        result = self.check_csv("name,score\n")
        self.assertEqual(result["valid_rows"], 0)
        self.assertEqual(result["columns"]["name"]["completeness_percent"], 100.0)


if __name__ == "__main__":
    unittest.main()
