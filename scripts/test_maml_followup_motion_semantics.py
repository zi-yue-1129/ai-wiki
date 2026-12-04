"""Check numerical examples against rendered SVG geometry and reveal order."""
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'


def read(stem, kind):
    return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()


def points(root, color):
    return [(float(n.get('cx')), float(n.get('cy'))) for n in root.iter(NS+'circle') if n.get('fill') == color]


def matvec(a, v):
    return tuple(sum(x*y for x, y in zip(row, v)) for row in a)


class MamlFollowupMotion(unittest.TestCase):
    def test_jacobian_order(self):
        j0 = ((.5, 0), (0, 1))
        j1 = ((.5, .5), (.5, .5))
        g = (2, 0)
        intermediate = matvec(j1, g)
        correct = matvec(j0, intermediate)
        wrong = matvec(j1, matvec(j0, g))
        self.assertEqual(correct, (.5, 1))
        self.assertEqual(wrong, (.5, .5))
        for kind in ('motion', 'still'):
            root = read('maml-jacobian-order', kind)
            for center, v, color in [(108, correct, '#2864a0'), (320, intermediate, '#087e78'), (532, g, '#ad6522')]:
                self.assertEqual(points(root, color), [(center+40*v[0], 205-40*v[1])])
            self.assertIn('Reversed: J₁ᵀ J₀ᵀ g = (0.5, 0.5)', ''.join(root.itertext()))
        motion = read('maml-jacobian-order', 'motion')
        self.assertEqual([a.get('keyTimes') for a in motion.iter(NS+'animate')], ['0;0.18;0.999;1', '0;0.42;0.999;1', '0;0.66;0.999;1'])

    def test_inner_step_losses(self):
        theta = [0.0]
        for _ in range(3):
            theta.append(theta[-1]-.5*(theta[-1]-2))
        support = [(t-2)**2/2 for t in theta]
        query = [(t-1)**2/2 for t in theta]
        self.assertTrue(all(a > b for a,b in zip(support,support[1:])))
        self.assertEqual(query.index(min(query)), 1)
        self.assertGreater(query[-1], query[1])
        for kind in ('motion', 'still'):
            root = read('maml-inner-step-overfit', kind)
            for off, values, scale, color in [(0,support,2,'#2864a0'), (310,query,.5,'#087e78')]:
                self.assertEqual(points(root,color), [(65+73*i+off,260-150*v/scale) for i,v in enumerate(values)])
        motion = read('maml-inner-step-overfit', 'motion')
        self.assertEqual([a.get('keyTimes') for a in motion.iter(NS+'animate')], ['0;0.2;0.999;1', '0;0.4;0.999;1', '0;0.6;0.999;1', '0;0.7;0.999;1'])


if __name__ == '__main__':
    unittest.main()
