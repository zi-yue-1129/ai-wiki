"""Check the synthetic RVQ arithmetic, bitrate labels and SVG contracts."""
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-residual-quantization', 'codec-prefix-bitrate')

class CodecMotion(unittest.TestCase):
    def test_residual(self):
        z, q1, q2 = (3.5, 2.5), (2, 2), (1, 0)
        r1 = tuple(a-b for a, b in zip(z, q1))
        r2 = tuple(a-b for a, b in zip(r1, q2))
        recon = tuple(a+b for a, b in zip(q1, q2))
        self.assertEqual((r1, r2, recon), ((1.5, .5), (.5, .5), (3, 2)))
        self.assertLess(sum(x*x for x in r2), sum(x*x for x in r1))
        root = ET.parse(ASSETS / f'{STEMS[0]}-still.svg').getroot()
        labels = {e.text for e in root.iter(NS+'text')}
        self.assertTrue({'(2, 2)', '(1, 0)', 'r1 = (1.5, 0.5)', 'r2 = (0.5, 0.5)', '(3, 2)'} <= labels)
        points = {(int(e.get('cx')), int(e.get('cy'))) for e in root.iter(NS+'circle')}
        self.assertEqual(points, {(65+70*x, 290-70*y) for x,y in (z,q1,recon)})

    def test_bitrate(self):
        root = ET.parse(ASSETS / f'{STEMS[1]}-still.svg').getroot()
        labels = {(int(e.get('x')), int(e.get('y'))): e.text for e in root.iter(NS+'text')}
        for row, n in enumerate((2,4,8)):
            y = 126+65*row
            self.assertEqual(sum(labels.get((70+50*i,y+26)) == '10' for i in range(8)), n)
            self.assertEqual(labels[493,y+16], f'{n*10} bits/frame')
            self.assertEqual(labels[493,y+38], f'{75*n*10/1000:g} kb/s')

    def test_assets(self):
        for stem in STEMS:
            for kind in ('motion','still'):
                root = ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()
                self.assertEqual(root.get('viewBox'), '0 0 640 360')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids), len(set(ids)))
                animations = list(root.iter(NS+'animate'))
                self.assertEqual(bool(animations), kind == 'motion')
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1], ('script','foreignObject','image'))
                    self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))
                for a in animations:
                    self.assertEqual(a.get('dur'), '12s')
                    self.assertEqual(a.get('repeatCount'), 'indefinite')
                    times = list(map(float, a.get('keyTimes').split(';')))
                    self.assertEqual(len(times), len(a.get('values').split(';')))
                    self.assertEqual((times[0],times[-1]), (0,1))
                    self.assertTrue(all(x<y for x,y in zip(times,times[1:])))

if __name__ == '__main__':
    unittest.main()
