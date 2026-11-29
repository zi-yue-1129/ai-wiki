"""Check EnCodec temporal entropy modeling and EMA teaching examples."""
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent  # isolated asset QA
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-lm-shift', 'codec-ema-centroid')

class CodecLmEmaMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def test_lm_shift(self):
        codes = [(0, 2), (2, 1)]
        ids = [(0, 0), tuple(v + 1 for v in codes[0])]
        p = [[(0.5, 0.25, 0.25)] * 2, [(0.5, 0.25, 0.25), (0.25, 0.5, 0.25)]]
        root = self.root(STEMS[0], 'still')
        labels = {(e.get('x'), e.get('y')): e.text for e in root.iter(NS+'text')}
        for t, y in enumerate((114, 230)):
            self.assertEqual(tuple(int(labels[str(x), str(y+22)]) for x in (81, 129)), ids[t])
            self.assertEqual(tuple(int(labels[str(x), str(y+22)]) for x in (510, 558)), codes[t])
            for k, probs in enumerate(p[t]):
                self.assertAlmostEqual(sum(probs), 1)
                bars = [e for e in root.iter(NS+'rect') if e.get('y') == str(y-10+k*39) and e.get('fill') == '#087d70']
                self.assertEqual([float(e.get('width')) for e in bars], [66*v for v in probs])
        self.assertNotEqual(codes[0][1], p[0][1].index(max(p[0][1])))

    def test_ema(self):
        decay = Fraction(1, 2)
        count = decay*4 + (1-decay)*2
        total = decay*8 + (1-decay)*8
        self.assertEqual((count, total, total/count), (3, 8, Fraction(8, 3)))
        root = self.root(STEMS[1], 'still')
        labels = {(e.get('x'), e.get('y')): e.text for e in root.iter(NS+'text')}
        self.assertEqual((labels['488','131'], labels['488','197']), ('3','8'))
        self.assertEqual(labels['488','235'], '8 / 3 = 2.67')
        dots = [e for e in root.iter(NS+'circle') if e.get('fill') == '#087d70']
        self.assertEqual(float(dots[-1].get('cx')), 86+78*float(total/count))
        self.assertNotEqual(total/count, decay*2+(1-decay)*4)

    def test_assets(self):
        for stem in STEMS:
            for kind in ('motion', 'still'):
                root = self.root(stem, kind)
                self.assertEqual(root.get('viewBox'), '0 0 640 360')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids), len(set(ids)))
                tracks = list(root.iter(NS+'animate'))
                self.assertEqual(bool(tracks), kind=='motion')
                for a in tracks:
                    times = list(map(float, a.get('keyTimes').split(';')))
                    self.assertEqual((times[0], times[-1]), (0, 1))
                    self.assertTrue(all(x < y for x,y in zip(times,times[1:])))
                    self.assertEqual(len(times), len(a.get('values').split(';')))
                    self.assertEqual((a.get('dur'), a.get('repeatCount')), ('12s','indefinite'))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1], ('script','foreignObject','image'))
                    self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
