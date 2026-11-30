"""Regression checks for nested prefix coverage and one k-means update."""
from pathlib import Path
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-prefix-training', 'codec-kmeans-init')

class CodecInitMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def test_prefix(self):
        depths = (1, 3, 2, 4)
        self.assertEqual([sum(n >= i for n in depths) for i in range(1, 5)], [4, 3, 2, 1])
        root = self.root(STEMS[0], 'motion')
        tracks = [a for a in root.iter(NS+'animate') if a.get('attributeName') == 'width']
        self.assertEqual(len(tracks), sum(depths))
        cells = [e for e in root.iter(NS+'rect') if e.find(NS+'animate[@attributeName="width"]') is not None]
        self.assertEqual([(int(e.get('x')), int(e.get('y'))) for e in cells],
                         [(178+80*j, 92+44*i) for i,n in enumerate(depths) for j in range(n)])

    def test_kmeans(self):
        samples, seeds = (0, 2, 6, 8), (0, 6)
        groups = [[x for x in samples if min(seeds,key=lambda q:(x-q)**2)==s] for s in seeds]
        means = [sum(g)/len(g) for g in groups]
        self.assertEqual(means, [1, 7])
        self.assertEqual([sum((x-c)**2 for g,c in zip(groups, centers) for x in g)
                          for centers in (seeds, means)], [8, 4])
        tracks = [a for a in self.root(STEMS[1], 'motion').iter(NS+'animate') if a.get('attributeName')=='x']
        self.assertEqual([list(map(int,a.get('values').split(';'))) for a in tracks],
                         [[88,88,144,144],[424,424,480,480]])

    def test_assets(self):
        for stem in STEMS:
            for kind in ('motion','still'):
                root = self.root(stem,kind)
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
                    self.assertEqual((a.get('dur'),a.get('repeatCount')),('12s','indefinite'))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1],('script','image','foreignObject'))
                    self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
