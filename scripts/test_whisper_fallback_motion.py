from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'

class WhisperFallbackMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'whisper-{stem}-{kind}.svg').getroot()

    def test_retry(self):
        def retry(cr, logp, ns):
            return (cr > 2.4 or logp < -1) and not (ns > .6 and logp < -1)
        rows = [(3., -.5, .1), (1.8, -1.2, .1), (1.5, -.6, .1)]
        self.assertEqual([retry(*r) for r in rows], [True, True, False])
        self.assertFalse(retry(3., -1.2, .8))
        self.assertTrue(retry(3., -1., .8))
        self.assertFalse(retry(2.4, -1., .6))
        root = self.root('temperature-fallback', 'still')
        labels = [e.text for e in root.iter(NS+'text') if e.get('x') == '540']
        self.assertEqual(labels, ['Decision', 'Retry', 'Retry', 'Accept'])

    def test_skip(self):
        def skip(ns, logp):
            return ns > .6 and not logp > -1
        self.assertEqual([skip(.8, l) for l in (-1.6, -1., -.4)], [True, True, False])
        self.assertFalse(skip(.6, -1.6))
        self.assertFalse(skip(.4, -1.6))
        root = self.root('silence-gate', 'motion')
        a = next(e for e in root.iter(NS+'animate') if e.get('attributeName') == 'cx')
        self.assertEqual(list(map(int, a.get('values').split(';'))), [182, 182, 320, 320, 458, 458])
        for logp, x in [(-1.6,182),(-1,320),(-.4,458)]:
            self.assertAlmostEqual(90 + (logp + 2)*230, x)
        self.assertEqual(103 + (1-.6)*180, 175)

    def test_assets(self):
        for stem in ('temperature-fallback', 'silence-gate'):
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
