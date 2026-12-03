"""Exact counting semantics for the benchmark motion assets."""
from itertools import combinations
from fractions import Fraction
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "docs/assets/concept-animations"
NS = {"s": "http://www.w3.org/2000/svg"}

def states(stem):
    root = ET.parse(ASSETS / (stem + "-motion.svg")).getroot()
    return root.findall("s:g", NS)

def texts(g):
    return [t.text for t in g.findall("s:text", NS)]

class BenchmarkMotion(unittest.TestCase):
    def test_passk_exact_subsets(self):
        groups = states("humaneval-passk-subsets")
        pairs = list(combinations("ABCD", 2))
        self.assertEqual(len(groups), len(pairs))
        wins = 0
        for i, pair in enumerate(pairs):
            good = bool(set(pair) & set("AB"))
            wins += good
            self.assertIn("".join(pair) + (" ✓" if good else " ×"), texts(groups[i]))
            self.assertIn(f"{wins} / 6", texts(groups[i]))
        self.assertEqual(Fraction(wins, len(pairs)), Fraction(5, 6))

    def test_vqa_leave_one_out(self):
        groups = states("vqa-consensus-leave-one-out")
        answers = list("AAABBBBBBB")
        self.assertEqual(len(groups), 11)
        total = Fraction(0)
        for i in range(len(answers)):
            matches = (answers[:i] + answers[i+1:]).count("A")
            total += min(Fraction(1), Fraction(matches, 3))
            self.assertIn(f"{float(total/10):.2f}", texts(groups[i]))
        self.assertEqual(total / 10, Fraction(9, 10))
        self.assertIn("Accuracy = 9/10 = 0.90", texts(groups[-1]))

if __name__ == "__main__":
    unittest.main()
