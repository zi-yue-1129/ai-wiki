"""Check scale and stride-length teaching examples."""
from pathlib import Path
from math import sqrt, ceil
from xml.etree import ElementTree as ET
import unittest

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'
STEMS = ('codec-segment-scale', 'codec-stride-trim')

class CodecLengthMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()

    def test_scale(self):
        samples = [(4,0),(0,-4),(4,0),(0,-4)]
        mono = [sum(pair)/2 for pair in samples]
        scale = sqrt(sum(x*x for x in mono)/len(mono))+1e-8
        labels = {(e.get('x'),e.get('y')):e.text for e in self.root(STEMS[0],'still').iter(NS+'text')}
        self.assertEqual(mono,[2,-2,2,-2])
        for i, pair in enumerate(samples):
            y = str(122+49*i)
            self.assertEqual(labels['320',y],str(int(mono[i])))
            self.assertEqual([labels[x,y] for x in ('508','562')],[str(round(v/scale)) for v in pair])
            for v in pair:
                self.assertAlmostEqual(v/scale*scale,v)
        self.assertEqual(labels['320','310'],'RMS = 2')

    def test_stride(self):
        length,k,s = 5,4,2
        fixed,extra = k-s,ceil(length/s)*s-length
        padded = fixed+length+extra
        frames = (padded-k)//s+1
        raw = (frames-1)*s+k
        self.assertEqual((fixed,extra,frames,raw,raw-fixed,raw-fixed-extra),(2,1,3,8,6,5))
        r = self.root(STEMS[1],'still')
        self.assertEqual([e.text for e in r.iter(NS+'text') if e.get('y')=='124'],['P','P','0','1','2','3','4','P'])
        self.assertEqual([e.text for e in r.iter(NS+'text') if e.get('y')=='303' and e.get('x')!='70'],['0','1','2','3','4','×','×','×'])
        a = next(e for e in self.root(STEMS[1],'motion').iter(NS+'animate') if e.get('attributeName')=='x')
        self.assertEqual(a.get('values'),'115;115;217;217;319;319')

    def test_assets(self):
        for stem in STEMS:
            for kind in ('motion','still'):
                root = self.root(stem,kind)
                self.assertEqual(root.get('viewBox'),'0 0 640 360')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids),len(set(ids)))
                tracks = list(root.iter(NS+'animate'))
                self.assertEqual(bool(tracks),kind=='motion')
                for a in tracks:
                    self.assertEqual(a.get('dur'),'12s')
                    self.assertEqual(a.get('repeatCount'),'indefinite')
                    ts = list(map(float,a.get('keyTimes').split(';')))
                    self.assertEqual((ts[0],ts[-1]),(0,1))
                    self.assertTrue(all(x<y for x,y in zip(ts,ts[1:])))
                    self.assertEqual(len(ts),len(a.get('values').split(';')))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1],('script','foreignObject','image'))
                    self.assertFalse(any(k.startswith('on') or 'href' in k for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
