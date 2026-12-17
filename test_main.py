import os
import tempfile
import unittest

from main import FORMULA, main


class FormulaTest(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(FORMULA) <= 1000)

    def test_parts_present(self):
        for term in ("SUBJECTS", "EMAIL:", "FOLLOW-UP 1", "FOLLOW-UP 2",
                     "Reply 1", "reply 2", "60 SECONDS"):
            self.assertIn(term, FORMULA)

    def test_binary_cta(self):
        self.assertIn("close the loop", FORMULA)

    def test_five_subjects(self):
        for n in range(1, 6):
            self.assertIn(f"\n{n}. ", FORMULA)

    def test_writes_entry(self):
        with tempfile.TemporaryDirectory() as d:
            os.environ["MAKEFUN_OUTPUT_DIR"] = d
            try:
                main()
            finally:
                del os.environ["MAKEFUN_OUTPUT_DIR"]
            with open(os.path.join(d, "entry.txt"), encoding="utf-8") as f:
                self.assertEqual(f.read(), FORMULA)


if __name__ == "__main__":
    unittest.main()
