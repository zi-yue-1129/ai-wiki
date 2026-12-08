"""Independent checks of normalized herding and prototype refresh teaching assets."""
from pathlib import Path
from math import cos, sin, radians, hypot, dist
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'docs/assets/concept-animations'
if not ASSETS.is_dir():  # standalone QA copy
    ASSETS = Path(__file__).resolve().parent
NS = '{http://www.w3.org/2000/svg}'


def root(stem, kind):
    return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot()


def unit(a):
    return cos(radians(a)), sin(radians(a))


def normalized(v):
    return tuple(x / hypot(*v) for x in v)


class IcaRLGeometry(unittest.TestCase):
    def test_herding(self):
        vectors = dict(zip('ABCDE', map(unit, [-60, -20, 10, 50, 75])))
        mu = normalized(tuple(map(sum, zip(*vectors.values()))))
        picked = []
        s = (0, 0)
        svg = root('icarl-herding-prefix', 'motion')
        group = svg.find(NS + 'g')
        stages = [g for g in group.findall(NS + 'g') if g.find(NS + 'animate') is not None]
        self.assertEqual(len(stages), 3)
        for stage, expected in zip(stages, 'CBD'):
            errors = {k: dist(mu, normalized(tuple(a+b for a,b in zip(s,v))))
                      for k,v in vectors.items() if k not in picked}
            winner = min(errors, key=errors.get)
            self.assertEqual(winner, expected)
            for k, d in errors.items():
                y = 105 + 39 * 'ABCDE'.index(k)
                vals = [t.text for t in stage.findall(NS+'text') if t.get('x') == '614' and int(t.get('y')) == y]
                self.assertEqual(vals, [f'{d:.3f}'])
            picked.append(winner)
            s = tuple(a+b for a,b in zip(s,vectors[winner]))
        self.assertEqual(picked, list('CBD'))
        still = root('icarl-herding-prefix', 'still')
        slots = [t.text for t in still.iter(NS+'text') if t.get('y') == '316' and t.get('fill') == '#fff']
        self.assertEqual(slots, picked)

    def test_prototype_refresh(self):
        q = unit(100)
        for angles, expected in [((0,90), 'B'), ((80,170), 'A')]:
            sims = [sum(a*b for a,b in zip(q,unit(x))) for x in angles]
            self.assertEqual('AB'[max(range(2),key=sims.__getitem__)], expected)
            still = root('icarl-refresh-prototypes', 'still')
            labels = [t.text for t in still.iter(NS+'text')]
            self.assertIn(f'cos A: {sims[0]:.3f}    cos B: {sims[1]:.3f}', labels)
            self.assertIn(f'Predict {expected}', labels)
        transforms = list(root('icarl-refresh-prototypes', 'motion').iter(NS+'animateTransform'))
        self.assertEqual(len(transforms), 4)
        for track in transforms:
            self.assertEqual([float(v.split()[0]) for v in track.get('values').split(';')], [0,0,-80,-80])


if __name__ == '__main__':
    unittest.main()
