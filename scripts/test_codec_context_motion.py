import unittest
from fractions import Fraction
from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
if not ASSETS.exists():
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'


class CodecContextMotion(unittest.TestCase):
    def test_causal_context(self):
        root = ET.parse(ASSETS / 'codec-causal-context-motion.svg').getroot()
        groups = [g for g in root.findall(NS + 'g') if g.get('class') == 'motion']
        rects = [e for e in groups[0].iter(NS + 'rect') if e.get('width') == '230' and e.get('height') == '56']
        dots = list(groups[0].iter(NS + 'circle'))
        self.assertEqual(len(rects), 2)
        self.assertEqual(len(dots), 2)
        times = [2, 2, 3, 3, 4, 4, 4]
        for e, offset in zip(rects, [-2, -1]):
            values = [int(x) for x in e.find(NS + 'animate').get('values').split(';')]
            self.assertEqual(values, [95 + 80 * (t + offset) for t in times])
        for dot in dots:
            self.assertEqual([int(x) for x in dot.find(NS + 'animate').get('values').split(';')], [130 + 80*t for t in times])
        for t in [2, 3, 4]:
            self.assertEqual(max(range(t-2, t+1)), t)
            self.assertEqual(max(range(t-1, t+2)), t+1)

    def test_laplace_counts(self):
        counts = [0, 2, 6]
        total = sum(counts)
        smoothed = [Fraction(total * (c+1), total+3) for c in counts]
        self.assertEqual(smoothed, [Fraction(8, 11), Fraction(24, 11), Fraction(56, 11)])
        self.assertEqual(sum(smoothed), total)
        root = ET.parse(ASSETS / 'codec-laplace-counts-still.svg').getroot()
        bars = [e for e in root.iter(NS + 'rect') if e.get('y') == '204' and e.get('fill') != 'none']
        self.assertEqual(len(bars), 3)
        for i, e in enumerate(bars):
            self.assertAlmostEqual(float(e.get('width')), float(60*smoothed[i]), places=3)
            self.assertAlmostEqual(float(e.get('x')), float(80+60*sum(smoothed[:i])), places=3)

    def test_assets(self):
        for stem in ['codec-causal-context', 'codec-laplace-counts']:
            for suffix in ['motion', 'still']:
                root = ET.parse(ASSETS / f'{stem}-{suffix}.svg').getroot()
                self.assertEqual(root.get('viewBox'), '0 0 640 360')
                ids = [e.get('id') for e in root.iter() if e.get('id')]
                self.assertEqual(len(ids), len(set(ids)))
                self.assertFalse(any(e.tag in {NS+'script', NS+'foreignObject', NS+'image'} for e in root.iter()))
                animations = list(root.iter(NS+'animate'))
                self.assertEqual(bool(animations), suffix == 'motion')
                for a in animations:
                    self.assertEqual(a.get('dur'), '10s')
                    self.assertEqual(a.get('repeatCount'), 'indefinite')


if __name__ == '__main__':
    unittest.main()
