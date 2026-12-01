"""Run: python -m unittest discover -s tests -p 'test_jarvis_genomics_education_v0_1.py' -v"""
import unittest
import importlib.util
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'tools' / 'jarvis_genomics_education_v0_1.py'
spec = importlib.util.spec_from_file_location('genomics', p)
genomics = importlib.util.module_from_spec(spec)
spec.loader.exec_module(genomics)
class TestGenomics(unittest.TestCase):
    def test_reverse_complement(self):
        self.assertEqual(genomics.revcomp("AGTC"), "GACT")
    def test_gc(self):
        self.assertEqual(genomics.summarize("ACGT")["gc_fraction"], .5)
    def test_entropy(self):
        self.assertAlmostEqual(genomics.summarize("ACGT")["entropy_bits_per_base"], 2)
    def test_hwe(self):
        self.assertAlmostEqual(genomics.hwe(.7)["AB"], .42)
    def test_lr(self):
        self.assertAlmostEqual(genomics.illustrative_lr("AB", .2)["lr"], 3.125)
    def test_negative(self):
        with self.assertRaises(ValueError): genomics.validate("ACGN")
        with self.assertRaises(ValueError): genomics.hwe(float('nan'))
        with self.assertRaises(ValueError): genomics.illustrative_lr("AA", 0)
if __name__ == "__main__":
    unittest.main()
