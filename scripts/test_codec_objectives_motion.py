"""Check the paper's scalar hinge and relative feature-matching examples."""
from pathlib import Path
from xml.etree import ElementTree as ET
from fractions import Fraction
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-hinge-margins', 'codec-relative-feature-match')

class CodecObjectivesMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def test_hinge(self):
        scores = range(-2, 3)
        self.assertEqual([max(0, 1-s) for s in scores], [3, 2, 1, 0, 0])
        self.assertEqual([max(0, 1+s) for s in scores], [0, 0, 1, 2, 3])
        root = self.root(STEMS[0], 'still')
        paths = {e.get('d') for e in root.iter(NS+'path') if e.get('stroke-width') == '3'}
        self.assertEqual(paths, {'M64 116L229 248', 'M229 248L284 248', 'M64 248L119 248', 'M119 248L284 116', 'M366 116L531 248', 'M531 248L586 248'})
        for c in self.root(STEMS[0], 'motion').findall('.//'+NS+'g[@class="motion"]/'+NS+'circle'):
            tracks = {a.get('attributeName'): a for a in c.iter(NS+'animate')}
            offset = 366 if c.get('fill') == '#087d70' else 64
            for x,y in zip(tracks['cx'].get('values').split(';'), tracks['cy'].get('values').split(';')):
                score = (float(x)-offset)/55-2
                loss = max(0, 1+score) if c.get('fill') == '#a95516' else max(0, 1-score)
                self.assertAlmostEqual(float(y), 248-44*loss)

    def test_relative_feature(self):
        pairs = [(4,3),(2,1)]
        ratios = [Fraction(abs(r-f),abs(r)) for r,f in pairs]
        self.assertEqual(ratios, [Fraction(1,4), Fraction(1,2)])
        self.assertEqual(sum(ratios)/2, Fraction(3,8))
        root = self.root(STEMS[1], 'still')
        labels = {e.text for e in root.iter(NS+'text')}
        self.assertTrue({'1 / 4 = 0.25','1 / 2 = 0.50','Mean = 0.375'} <= labels)
        bars = {(e.get('y'),e.get('fill')): int(e.get('width')) for e in root.iter(NS+'rect') if e.get('x')=='72'}
        for i,(r,f) in enumerate(pairs):
            self.assertEqual(bars[str(110+89*i),'#21678d'],44*r)
            self.assertEqual(bars[str(137+89*i),'#087d70'],44*f)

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
                    self.assertEqual((a.get('dur'),a.get('repeatCount')),('12s','indefinite'))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1],('script','image','foreignObject'))
                    self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
