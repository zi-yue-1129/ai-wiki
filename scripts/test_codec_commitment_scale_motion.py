"""Check the illustrative commitment update and STFT window scales."""
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-commitment-step', 'codec-stft-scale-hop')

class CodecCommitmentScaleMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def test_commitment(self):
        x, q, eta = 3, 1, 0.25
        grad = 2 * (x-q)
        new_x = x - eta * grad
        self.assertEqual((grad, new_x, (x-q)**2, (new_x-q)**2), (4, 2, 4, 1))
        root = self.root(STEMS[0], 'motion')
        track = next(a for a in root.iter(NS+'animate') if a.get('attributeName') == 'cx')
        self.assertEqual([float(v) for v in track.get('values').split(';')], [80+120*x]*2+[80+120*new_x]*2)
        still = self.root(STEMS[0], 'still')
        self.assertIn('Loss: 4 → 1', {e.text for e in still.iter(NS+'text')})

    def test_scales(self):
        root = self.root(STEMS[1], 'motion')
        windows = {int(r.get('width')): r for r in root.iter(NS+'rect') if r.find(NS+'animate[@attributeName="x"]') is not None}
        for n,h in ((512,128),(2048,512)):
            width = n*480//2560
            starts = list(range(0,513,h))
            track = windows[width].find(NS+'animate[@attributeName="x"]')
            self.assertEqual(list(map(int, track.get('values').split(';'))), [96+s*480//2560 for s in starts for _ in range(2)])
        self.assertAlmostEqual(24000/512,46.875)
        self.assertAlmostEqual(24000/2048,11.71875)

    def test_assets(self):
        for stem in STEMS:
            for kind in ('motion','still'):
                root = self.root(stem, kind)
                self.assertEqual(root.get('viewBox'),'0 0 640 360')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids),len(set(ids)))
                tracks = list(root.iter(NS+'animate'))
                self.assertEqual(bool(tracks),kind=='motion')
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
