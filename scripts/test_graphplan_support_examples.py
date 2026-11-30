"""Check the two schematic GraphPlan extraction examples."""
from itertools import product, combinations
import unittest


def supports(goals, achievers, mutex):
    return [choice for choice in product(*(achievers[g] for g in goals))
            if all(frozenset(pair) not in mutex for pair in combinations(choice, 2))]


class GraphplanSupportExamples(unittest.TestCase):
    def test_pairwise_compatible_but_no_joint_support(self):
        goals = ('A', 'B', 'C')
        achievers = {g: [(g, r) for r in (1, 2)] for g in goals}
        actions = sum(achievers.values(), [])
        mutex = {frozenset((a, b)) for a, b in combinations(actions, 2)
                 if a[1] == b[1]}
        for pair in combinations(goals, 2):
            self.assertEqual(len(supports(pair, achievers, mutex)), 2)
        self.assertEqual(supports(goals, achievers, mutex), [])

    def test_backtrack_to_compatible_support(self):
        achievers = {'p': ['A1', 'A2'], 'q': ['B1']}
        mutex = {frozenset(('A1', 'B1'))}
        self.assertEqual(supports(('p', 'q'), achievers, mutex), [('A2', 'B1')])


if __name__ == '__main__':
    unittest.main()
