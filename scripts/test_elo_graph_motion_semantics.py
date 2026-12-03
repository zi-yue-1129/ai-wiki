"""Check the constructed Elo and comparison-graph examples against their SVG tracks."""
from pathlib import Path
import math
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "docs/assets/concept-animations"
NS = "{http://www.w3.org/2000/svg}"


class EloGraphMotion(unittest.TestCase):
    def test_order_sensitivity(self):
        root = ET.parse(ASSETS / "elo-order-sensitivity-motion.svg").getroot()
        expected = 1 / (1 + 10 ** (-64 / 400))
        final = 1532 - 64 * expected
        self.assertAlmostEqual(final, 1494.2, places=1)
        self.assertAlmostEqual(3000-final, 1505.8, places=1)
        tracks = [e for e in root.iter(NS + "animate") if e.get("attributeName") == "cy"]
        self.assertEqual(len(tracks), 2)
        for track, target in zip(tracks, [final, 3000-final]):
            values = list(map(float, track.get("values").split(";")))
            self.assertAlmostEqual(values[2], 190 - (target-1500)*2.25, places=1)
            self.assertEqual(values[0], values[-1])
        still = ET.parse(ASSETS / "elo-order-sensitivity-still.svg").getroot()
        self.assertFalse(list(still.iter(NS + "animate")))

    def test_graph_offset_invariance(self):
        sigmoid = lambda x: 1 / (1 + math.exp(-x))
        self.assertAlmostEqual(sigmoid(1), sigmoid(3-2))
        self.assertAlmostEqual(sigmoid(1), .731, places=3)
        self.assertAlmostEqual(sigmoid(1-3), .119, places=3)
        root = ET.parse(ASSETS / "elo-comparison-connectivity-motion.svg").getroot()
        track, = root.iter(NS + "animateTransform")
        self.assertEqual(track.get("values").split(";")[2], "288 0")
        self.assertEqual(track.get("values").split(";")[0], track.get("values").split(";")[-1])
        fades = [e for e in root.iter(NS + "animate") if e.get("attributeName") == "opacity"]
        self.assertEqual(len(fades), 2)
        self.assertEqual(fades[0].get("keyTimes"), fades[1].get("keyTimes"))
        self.assertGreater(float(fades[0].get("keyTimes").split(";")[1]), float(track.get("keyTimes").split(";")[2]))
        still = ET.parse(ASSETS / "elo-comparison-connectivity-still.svg").getroot()
        self.assertTrue(any(e.get("transform") == "translate(288 0)" for e in still.iter(NS + "g")))
        self.assertFalse(list(still.iter(NS + "animateTransform")))


    def test_separation_likelihood_tracks(self):
        root = ET.parse(ASSETS / "elo-bt-separation-motion.svg").getroot()
        moving = [e for e in root.iter(NS + "circle") if list(e)]
        self.assertEqual(len(moving), 2)
        for circle, likelihood in zip(moving, [lambda p: p**3, lambda p: p*p*(1-p)]):
            cx, cy = list(circle)
            xs = list(map(float, cx.get("values").split(";")))
            ys = list(map(float, cy.get("values").split(";")))
            self.assertEqual(cx.get("keyTimes"), cy.get("keyTimes"))
            self.assertEqual(len(xs), len(ys))
            for x, y in zip(xs, ys):
                p = (x-80)/480
                self.assertAlmostEqual(y, 280-195*likelihood(p), delta=.002)
            self.assertEqual((xs[0], ys[0]), (xs[-1], ys[-1]))
            self.assertAlmostEqual(float(circle.get("cy")), ys[-2], places=3)
        self.assertAlmostEqual((2/3)**2*(1-2/3), 4/27)
        self.assertGreater(.99**3, .5**3)

    def test_tie_denominator_tracks(self):
        root = ET.parse(ASSETS / "elo-tie-denominator-motion.svg").getroot()
        groups = [g for g in root.iter(NS + "g") if g.get("opacity") is not None]
        self.assertEqual(len(groups), 3)
        for g, ties in zip(groups, [0, 3, 9]):
            rects = list(g.iter(NS + "rect"))
            score = (2 + ties/2)/(3 + ties)
            self.assertAlmostEqual(float(rects[-1].get("width")), 532*score, delta=.001)
            self.assertAlmostEqual(sum(float(r.get("width")) for r in rects[1:4]), 532, delta=.002)
            self.assertIn(f"{score*100:.1f}%", [e.text for e in g.iter(NS + "text")])
        for i in range(5):
            self.assertEqual(sum(int(g.find(NS + "animate").get("values").split(";")[i]) for g in groups), 1)


if __name__ == "__main__":
    unittest.main()
