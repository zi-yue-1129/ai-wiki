"""Numerical regression examples for wav2vec channel masking and feature penalty."""
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "docs/assets/concept-animations"


class Wav2vecChannelPenaltyTest(unittest.TestCase):
    def test_channel_broadcast(self):
        mask = [0, 1, 0, 1]
        x = [list(range(i, i + 4)) for i in (1, 5, 9, 13)]
        self.assertEqual([[0 if m else v for v, m in zip(row, mask)] for row in x],
                         [[1, 0, 3, 0], [5, 0, 7, 0], [9, 0, 11, 0], [13, 0, 15, 0]])

    def test_feature_penalty(self):
        f = [-2, -1, 1, 2]
        self.assertEqual([v * v for v in f], [4, 1, 1, 4])
        self.assertEqual(sum(v * v for v in f) / len(f), 2.5)
        self.assertEqual([2 * v / len(f) for v in f], [-1, -.5, .5, 1])

    def test_assets(self):
        ns = {"s": "http://www.w3.org/2000/svg"}
        for stem in ("wav2vec-channel-broadcast", "wav2vec-feature-penalty"):
            for suffix in ("motion", "still"):
                root = ET.parse(ASSETS / f"{stem}-{suffix}.svg").getroot()
                self.assertEqual(root.attrib["viewBox"], "0 0 640 360")
                self.assertEqual(bool(root.findall(".//s:animate", ns)), suffix == "motion")


if __name__ == "__main__":
    unittest.main()
