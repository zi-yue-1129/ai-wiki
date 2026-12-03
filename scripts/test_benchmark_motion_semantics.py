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

    def test_coco_threshold_sweep(self):
        root = ET.parse(ASSETS / "coco-iou-threshold-ap-motion.svg").getroot()
        groups = root.findall("s:g", NS)
        cells = [g for g in groups if len(texts(g)) == 2]
        self.assertEqual(len(cells), 10)
        boxes = root.findall("s:rect", NS)
        gt, pred = boxes[1:3]
        left = max(int(gt.get("x")), int(pred.get("x")))
        right = min(int(gt.get("x")) + int(gt.get("width")), int(pred.get("x")) + int(pred.get("width")))
        intersection = right - left
        iou = Fraction(intersection, int(gt.get("width")) + int(pred.get("width")) - intersection)
        self.assertEqual(iou, Fraction(3, 4))
        aps = []
        for i, group in enumerate(cells):
            threshold = Fraction(50 + 5*i, 100)
            ap = int(iou >= threshold)
            aps.append(ap)
            self.assertEqual(texts(group), [f"{float(threshold):.2f}", str(ap)])
            track = group.find("s:animate", NS)
            self.assertEqual(track.get("values"), "0;1;0")
            self.assertAlmostEqual(float(track.get("keyTimes").split(";")[1])*13, 0.6+i, places=4)
        self.assertEqual(Fraction(sum(aps), len(aps)), Fraction(3, 5))
        still = ET.parse(ASSETS / "coco-iou-threshold-ap-still.svg").getroot()
        self.assertIn("Mean AP = 6 / 10 = 0.60", texts(still))

    def test_swe_bench_test_gates(self):
        root = ET.parse(ASSETS / "swe-bench-test-gates-motion.svg").getroot()
        groups = [g for g in root.findall("s:g", NS) if texts(g)]
        cells = [g for g in groups if texts(g)[0] in ("PASS", "FAIL")]
        self.assertEqual(len(cells), 8)
        for patch, expected in enumerate((["PASS", "PASS", "FAIL", "PASS"], ["PASS"]*4)):
            actual = [texts(g)[0] for g in cells[patch::2]]
            self.assertEqual(actual, expected)
            verdict = "YES" if all(x == "PASS" for x in actual) else "NO"
            decision = [g for g in groups if texts(g) == [verdict]]
            self.assertEqual(len(decision), 1)
            def reveal_time(g):
                return float(g.find("s:animate", NS).get("keyTimes").split(";")[1])*12
            for i, g in enumerate(cells[patch::2]):
                self.assertAlmostEqual(reveal_time(g), 0.6+5*patch+i, places=4)
                self.assertLess(reveal_time(g), reveal_time(decision[0]))
        still = ET.parse(ASSETS / "swe-bench-test-gates-still.svg").getroot()
        self.assertIn("NO", texts(still))
        self.assertIn("YES", texts(still))

if __name__ == "__main__":
    unittest.main()
