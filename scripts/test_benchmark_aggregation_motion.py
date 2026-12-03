"""Verify illustrative counts, aggregation and exact-grid semantics."""
from fractions import Fraction
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/concept-animations'
NS = {'s': 'http://www.w3.org/2000/svg'}


def scene(stem, kind='motion'):
    return ET.parse(ASSETS / f'{stem}-{kind}.svg').getroot().find('s:g', NS)


def labels(group):
    return [node.text for node in group.findall('s:text', NS)]


class BenchmarkAggregationMotion(unittest.TestCase):
    def test_mmlu_rank_reversal(self):
        stem = 'mmlu-aggregation-reversal'
        canvas = scene(stem)
        groups = canvas.findall('s:g', NS)
        tiles = [g for g in groups if labels(g) in (['0'], ['1'])]
        self.assertEqual(len(tiles), 16)
        models = [[int(labels(g)[0]) for g in tiles[i::2]] for i in range(2)]
        self.assertEqual([list(map(sum, (m[:2], m[2:]))) for m in models], [[2, 2], [0, 5]])
        states = [g for g in groups if len(labels(g)) == 6]
        self.assertEqual(len(states), 9)
        for j, group in enumerate(states):
            counts = [sum(m[:j]) for m in models]
            text = labels(group)
            self.assertEqual(text[:2], list(map(str, counts)))
            self.assertEqual(text[2::2], [f'{c / 8 * 100:.1f}%' for c in counts])
            values = group.find('s:animate', NS).get('values').split(';')
            self.assertEqual(values, ['1' if min(k, 8) == j else '0' for k in range(13)])
        pooled = [Fraction(sum(m), 8) for m in models]
        macro = [(Fraction(sum(m[:2]), 2) + Fraction(sum(m[2:]), 6)) / 2 for m in models]
        self.assertGreater(pooled[1], pooled[0])
        self.assertGreater(macro[0], macro[1])
        self.assertEqual(labels(states[-1])[3::2], [f'{float(v)*100:.1f}%' for v in macro])
        self.assertTrue(set(labels(states[-1])).issubset(labels(scene(stem, 'still'))))

    def test_arc_exact_grid(self):
        stem = 'arc-grid-exact-match'
        canvas = scene(stem)
        grids = []
        for x in (45, 255, 465):
            cells = [r for r in canvas.findall('s:rect', NS)
                     if int(r.get('x')) in (x, x + 40, x + 80) and r.get('width') == '37']
            self.assertEqual(len(cells), 9)
            grids.append([r.get('fill') for r in cells])
        target, *candidates = grids
        groups = canvas.findall('s:g', NS)
        states = [g for g in groups if len(labels(g)) == 2]
        self.assertEqual(len(states), 10)
        for j, group in enumerate(states):
            matches = [sum(a == b for a, b in zip(target[:j], c[:j])) for c in candidates]
            self.assertEqual(labels(group), [f'{m} / {j}' for m in matches])
            values = group.find('s:animate', NS).get('values').split(';')
            self.assertEqual(values, ['1' if min(k, 9) == j else '0' for k in range(13)])
        self.assertEqual(labels(states[-1]), ['8 / 9', '9 / 9'])
        score = [int(c == target) for c in candidates]
        self.assertEqual(score, [0, 1])
        self.assertEqual(labels(groups[-1]), ['Exact score', *map(str, score)])
        self.assertTrue(set(labels(states[-1]) + labels(groups[-1])).issubset(labels(scene(stem, 'still'))))


if __name__ == '__main__':
    unittest.main()
