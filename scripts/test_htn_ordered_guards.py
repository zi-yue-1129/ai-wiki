"""Synthetic state-dependent HTN refinement and partial-order checks."""
import itertools
import unittest


def ordered_plan(tasks, state):
    """Tiny totally ordered, forward-state HTN example, not a SHOP2 implementation."""
    if not tasks:
        return ()
    head, *tail = tasks
    if head == 'Deliver':
        return ordered_plan(['Load', 'Travel', 'Unload'] + tail, state)
    if head == 'Travel':
        if state != ('A', 'truck'):
            return None
        return ordered_plan(['Drive AB', 'Drive BC'] + tail, state)
    truck, package = state
    if head == 'Load' and truck == package:
        successor = (truck, 'truck')
    elif head in ('Drive AB', 'Drive BC') and truck == head[-2]:
        successor = (head[-1], package)
    elif head == 'Unload' and package == 'truck':
        successor = (truck, truck)
    else:
        return None
    suffix = ordered_plan(tail, successor)
    return None if suffix is None else (head,) + suffix


def respects_order(sequence, constraints):
    position = {task: i for i, task in enumerate(sequence)}
    return all(position[a] < position[b] for a, b in constraints)


class TestHTNOrderedGuards(unittest.TestCase):
    def test_method_guard_uses_updated_state(self):
        # Travel requires loaded cargo, false initially but true after Load.
        self.assertIsNone(ordered_plan(['Travel'], ('A', 'A')))
        self.assertEqual(ordered_plan(['Deliver'], ('A', 'A')),
                         ('Load', 'Drive AB', 'Drive BC', 'Unload'))

    def test_partial_order_allows_multiple_linearizations(self):
        tasks = ('Pack', 'Label', 'Dispatch')
        constraints = (('Pack', 'Dispatch'), ('Label', 'Dispatch'))
        valid = {p for p in itertools.permutations(tasks) if respects_order(p, constraints)}
        self.assertEqual(valid, {('Pack', 'Label', 'Dispatch'),
                                 ('Label', 'Pack', 'Dispatch')})
        # Order constraints alone do not establish action applicability.
        self.assertIsNone(ordered_plan(['Unload'], ('A', 'A')))


if __name__ == '__main__':
    unittest.main()
