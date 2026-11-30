"""Regression checks for the toy crop and joint-index examples."""
import itertools
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "docs/assets/concept-animations"


class Wav2vecCropCodebookTests(unittest.TestCase):
    def test_crop(self):
        frames = list(range(7))
        mask = [0, 0, 0, 0, 0, 1, 1]
        for multiple in (1, 2, 3, 4, 7):
            n = len(frames) - len(frames) % multiple
            self.assertEqual(len(frames[:n]), len(mask[:n]))
            self.assertEqual(n % multiple, 0)
        self.assertEqual(frames[:4], [0, 1, 2, 3])
        self.assertEqual(mask[:4], [0, 0, 0, 0])
        self.assertEqual(mask[4], 0)

    def test_cartesian(self):
        for v in range(2, 5):
            for g in range(1, 4):
                tuples = list(itertools.product(range(v), repeat=g))
                indices = [sum(i * v**(g-j-1) for j, i in enumerate(t)) for t in tuples]
                self.assertEqual(indices, list(range(v**g)))
                self.assertEqual(len(tuples), v**g)

    def test_assets(self):
        for stem in ("wav2vec-aligned-crop", "wav2vec-codebook-cartesian"):
            for suffix in ("motion", "still"):
                root = ET.parse(ASSETS / f"{stem}-{suffix}.svg").getroot()
                self.assertEqual(root.attrib["viewBox"], "0 0 640 360")
                self.assertEqual(bool(list(root.iter("{http://www.w3.org/2000/svg}animate"))), suffix == "motion")


if __name__ == "__main__":
    unittest.main()
