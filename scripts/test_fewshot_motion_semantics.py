"""Independent semantic checks for the few-shot teaching examples."""
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / "docs/assets/concept-animations"
NS = "{http://www.w3.org/2000/svg}"

def load(stem, kind):
    return ET.parse(ASSETS / f"{stem}-{kind}.svg").getroot()

class FewShotMotion(unittest.TestCase):
    def test_episode_query_labels(self):
        root = load("omniglot-episode-query", "motion")
        groups = list(root.iter(NS+"g"))
        labels = [(g.find(NS+"text").text, g.find(NS+"animate").get("keyTimes")) for g in groups]
        pred = [t.split(": ")[1] for t, _ in labels if t.startswith("Pred:")]
        true = [t.split(": ")[1][0] for t, _ in labels if t.startswith("True:")]
        self.assertEqual(pred, ["C", "C", "A"])
        self.assertEqual(true, ["B", "C", "A"])
        self.assertEqual(sum(p == t for p, t in zip(pred, true)), 2)
        self.assertTrue(all(k == "0;0.82;1" for t, k in labels if t.startswith("True:")))
        self.assertIn("Query accuracy = 2 / 3", [t.text for t in load("omniglot-episode-query", "still").iter(NS+"text")])

    def test_prototype_means(self):
        root = load("mini-imagenet-shot-prototype", "motion")
        tracks = [e.get("values").split(";") for e in root.iter(NS+"animateTransform")]
        self.assertEqual(tracks, [["80 0", "80 0", "200 0", "200 0"], ["440 0", "440 0", "500 0", "500 0"]])
        means = [(0, 6), ((0+4)/2, (6+8)/2)]
        self.assertEqual([min(range(2), key=lambda i: abs(3.5-m[i])) for m in means], [1, 0])
        self.assertEqual([(80+60*a, 80+60*b) for a,b in means], [(80,440),(200,500)])
        labels = [t.text for t in load("mini-imagenet-shot-prototype", "still").iter(NS+"text")]
        self.assertIn("Prediction: A", labels)
        self.assertIn("Prediction: B", labels)

if __name__ == "__main__":
    unittest.main()
