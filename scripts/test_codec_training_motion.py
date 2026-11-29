"""Check synthetic EnCodec training examples and their SVG representations."""
from pathlib import Path
from xml.etree import ElementTree as ET
import math
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-loss-balancer', 'codec-complex-stft')


class CodecTrainingMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def labels(self, stem):
        return {(e.get('x'), e.get('y')): e.text for e in self.root(stem, 'still').iter(NS+'text')}

    def test_balancer(self):
        grads = ((4, 0), (0, 1))
        weights = (1, 3)
        scaled = [tuple(x*w/math.hypot(*g) for x in g) for g, w in zip(grads, weights)]
        combined = tuple(map(sum, zip(*scaled)))
        self.assertEqual(combined, (1, 3))
        self.assertEqual(sum(map(lambda g: math.hypot(*g), scaled)), 4)
        self.assertLess(math.hypot(*combined), 4)
        labels = self.labels(STEMS[0])
        self.assertEqual([labels['284', y] for y in ('149', '218')], ['4', '1'])
        self.assertEqual([labels['594', y] for y in ('149', '218')], ['1', '3'])
        self.assertEqual(labels['400', '298'], '(1, 3)')
        bars = {(e.get('x'), e.get('y'), e.get('fill')): e.get('width') for e in self.root(STEMS[0], 'still').iter(NS+'rect')}
        self.assertEqual([bars[x, y, c] for x,y,c in [('68','132','#21678d'),('68','201','#087d70'),('380','132','#21678d'),('380','201','#087d70')]], ['192','48','48','144'])

    def test_complex(self):
        z = (3+4j, 3-4j)
        self.assertEqual([abs(v) for v in z], [5,5])
        labels = self.labels(STEMS[1])
        self.assertEqual([labels['400', y] for y in ('162','233')], ['5','5'])
        self.assertEqual([labels['572', y] for y in ('162','233')], ['+4','−4'])
        endpoints = [(int(e.get('x2')), int(e.get('y2'))) for e in self.root(STEMS[1], 'still').iter(NS+'line') if e.get('stroke-width') == '4']
        self.assertEqual(endpoints, [(162+24*3,191-24*4),(162+24*3,191+24*4)])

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
                    self.assertEqual((times[0], times[-1]), (0,1))
                    self.assertTrue(all(a < b for a,b in zip(times,times[1:])))
                    self.assertEqual(len(times), len(track.get('values').split(';')))
                    self.assertEqual((track.get('dur'), track.get('repeatCount')), ('12s','indefinite'))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1], ('script','foreignObject','image'))
                    self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))


if __name__ == '__main__':
    unittest.main()
