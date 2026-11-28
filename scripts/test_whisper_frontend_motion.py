from pathlib import Path
import math
import unittest
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'

class WhisperFrontendMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'whisper-{stem}-{kind}.svg').getroot()

    def test_projection(self):
        power = (4, 2, 6)
        weights = ((1, .5, 0), (0, .5, 1))
        self.assertEqual([sum(p*w for p,w in zip(power,row)) for row in weights], [5, 7])
        r = self.root('mel-projection', 'still')
        self.assertEqual([e.text for e in r.iter(NS+'text') if e.get('x') == '530'][1:], ['5', '7'])
        r = self.root('mel-projection', 'motion')
        self.assertEqual([a.get('values') for a in r.iter(NS+'animate') if a.get('attributeName') == 'cy'], ['116;116;129;129', '193;193;129;129', '193;193;257;257', '270;270;257;257'])

    def test_floor(self):
        log = [math.log10(max(v, 1e-10)) for v in (1, 1e-5, 1e-10)]
        clipped = [max(v, max(log)-8) for v in log]
        self.assertEqual(clipped, [0, -5, -8])
        self.assertEqual([(v+4)/4 for v in clipped], [1, -.25, -1])
        r = self.root('log-mel-floor', 'still')
        self.assertEqual([e.text for e in r.iter(NS+'text') if e.get('x') == '555'][1:], ['0', '−5', '−8'])
        r = self.root('log-mel-floor', 'motion')
        a = next(e for e in r.iter(NS+'animate') if e.get('attributeName') == 'cx')
        self.assertEqual(a.get('values'), '150;150;216;216')

    def test_assets(self):
        for stem in ('mel-projection', 'log-mel-floor'):
            for kind in ('motion', 'still'):
                r = self.root(stem, kind)
                self.assertEqual(r.get('viewBox'), '0 0 640 360')
                ids = [e.get('id') for e in r.iter() if e.get('id')]
                self.assertEqual(len(ids), len(set(ids)))
                animations = list(r.iter(NS+'animate'))
                self.assertEqual(bool(animations), kind == 'motion')
                for a in animations:
                    self.assertEqual(a.get('dur'), '12s')
                    self.assertEqual(a.get('repeatCount'), 'indefinite')
                    ts = list(map(float, a.get('keyTimes').split(';')))
                    self.assertEqual(ts, sorted(ts))
                    self.assertEqual((ts[0], ts[-1]), (0, 1))
                    self.assertEqual(len(ts), len(a.get('values').split(';')))
                for e in r.iter():
                    self.assertNotIn(e.tag.split('}')[-1], ('script', 'foreignObject', 'image'))
                    self.assertFalse(any(k.startswith('on') or k.endswith('href') for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
