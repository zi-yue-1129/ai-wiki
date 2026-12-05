"""Check the SI worked examples against the reviewed SVG geometry."""
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = {'s': 'http://www.w3.org/2000/svg'}


def load(stem, suffix):
    return ET.parse(ASSETS / f'{stem}-{suffix}.svg').getroot()


def samples(element, attribute):
    node = element.find(f's:animate[@attributeName="{attribute}"]', NS)
    return [float(v) for v in node.get('values').split(';')]


class TestSIFollowup(unittest.TestCase):
    def test_finite_step_bias(self):
        stem = 'si-finite-step-bias'
        motion, still = (load(stem, s) for s in ('motion', 'still'))
        points = motion.findall('.//s:circle', NS)
        self.assertEqual(len(points), 2)
        self.assertEqual(samples(points[0], 'cx'), [75, 75, 495, 495])
        self.assertEqual(samples(points[0], 'cy'), [207, 207, 75, 75])
        self.assertEqual(samples(points[1], 'cx'), [75, 75, 495, 495])
        etas = [0] + [i / 20 for i in range(61)] + [3]
        curve = samples(points[1], 'cy')
        self.assertEqual(len(curve), len(etas))
        for eta, y in zip(etas, curve):
            actual_decrease = (1 - (1 - eta)**2) / 2
            self.assertAlmostEqual(y, 207 - 44 * actual_decrease, delta=0.006)
        self.assertEqual([float(p.get('cy')) for p in still.findall('.//s:circle', NS)], [75, 273])
        self.assertEqual((1 - (1 - 3)**2) / 2, -1.5)

    def test_momentum_credit(self):
        stem = 'si-momentum-credit'
        motion, still = (load(stem, s) for s in ('motion', 'still'))
        theta, velocity = 4, 0
        moving = [p for p in motion.findall('.//s:circle', NS) if p.find('s:animate', NS) is not None]
        bars = [r for r in still.findall('.//s:rect', NS) if r.get('height') == '20']
        self.assertEqual(len(moving), 3)
        self.assertEqual(len(bars), 3)
        for marker, bar in zip(moving, bars):
            gradient = theta
            velocity = 0.75 * velocity + gradient
            delta = -0.5 * velocity
            credit = -gradient * delta
            self.assertEqual(samples(marker, 'cx')[-1], 190 + 35 * (theta + delta))
            self.assertEqual(float(marker.get('cx')), 190 + 35 * theta)
            self.assertEqual(float(bar.get('width')), 19 * abs(credit))
            self.assertEqual(float(bar.get('x')), 430 + min(0, credit) * 19)
            theta += delta
        self.assertEqual(theta, -2.125)
        self.assertEqual(credit, -0.8125)


if __name__ == '__main__':
    unittest.main()
