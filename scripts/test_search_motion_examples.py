"""Executable numerical checks for the two original search teaching examples."""
import heapq
import unittest


def astar(reopen):
    edges = {"S": [("A", 3), ("B", 1)], "A": [("G", 3)],
             "B": [("A", 1)], "G": []}
    h = {"S": 0, "A": 0, "B": 4, "G": 0}
    queue = [(0, "S", 0)]
    g = {"S": 0}
    closed = set()
    trace = []
    while queue:
        _, node, cost = heapq.heappop(queue)
        if cost != g[node] or node in closed:
            continue
        trace.append(node)
        if node == "G":
            return cost, trace
        closed.add(node)
        for successor, w in edges[node]:
            if successor in closed and not reopen:
                continue
            candidate = cost + w
            if candidate < g.get(successor, float("inf")):
                g[successor] = candidate
                closed.discard(successor)
                heapq.heappush(queue, (candidate + h[successor], successor, candidate))
    raise AssertionError("Goal not reached")


def alpha_beta(order):
    leaves = {"A": [7, 8, 9], "B": [2, 4, 6], "C": [3, 5, 6]}
    alpha = float("-inf")
    visited = 0
    for child in order:
        beta = float("inf")
        for value in leaves[child]:
            visited += 1
            beta = min(beta, value)
            if beta <= alpha:
                break
        alpha = max(alpha, beta)
    return alpha, visited


class SearchMotionExamples(unittest.TestCase):
    def test_reopening(self):
        self.assertEqual(astar(True), (5, ["S", "A", "B", "A", "G"]))
        self.assertEqual(astar(False), (6, ["S", "A", "B", "G"]))

    def test_ordering(self):
        self.assertEqual(alpha_beta("ABC"), (7, 5))
        self.assertEqual(alpha_beta("BCA"), (7, 9))


if __name__ == "__main__":
    unittest.main()
