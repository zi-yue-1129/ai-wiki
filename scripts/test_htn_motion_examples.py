"""Numerical/semantic checks for the synthetic ordered HTN examples."""
import unittest


METHODS = {
    'Deliver': ('Load', 'Travel', 'Unload'),
    'Travel': ('Drive AB', 'Drive BC'),
}


def expand(task):
    if task not in METHODS:
        return (task,)
    return tuple(action for subtask in METHODS[task] for action in expand(subtask))


def simulate(plan, initial=('A', 'A'), roads=frozenset({'AB', 'BC'})):
    """State = (truck location, package location); 'truck' means loaded."""
    truck, package = initial
    accepted = []
    for action in plan:
        if action == 'Load' and truck == package:
            package = 'truck'
        elif action.startswith('Drive ') and action[-2:] in roads and truck == action[-2]:
            truck = action[-1]
        elif action == 'Unload' and package == 'truck':
            package = truck
        else:
            return None, tuple(accepted), (truck, package)
        accepted.append(action)
    return (truck, package), tuple(accepted), (truck, package)


class TestHTNMotionExamples(unittest.TestCase):
    def test_ordered_decomposition(self):
        plan = expand('Deliver')
        self.assertEqual(plan, ('Load', 'Drive AB', 'Drive BC', 'Unload'))
        self.assertEqual(simulate(plan)[0], ('C', 'C'))

    def test_method_backtracking(self):
        checkpoint = ('A', 'A')
        failed, prefix, provisional = simulate(('Load', 'Drive AC', 'Unload'), checkpoint)
        self.assertIsNone(failed)
        self.assertEqual(prefix, ('Load',))
        self.assertEqual(provisional, ('A', 'truck'))
        # Reusing the failed state makes the alternate method's Load fail.
        self.assertIsNone(simulate(expand('Deliver'), provisional)[0])
        result, plan, _ = simulate(expand('Deliver'), checkpoint)
        self.assertEqual(result, ('C', 'C'))
        self.assertEqual(plan, ('Load', 'Drive AB', 'Drive BC', 'Unload'))


if __name__ == '__main__':
    unittest.main()
