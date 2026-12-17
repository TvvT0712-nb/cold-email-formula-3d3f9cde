import os
import re
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def run_entry(outdir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=outdir)
    subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                   check=True, env=env, cwd="/", timeout=30)
    with open(os.path.join(outdir, "entry.txt"), encoding="utf-8") as fh:
        return fh.read()


class EntryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.text = run_entry(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_gate_limits(self):
        self.assertTrue(1 <= len(self.text) <= 1000)
        self.assertTrue(self.text.strip())
        self.text.encode("utf-8")

    def test_all_four_parts_present(self):
        for label in ("SUBJECTS", "EMAIL:", "FOLLOW-UP 1", "FOLLOW-UP 2", "FILL IN 60 SECONDS"):
            self.assertIn(label, self.text)

    def test_subject_variants_short_and_distinct(self):
        subjects = re.findall(r"^\d\. (.+)$", self.text, re.M)
        self.assertGreaterEqual(len(subjects), 5)
        self.assertEqual(len(subjects), len(set(subjects)))
        for subject in subjects:
            self.assertLessEqual(len(subject.split()), 6, subject)

    def test_placeholders_defined_and_reused(self):
        used = set(re.findall(r"\{(\w+)\}", self.text))
        guide = self.text.split("FILL IN 60 SECONDS", 1)[1]
        for name in ("trigger", "pain", "hassle", "Peer", "result", "tip"):
            self.assertIn("{%s}" % name, guide)
        self.assertLessEqual(len(used), 11)
        for name in ("Company", "pain", "Peer"):
            self.assertGreaterEqual(self.text.count("{%s}" % name), 3)

    def test_single_low_friction_cta_and_no_jargon(self):
        self.assertIn("Reply 1", self.text)
        self.assertIn("reply 2", self.text)
        self.assertIn("close the loop", self.text)
        self.assertIn("Is it on your plate yet?", self.text)
        self.assertNotIn("just checking in", self.text.lower())
        self.assertNotIn("bumping", self.text.lower())
        for word in ("synergy", "leverage", "circle back", "touch base"):
            self.assertNotIn(word, self.text.lower())

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as other:
            self.assertEqual(run_entry(other), self.text)


if __name__ == "__main__":
    unittest.main()
