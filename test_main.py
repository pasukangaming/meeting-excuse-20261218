"""Tests for main.py: the excuse line and how it is written out."""

import os
import re
import tempfile
import unittest
from unittest import mock

import main


class LineRulesTest(unittest.TestCase):
    def test_line_is_within_char_cap(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 150)

    def test_line_is_within_word_cap(self):
        self.assertLessEqual(len(main.LINE.split()), 20)

    def test_line_is_single_sentence(self):
        self.assertTrue(main.LINE.endswith("."))
        self.assertIsNone(re.search(r"[.!?]", main.LINE[:-1]))

    def test_line_is_single_line_and_trimmed(self):
        self.assertNotIn("\n", main.LINE)
        self.assertEqual(main.LINE, main.LINE.strip())
        self.assertTrue(main.LINE.strip())

    def test_line_is_utf8(self):
        self.assertEqual(main.LINE.encode("utf-8").decode("utf-8"), main.LINE)

    def test_validate_accepts_the_line(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)

    def test_validate_rejects_overlong(self):
        with self.assertRaises(ValueError):
            main.validate("word " * 40 + "end.")

    def test_validate_rejects_two_sentences(self):
        with self.assertRaises(ValueError):
            main.validate("I forgot. Sorry about that.")

    def test_validate_rejects_blank(self):
        with self.assertRaises(ValueError):
            main.validate("   ")

    def test_validate_rejects_non_string(self):
        with self.assertRaisesRegex(ValueError, "must be str"):
            main.validate(None)  # type: ignore[arg-type]

    def test_validate_rejects_control_characters(self):
        with self.assertRaisesRegex(ValueError, "control"):
            main.validate("Sorry,\tboss, I forgot the meeting.")

    def test_validate_reports_actual_word_count(self):
        with self.assertRaisesRegex(ValueError, r"words, got 21"):
            main.validate(" ".join(["word"] * 21) + ".")

    def test_count_words_matches_split(self):
        self.assertEqual(main.count_words(main.LINE), len(main.LINE.split()))
        self.assertEqual(main.count_words("  one   two "), 2)

    def test_resolve_output_path_blank_falls_back(self):
        self.assertEqual(main.resolve_output_path(""), main.DEFAULT_OUTPUT_PATH)
        self.assertEqual(
            main.resolve_output_path("   "), main.DEFAULT_OUTPUT_PATH
        )
        self.assertEqual(
            main.resolve_output_path(" /tmp/x/entry.txt "), "/tmp/x/entry.txt"
        )


class WriteTest(unittest.TestCase):
    def test_writes_exact_line_to_output_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "nested", "entry.txt")
            with mock.patch.dict(os.environ, {"OUTPUT_PATH": target}):
                self.assertEqual(main.main(), 0)
            with open(target, "rb") as handle:
                raw = handle.read()
            self.assertEqual(raw, main.LINE.encode("utf-8"))
            self.assertFalse(raw.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
