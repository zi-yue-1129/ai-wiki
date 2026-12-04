from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = '{http://www.w3.org/2000/svg}'


def read(stem, kind):
    return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()


class MamlMotion(unittest.TestCase):
    def test_chain_rule(self):
        theta, alpha, beta = 0, .75, 1
        adapted = theta - alpha * 2 * (theta + 2)
        jac = 1 - alpha * 2
        query = adapted + 4
        full = query * jac
        self.assertEqual((adapted, jac, query, full), (-3, -.5, 1, -.5))
        self.assertEqual((theta - beta * full, theta - beta * query), (.5, -1))
        stem = 'maml-chain-rule-sign'
        motion, still = read(stem, 'motion'), read(stem, 'still')
        stages = [g for g in motion.findall(NS + 'g') if g.get('class') == 'sequence']
        self.assertEqual(len(stages), 3)
        self.assertEqual([g.find(NS + 'animate').get('keyTimes') for g in stages],
                         ['0;0.2;0.999;1', '0;0.42;0.999;1', '0;0.64;0.999;1'])
        for g in stages:
            self.assertEqual(g.find(NS + 'animate').get('values'), '0;1;1;0')
        texts = [t.text for t in still.iter(NS + 'text')]
        for label in ('θ′ = −3', '+1', '−0.5', 'FOMAML  −1', 'Full  +0.5'):
            self.assertIn(label, texts)
        self.assertEqual(texts.count('−0.5'), 2)
        self.assertFalse(list(still.iter(NS + 'animate')))

    def test_objective_scan(self):
        alpha = .25
        tasks = [(-2, 1), (2, 3)]
        def loss(x, adapted):
            return sum(.5 * h * ((1-alpha*h) if adapted else 1)**2 * (x-t)**2 for t,h in tasks)
        def optimum(adapted):
            weights = [h * ((1-alpha*h) if adapted else 1)**2 for _,h in tasks]
            return sum(w*t for w,(t,_) in zip(weights,tasks)) / sum(weights)
        self.assertEqual((optimum(False), optimum(True)), (1, -1))
        self.assertEqual((loss(1, True), loss(-1, True)), (2.625, 1.125))
        stem = 'maml-post-adaptation-objective'
        motion, still = read(stem, 'motion'), read(stem, 'still')
        curves = [p for p in still.iter(NS+'path') if p.get('d', '').count('L') == 80]
        dots = [c for c in motion.iter(NS+'circle') if c.get('class') == 'moving']
        self.assertEqual((len(curves), len(dots)), (2, 2))
        for i, (curve, dot) in enumerate(zip(curves, dots)):
            x0, maximum = 55+312*i, (24,6)[i]
            def X(x): return x0 + 60*(x+2)
            def Y(x): return 278-192*loss(x, bool(i))/maximum
            points = re.findall(r'[ML]([\d.]+) ([\d.]+)', curve.get('d'))
            self.assertEqual(len(points), 81)
            for j,(x,y) in enumerate(points):
                theta = -2+j*.05
                self.assertAlmostEqual(float(x), X(theta), delta=.0051)
                self.assertAlmostEqual(float(y), Y(theta), delta=.0051)
            tracks = {a.get('attributeName'): a for a in dot.findall(NS+'animate')}
            self.assertEqual(set(tracks), {'cx', 'cy'})
            for attr, coord in [('cx',X),('cy',Y)]:
                values = list(map(float, tracks[attr].get('values').split(';')))
                self.assertEqual(len(values), 101)
                self.assertEqual(tracks[attr].get('keyTimes'), ';'.join(f'{j/100:.2f}' for j in range(101)))
                for j,v in enumerate(values):
                    theta = -2+4*min(j,100-j)/50
                    self.assertAlmostEqual(v, coord(theta), delta=.0051)
                self.assertEqual(values[0], values[-1])
        self.assertFalse(list(still.iter(NS+'animate')))


if __name__ == '__main__':
    unittest.main()
