"""Exact Boolean examples used in the DPLL first-UIP and root-conflict motion."""
from itertools import product
import unittest


def resolve(left, right, pivot):
    assert pivot in left and -pivot in right
    return (left - {pivot}) | (right - {-pivot})


def satisfied(clause, values):
    return any(values[abs(lit)] == (lit > 0) for lit in clause)


class ConflictExamples(unittest.TestCase):
    def test_first_uip_is_implied_not_decision(self):
        # A=1, B=2, U=3, C=4, D=5. X at level 2 is unrelated.
        reason_u = {-2, 3}
        reason_c = {-1, -3, 4}
        reason_d = {-3, 5}
        conflict = {-4, -5}
        learned = resolve(reason_d, conflict, 5)
        learned = resolve(reason_c, learned, 4)
        self.assertEqual(learned, {-1, -3})
        levels = {1: 1, 2: 3, 3: 3, 4: 3, 5: 3}
        self.assertEqual([lit for lit in learned if levels[abs(lit)] == 3], [-3])
        self.assertEqual(max(levels[abs(lit)] for lit in learned if lit != -3), 1)
        clauses = [reason_u, reason_c, reason_d, conflict]
        models = 0
        for bits in product([False, True], repeat=5):
            values = dict(enumerate(bits, 1))
            if all(satisfied(c, values) for c in clauses):
                models += 1
                self.assertTrue(satisfied(learned, values))
        self.assertGreater(models, 0)
        # Under A=true at the backjump target, the learned clause forces U=false.
        self.assertFalse(satisfied(learned, {1: True, 3: True}))
        self.assertTrue(satisfied(learned, {1: True, 3: False}))

    def test_root_conflict_refutes_formula(self):
        a, not_b, implication = {1}, {-2}, {-1, 2}
        derived = resolve(implication, not_b, 2)
        self.assertEqual(derived, {-1})
        self.assertEqual(resolve(a, derived, 1), set())
        for bits in product([False, True], repeat=2):
            values = dict(enumerate(bits, 1))
            self.assertFalse(all(satisfied(c, values) for c in [a, not_b, implication]))


if __name__ == '__main__':
    unittest.main()
