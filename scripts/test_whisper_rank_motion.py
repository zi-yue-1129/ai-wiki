from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'

class WhisperRankMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'whisper-{stem}-{kind}.svg').getroot()

    def test_routing(self):
        candidates = [('A EOT', -2.0), ('B X', -2.2), ('B EOT', -2.4),
                      ('A Y', -2.6), ('A Z', -2.8), ('B Z', -3.0)]
        active, finished = [], []
        for seq, score in sorted(candidates, key=lambda x: -x[1]):
            (finished if seq.endswith('EOT') else active).append(seq)
            if len(active) == 2:
                break
        labels = {(e.get('x'), e.get('y')): e.text for e in self.root('beam-eot-routing', 'still').iter(NS+'text')}
        self.assertEqual([labels['493', y] for y in ('130','174')], finished)
        self.assertEqual([labels['493', y] for y in ('261','303')], active)
        self.assertEqual(labels['245','307'], 'Not scanned')

    def test_length_rank(self):
        scores, lengths = [-2, -3], [2, 4]
        normalized = [s/n for s,n in zip(scores,lengths)]
        self.assertEqual(max(range(2), key=scores.__getitem__), 0)
        self.assertEqual(max(range(2), key=normalized.__getitem__), 1)
        labels = {(e.get('x'), e.get('y')): e.text for e in self.root('final-length-rank', 'still').iter(NS+'text')}
        self.assertEqual([labels['542', y] for y in ('163','255')], [f'{v:.2f}'.replace('-', '−') for v in normalized])

    def test_assets(self):
        for stem in ('beam-eot-routing', 'final-length-rank'):
            for kind in ('motion', 'still'):
                root = self.root(stem, kind)
                self.assertEqual(root.get('viewBox'), '0 0 640 360')
                tracks = list(root.iter(NS+'animate'))
                self.assertEqual(bool(tracks), kind == 'motion')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids), len(set(ids)))
                for a in tracks:
                    self.assertEqual(a.get('dur'), '12s')
                    self.assertEqual(a.get('repeatCount'), 'indefinite')
                    ts = list(map(float, a.get('keyTimes').split(';')))
                    self.assertEqual(ts, sorted(ts))
                    self.assertEqual((ts[0], ts[-1]), (0, 1))
                    self.assertEqual(len(ts), len(a.get('values').split(';')))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1], ('script','foreignObject','image'))
                    self.assertFalse(any(k.startswith('on') or k.endswith('href') for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
