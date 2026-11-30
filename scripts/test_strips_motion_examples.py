"""Independent semantic checks for the six STRIPS teaching-motion examples."""
from dataclasses import dataclass
from heapq import heappop, heappush
from itertools import count
import unittest


@dataclass(frozen=True)
class Action:
    name: str
    pre: frozenset
    add: frozenset
    delete: frozenset = frozenset()
    cost: int = 1


def action(name, pre, add, delete=(), cost=1):
    return Action(name, frozenset(pre), frozenset(add), frozenset(delete), cost)


def optimal_cost(initial, goals, actions, relaxed=False):
    serial = count()
    queue = [(0, next(serial), frozenset(initial))]
    best = {frozenset(initial): 0}
    while queue:
        cost, _, state = heappop(queue)
        if cost != best[state]:
            continue
        if goals <= state:
            return cost
        for a in actions:
            if a.pre <= state:
                successor = (state if relaxed else state - a.delete) | a.add
                candidate = cost + a.cost
                if candidate < best.get(successor, float('inf')):
                    best[successor] = candidate
                    heappush(queue, (candidate, next(serial), successor))
    return float('inf')


def fact_costs(initial, actions, aggregate):
    distances = {p: 0 for p in initial}
    changed = True
    while changed:
        changed = False
        for a in actions:
            if a.pre <= distances.keys():
                candidate = a.cost + aggregate([distances[p] for p in a.pre])
                for p in a.add:
                    if candidate < distances.get(p, float('inf')):
                        distances[p] = candidate
                        changed = True
    return distances


def regression(goals, a):
    if not (a.add & goals) or a.delete & goals:
        return None
    return (goals - a.add) | a.pre


def helpful(state, subgoals, actions):
    return {a.name for a in actions if a.pre <= state and a.add & subgoals}


class StripsMotionExamples(unittest.TestCase):
    def test_delete_relaxation(self):
        actions = [action('Deliver', ['At A'], ['At B', 'Delivered'], ['At A']),
                   action('Return', ['At B'], ['At A'], ['At B'])]
        goals = {'At A', 'Delivered'}
        self.assertEqual(optimal_cost({'At A'}, goals, actions), 2)
        self.assertEqual(optimal_cost({'At A'}, goals, actions, relaxed=True), 1)

    def test_regression_filter(self):
        goals = {'At B', 'Power'}
        move = action('Move', ['At A'], ['At B'], ['At A'])
        fast = action('FastMove', ['At A'], ['At B'], ['At A', 'Power'])
        wait = action('Wait', [], [])
        self.assertEqual(regression(goals, move), {'At A', 'Power'})
        self.assertIsNone(regression(goals, fast))
        self.assertIsNone(regression(goals, wait))

    def test_alternative_achiever_cost(self):
        actions = [action('Direct', 'S', 'G', cost=5),
                   action('Prep', 'S', 'P', cost=1),
                   action('Finish', 'P', 'G', cost=2)]
        for order in (actions, list(reversed(actions))):
            self.assertEqual(fact_costs('S', order, lambda v: max(v, default=0)),
                             {'S': 0, 'P': 1, 'G': 3})
        self.assertEqual(optimal_cost('S', {'G'}, actions, relaxed=True), 3)

    def test_shared_cost_and_extracted_plan(self):
        prep = action('Prep', 'S', 'P')
        make_q = action('Make Q', 'P', 'Q')
        make_r = action('Make R', 'P', 'R')
        actions = [prep, make_q, make_r]
        goals = {'Q', 'R'}
        hmax = fact_costs('S', actions, lambda v: max(v, default=0))
        hadd = fact_costs('S', actions, sum)
        self.assertEqual(max(hmax[g] for g in goals), 2)
        self.assertEqual(sum(hadd[g] for g in goals), 4)
        self.assertEqual(optimal_cost('S', goals, actions, relaxed=True), 3)
        # Backward extraction merges the two references to P into one subgoal.
        self.assertEqual(make_q.pre | make_r.pre, {'P'})
        selected = [prep, make_q, make_r]
        state = frozenset('S')
        for a in selected:
            self.assertLessEqual(a.pre, state)
            state |= a.add
        self.assertLessEqual(goals, state)
        self.assertEqual(len(selected), 3)

    def test_helpful_includes_unselected_alternative(self):
        actions = [action('Prep A', 'S', 'P'), action('Prep B', 'S', 'P'),
                   action('Inspect', 'S', 'X'), action('Finish', 'P', 'G')]
        self.assertEqual(helpful({'S'}, {'P'}, actions), {'Prep A', 'Prep B'})
        self.assertNotIn('Finish', helpful({'S'}, {'G'}, actions))
        self.assertEqual(helpful({'S', 'P'}, {'G'}, actions), {'Finish'})


if __name__ == '__main__':
    unittest.main()
