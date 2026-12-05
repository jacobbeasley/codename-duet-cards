import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from generate_cards import build_html, size_class  # noqa: E402
from validate_words import validate_word_list  # noqa: E402


class TestValidation(unittest.TestCase):
    def test_valid_25_words(self) -> None:
        words = [f"WORD{i}" for i in range(25)]
        errors, warnings = validate_word_list(words)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_duplicate_detection(self) -> None:
        errors, _ = validate_word_list(["APPLE", "apple", "BANANA"])
        self.assertTrue(any("Duplicate word 'APPLE'" in e for e in errors))

    def test_plural_and_count_warnings(self) -> None:
        _, warnings = validate_word_list(["STAR", "STARS", "MOON"])
        self.assertTrue(any("Possible plural pair" in w for w in warnings))
        self.assertTrue(any("not a multiple of 25" in w for w in warnings))


class TestCardGeneration(unittest.TestCase):
    def test_page_chunking_and_dual_facing(self) -> None:
        words = [f"WORD{i}" for i in range(26)]
        doc = build_html("Test Deck", words, tag="TEST")
        self.assertEqual(doc.count('<section class="sheet">'), 2)
        self.assertEqual(doc.count('class="word-slot word-top'), 26)
        self.assertEqual(doc.count('class="word-slot word-bottom'), 26)
        self.assertEqual(doc.count('<span class="tag">TEST</span>'), 26)

    def test_html_escaping_and_size_class(self) -> None:
        doc = build_html("A & B", ["ROCK & ROLL"])
        self.assertIn("ROCK &amp; ROLL", doc)
        self.assertEqual(size_class("CAT"), "word-md")
        self.assertEqual(size_class("FLASHLIGHT"), "word-md")
        self.assertEqual(size_class("ROLLERCOASTER"), "word-sm")
        self.assertEqual(size_class("EXTRAORDINARYWORD"), "word-xs")


if __name__ == "__main__":
    unittest.main()
