"""Check scalar straight-through and residual-gradient teaching examples."""
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-ste-gradient', 'codec-rvq-gradient-cancellation')


class CodecGradientMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def labels(self, stem):
        return {(e.get('x'), e.get('y')): e.text for e in self.root(stem, 'still').iter(NS+'text')}

    def test_ste(self):
        x, q = 3, 2
        self.assertEqual(x + (q-x), q)
        loss, gradient = q*q, 2*q*1
        labels = self.labels(STEMS[0])
        self.assertEqual([labels[str(i), '152'] for i in (110, 320, 530)], [str(x), str(q), str(loss)])
        self.assertEqual([labels[str(i), '289'] for i in (110, 530)], [str(gradient)]*2)

    def test_residual(self):
        x, q = 3, 2
        labels = self.labels(STEMS[1])
        self.assertEqual(labels['530', '148'], str(x-q))
        self.assertEqual(labels['530', '233'], str(1-1))
        self.assertEqual(labels['530', '299'], str(1-0))

    def test_assets(self):
        for stem in STEMS:
            for kind in ('motion', 'still'):
                root = self.root(stem, kind)
                self.assertEqual(root.get('viewBox'), '0 0 640 360')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids), len(set(ids)))
                tracks = list(root.iter(NS+'animate'))
                self.assertEqual(bool(tracks), kind == 'motion')
                for track in tracks:
                    times = list(map(float, track.get('keyTimes').split(';')))
                    self.assertEqual((times[0], times[-1]), (0, 1))
                    self.assertTrue(all(a < b for a, b in zip(times, times[1:])))
                    self.assertEqual(len(times), len(track.get('values').split(';')))
                    self.assertEqual((track.get('dur'), track.get('repeatCount')), ('12s', 'indefinite'))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1], ('script', 'foreignObject', 'image'))
                    self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))


if __name__ == '__main__':
    unittest.main()
