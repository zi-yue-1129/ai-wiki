"""Regression checks for finite-precision arithmetic decoding illustrations."""
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-range-refill', 'codec-decoder-search')

class CodecDecoderMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def test_refill(self):
        lo, hi, current = 2, 4, 3
        states = [(lo, hi, current)]
        for bit in (1, 0):
            self.assertLess(hi-lo+1, 8)
            lo, hi, current = 2*lo, 2*hi+1, 2*current+bit
            self.assertLessEqual(lo, current)
            self.assertLessEqual(current, hi)
            states.append((lo, hi, current))
        self.assertEqual(states, [(2,4,3),(4,9,7),(8,19,14)])
        self.assertGreaterEqual(hi-lo+1, 8)
        root = self.root(STEMS[0], 'still')
        bars = [e for e in root.iter(NS+'rect') if e.get('height') == '28']
        dots = list(root.iter(NS+'circle'))
        self.assertEqual([(int(e.get('x')),int(e.get('width'))) for e in bars], [(120+23*l,23*(h-l+1)) for l,h,c in states])
        self.assertEqual([float(e.get('cx')) for e in dots], [120+23*c+11.5 for l,h,c in states])

    def test_search(self):
        cdf = [4,8,12,16]
        current = 10
        lo, hi = 0, len(cdf)-1
        visits = []
        while lo <= hi:
            mid = (lo+hi)//2
            visits.append(mid)
            left, right = (cdf[mid-1] if mid else 0), cdf[mid]-1
            if current < left:
                hi = mid-1
            elif current > right:
                lo = mid+1
            else:
                break
        self.assertEqual(visits, [1,2])
        self.assertEqual((mid,left,right),(2,8,11))
        root = self.root(STEMS[1], 'motion')
        track = next(e for e in root.iter(NS+'animate') if e.get('attributeName') == 'x')
        self.assertEqual(track.get('values'), '195;195;320;320')
        labels = [e.text for e in self.root(STEMS[1], 'still').iter(NS+'text')]
        self.assertIn('Decoded: C', labels)
        self.assertIn('8 ≤ 10 ≤ 11', labels)

    def test_assets(self):
        for stem in STEMS:
            for kind in ('motion','still'):
                root = self.root(stem, kind)
                self.assertEqual(root.get('viewBox'),'0 0 640 360')
                tracks = list(root.iter(NS+'animate'))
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
