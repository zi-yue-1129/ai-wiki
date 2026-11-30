from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'

class WhisperCacheMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'whisper-{stem}-{kind}.svg').getroot()

    def test_cache_lengths(self):
        root = self.root('self-cross-cache', 'still')
        labels = {(e.get('x'), e.get('y')): e.text for e in root.iter(NS+'text')}
        prefix = ['P', 'A']
        for i, extra in enumerate([[], ['B'], ['C']]):
            prefix += extra
            x = 132 + 160*i
            self.assertEqual(labels[str(x+64), '190'], f'{len(prefix)} positions')
            self.assertEqual([labels[str(x+34*j+15.5), '154'] for j in range(len(prefix))], prefix)
            self.assertEqual([labels[str(x+34*j+15.5), '240'] for j in range(4)], list('0123'))
        motion = self.root('self-cross-cache', 'motion')
        self.assertEqual(len(list(motion.iter(NS+'animateMotion'))), 2)

    def test_beam_gather(self):
        old = ['P A', 'P B', 'P C']
        indices = [2, 0, 0]
        root = self.root('beam-cache-gather', 'still')
        labels = {(e.get('x'), e.get('y')): e.text for e in root.iter(NS+'text')}
        for i, y in enumerate([112, 183, 254]):
            self.assertEqual(labels['473', str(y+25)], old[indices[i]])
            self.assertEqual(labels['588', str(y+25)], ['Z','X','Y'][i])
        motion = self.root('beam-cache-gather', 'motion')
        self.assertEqual([e.get('path') for e in motion.iter(NS+'animateMotion')], [
            'M176 273C270 273 316 131 410 131',
            'M176 131C270 131 316 202 410 202',
            'M176 131C270 131 316 273 410 273'])

    def test_assets(self):
        for stem in ('self-cross-cache', 'beam-cache-gather'):
            for kind in ('motion', 'still'):
                root = self.root(stem, kind)
                self.assertEqual(root.get('viewBox'), '0 0 640 360')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids), len(set(ids)))
                animations = [e for e in root.iter() if e.tag in (NS+'animate', NS+'animateMotion')]
                self.assertEqual(bool(animations), kind == 'motion')
                for a in animations:
                    self.assertEqual(a.get('dur'), '12s')
                    self.assertEqual(a.get('repeatCount'), 'indefinite')
                    ts = list(map(float, a.get('keyTimes').split(';')))
                    self.assertEqual(ts, sorted(ts))
                    self.assertEqual((ts[0], ts[-1]), (0, 1))
                    values = a.get('values') or a.get('keyPoints')
                    self.assertEqual(len(ts), len(values.split(';')))
                for e in root.iter():
                    self.assertNotIn(e.tag.split('}')[-1], ('script','foreignObject','image'))
                    self.assertFalse(any(k.startswith('on') or k.endswith('href') for k in e.attrib))

if __name__ == '__main__':
    unittest.main()
