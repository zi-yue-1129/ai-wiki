"""Regression checks for integer CDF widths and common-prefix emission."""
from pathlib import Path
from fractions import Fraction
from itertools import accumulate
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-cdf-min-range', 'codec-arithmetic-prefix')

class CodecCDFMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def test_cdf(self):
        p = [Fraction(3,4), Fraction(1,4), Fraction(0)]
        widths = [2 + int((16-2*len(p))*v) for v in p]
        self.assertEqual(widths, [9,4,2])
        self.assertEqual(list(accumulate(widths)), [9,13,15])
        self.assertEqual(16-sum(widths), 1)
        root = self.root(STEMS[0], 'motion')
        bars = [e for e in root.iter(NS+'rect') if e.find(NS+'animate[@attributeName="width"]') is not None]
        self.assertEqual([int(e.get('x')) for e in bars], [148,391,499])
        self.assertEqual([int(e.find(NS+'animate').get('values').split(';')[-1]) for e in bars], [w*27 for w in widths])

    def test_prefix(self):
        lo, hi, bit = 8, 11, 3
        emitted = []
        while bit >= 0 and lo >> bit == hi >> bit:
            b = lo >> bit
            emitted.append(b)
            lo -= b << bit
            hi -= b << bit
            bit -= 1
        self.assertEqual((emitted,lo,hi,bit), ([1,0],0,3,1))
        root = self.root(STEMS[1], 'motion')
        self.assertEqual(len(list(root.iter(NS+'animateTransform'))), len(emitted))
        labels = [e.text for e in self.root(STEMS[1], 'still').iter(NS+'text')]
        self.assertIn('[8, 11] → [0, 3]', labels)

    def test_assets(self):
        for stem in STEMS:
            for kind in ('motion','still'):
                root = self.root(stem,kind)
                self.assertEqual(root.get('viewBox'),'0 0 640 360')
                tracks = list(root.iter(NS+'animate')) + list(root.iter(NS+'animateTransform'))
                self.assertEqual(bool(tracks),kind=='motion')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids),len(set(ids)))
                for a in tracks:
                    t = list(map(float,a.get('keyTimes').split(';')))
                    self.assertEqual((t[0],t[-1]),(0,1))
                    self.assertTrue(all(x<y for x,y in zip(t,t[1:])))
                    self.assertEqual(len(t),len(a.get('values').split(';')))
                    self.assertEqual((a.get('dur'),a.get('repeatCount')),('10s','indefinite'))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1],('script','image','foreignObject'))
                    self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
