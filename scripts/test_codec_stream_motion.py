"""Check interval subdivision and normalized overlap-add teaching examples."""
from fractions import Fraction as F
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-entropy-interval', 'codec-overlap-add')

class CodecStreamMotion(unittest.TestCase):
    def test_interval(self):
        low, high = F(0), F(1)
        for a, b in ((F(0), F(1,2)), (F(1,4), F(3,4))):
            width = high-low
            low, high = low+width*a, low+width*b
        self.assertEqual((low, high, high-low), (F(1,8), F(3,8), F(1,4)))
        root = ET.parse(ASSETS / f'{STEMS[0]}-still.svg').getroot()
        labels = {(int(e.get('x')), int(e.get('y'))): e.text for e in root.iter(NS+'text')}
        self.assertEqual([labels[x,274] for x in (100,160,280,340)], ['0','0.125','0.375','0.5'])
        self.assertEqual(labels[340,317], '[0.125, 0.375)    width = 0.25')

    def test_overlap(self):
        root = ET.parse(ASSETS / f'{STEMS[1]}-still.svg').getroot()
        labels = {(int(e.get('x')), int(e.get('y'))): e.text for e in root.iter(NS+'text')}
        points = {(int(e.get('cx')), int(e.get('cy'))) for e in root.iter(NS+'circle')}
        for i in range(1,5):
            a, b = 5-i, i
            y = F(a*0+b*1,a+b)
            x = 158+125*(i-1)
            self.assertEqual(labels[x,320-14*i-13], f'{float(y):.1f}')
            self.assertIn((x,320-14*i), points)
            self.assertEqual(labels[x,106+10*a], f'{20*a}%')
            self.assertEqual(labels[x,106+20*a+10*b], f'{20*b}%')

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
