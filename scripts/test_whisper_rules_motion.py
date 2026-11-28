from pathlib import Path
from fractions import Fraction
import unittest
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.is_dir():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'

class WhisperRulesMotion(unittest.TestCase):
    def root(self, stem, kind):
        return ET.parse(ASSETS / f'whisper-timestamp-{stem}-{kind}.svg').getroot()

    def test_structural_rules(self):
        # Use grid indices, not absolute vocabulary IDs. Only the illustrated
        # structural mask is reproduced; other logit filters are independent.
        prefixes = [[40, 'A'], [40, 'A', 50], [40, 'A', 50, 50]]
        candidates = [40, 50, 60, 'text', 'EOT']
        def allowed(prefix, candidate):
            last = isinstance(prefix[-1], int)
            penultimate = len(prefix) < 2 or isinstance(prefix[-2], int)
            if isinstance(candidate, int):
                if last and penultimate:
                    return False
                latest = max(t for t in prefix if isinstance(t, int))
                return candidate >= latest + (0 if last and not penultimate else 1)
            return not (candidate == 'text' and last and not penultimate)
        expected = [[allowed(p, c) for c in candidates] for p in prefixes]
        root = self.root('rules', 'still')
        for y, row in zip(['135', '208', '281'], expected):
            cells = [e.text for e in root.iter(NS+'text') if e.get('y') == y and e.text in ('✓', '×')]
            self.assertEqual(cells, ['✓' if ok else '×' for ok in row])
        self.assertEqual(expected, [[False, True, True, True, True], [False, True, True, False, True], [False, False, False, True, True]])

    def test_group_mass(self):
        p = [Fraction(n, 100) for n in (19, 17, 14, 30, 20)]
        mass = sum(p[:3]); self.assertEqual(sum(p), 1)
        self.assertGreater(mass, max(p[3:]))
        self.assertLess(max(p[:3]), max(p[3:]))
        self.assertEqual([x/mass for x in p[:3]], [Fraction(n, 100) for n in (38, 34, 28)])
        root = self.root('mass', 'still')
        self.assertEqual([e.text for e in root.iter(NS+'text') if e.get('x') == '502'], ['38%', '34%', '28%'])
        root = self.root('mass', 'motion')
        width = next(e for e in root.iter(NS+'animate') if e.get('attributeName') == 'width')
        self.assertEqual(width.get('calcMode'), 'discrete')
        self.assertEqual([Fraction(v) for v in width.get('values').split(';')], [Fraction(v) for v in ('0','0','64.6','64.6','122.4','122.4','170','170')])

    def test_assets(self):
        for stem in ('rules', 'mass'):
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
