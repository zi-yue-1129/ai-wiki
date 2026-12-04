"""Independent calculations for matching votes and disjoint episode samples."""
from pathlib import Path
from math import exp
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.exists():
    ASSETS = Path(__file__).resolve().parent  # standalone visual QA copy
NS = '{http://www.w3.org/2000/svg}'

def load(stem, kind):
    return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

class FewShotFollowupMotion(unittest.TestCase):
    def test_matching_class_vote(self):
        stem = 'matching-network-class-vote'
        root, still = load(stem, 'motion'), load(stem, 'still')
        scores = [0.5, 0.5, 1, -1]
        weights = [exp(s) / sum(map(exp, scores)) for s in scores]
        masses = [sum(weights[:2]), sum(weights[2:])]
        self.assertEqual(max(range(4), key=scores.__getitem__), 2)
        self.assertGreater(masses[0], masses[1])
        self.assertAlmostEqual(sum(masses), 1)
        texts = [t.text for t in still.iter(NS+'text')]
        for v in weights + masses:
            self.assertIn(f'{v:.3f}', texts)
        tracks = [a.get('values').split(';') for a in root.iter(NS+'animate') if a.get('attributeName') == 'width']
        self.assertEqual(tracks, [['0', f'{132*weights[2*i]:.2f}', f'{132*masses[i]:.2f}', f'{132*masses[i]:.2f}'] for i in range(2)])
        self.assertIn('Class vote: A', texts)

    def test_disjoint_split(self):
        stem = 'mini-imagenet-class-split'
        root, still = load(stem, 'motion'), load(stem, 'still')
        texts = list(still.iter(NS+'text'))
        labels = {t.text: (int(t.get('x')), int(t.get('y'))) for t in texts}
        # E/F also appear as test episode row labels; use the class-panel coordinates.
        partitions = [{t.text for t in texts if t.text in 'ABCDEF' and int(t.get('x')) < 270 and int(t.get('y')) == y} for y in (124, 186, 248)]
        self.assertEqual(partitions, [{'A','B'}, {'C','D'}, {'E','F'}])
        support = {k for k in labels if len(k)==2 and k[0] in 'EF' and k[1].isdigit() and labels[k][0] == 402}
        query = {k for k in labels if len(k)==2 and k[0] in 'EF' and k[1].isdigit() and labels[k][0] > 450}
        self.assertEqual(support, {'E1','F1'})
        self.assertEqual(query, {'E2','E3','F2','F3'})
        self.assertFalse(support & query)
        for g in root.iter(NS+'g'):
            t, a = g.find(NS+'text'), g.find(NS+'animate')
            if t is not None and t.text in support | query:
                self.assertEqual(a.get('keyTimes'), '0;0.35;1' if t.text in support else '0;0.6;1')
        self.assertIn('Score queries only', labels)

if __name__ == '__main__':
    unittest.main()
