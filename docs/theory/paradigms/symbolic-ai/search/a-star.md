---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/search
tags:
  - search
  - heuristic search
  - optimal search
aliases:
  - A*
  - A-star
  - A 星搜尋
  - A* 搜尋
---

# A\* Search

A\* is a best-first search algorithm that orders nodes by \(f(n)=g(n)+h(n)\), the cost so far plus an estimate of the cost remaining. With an admissible heuristic it returns an optimal path when graph search permits reopening on cost improvements. Part of [Search algorithms](index.md).

## Overview

Uniform-cost search finds optimal paths but ignores the goal, so it expands many unhelpful nodes. Greedy best-first search follows the heuristic toward the goal, which is fast but can return poor paths. A\* combines the two: \(g\) keeps the path cost honest, and \(h\) pulls the search toward the goal.

## Key concepts

- **\(g(n)\)**: the cost of the cheapest path found so far from the start to node \(n\).
- **\(h(n)\)**: a heuristic estimate of the cost from \(n\) to the goal.
- **Admissibility**: \(h(n)\le h^*(n)\) for the true optimal remaining cost \(h^*(n)\). For graph search, optimality also requires handling improved paths to previously expanded nodes.
- **Consistency**: \(h(n)\le c(n,n')+h(n')\) for every edge. A consistent heuristic is admissible, and it guarantees that each node is expanded at most once.

## How it works

A\* keeps a priority queue of frontier nodes ordered by \(f\). It repeatedly removes the node with the lowest \(f\), expands it, and updates the \(g\) value of each successor if a cheaper path is found. It stops when the goal is removed from the queue. With an admissible heuristic, nonnegative edge costs, and h(goal) = 0, the goal popped from OPEN is optimal on a finite graph if improvements to CLOSED nodes reopen them. When \(h\equiv 0\), A\* reduces to uniform-cost search, and when \(h\) is only a guess, it is no longer guaranteed to be optimal.

### Animated walkthrough: frontier priority and the goal pop

![A-star animation: the OPEN queue prioritises the lowest f-score and finds the S–B–D–G path.](../../../../assets/concept-animations/astar-frontier-motion.svg)

[Static final-state diagram for GitHub](../../../../assets/concept-animations/astar-frontier-still.svg)

The four phases show **S** entering OPEN with \(f=0+5=5\); expanding S to enqueue **B** with \(f=1+4=5\) and **A** with \(f=2+5=7\); expanding B to enqueue **D** with \(f=3+2=5\); then expanding D and **popping G** with \(f=g=5\). The highlighted path is **S → B → D → G**, with edge costs \(1+2+2=5\). A remains in OPEN with \(f=7\) when the goal is removed. The heuristic values shown are **consistent and admissible for this particular graph**; the example is not a measured benchmark. The highlight indicates discovered paths, not that every visible node was expanded.

On the MkDocs site, use the animation's **Play/Pause** control (including keyboard activation); GitHub readers can open the static final-state diagram. This original **CC BY-SA 4.0** teaching visual follows the A\* procedure in Hart, Nilsson and Raphael (1968), cited below.

### Animated counterexample: reopening a closed node

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/astar-reopen-still.svg" data-still-src="../../../../assets/concept-animations/astar-reopen-still.svg" data-motion-src="../../../../assets/concept-animations/astar-reopen-motion.svg" alt="A-star with admissible but inconsistent heuristic reopens A at lower cost and reaches G with cost five rather than six." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub static preview](../../../../assets/concept-animations/astar-reopen-still.svg)

Consider the directed graph with positive edge costs \(S\to A=3\), \(S\to B=1\), \(B\to A=1\), and \(A\to G=3\). The heuristic is \(h(S)=h(A)=h(G)=0\) and \(h(B)=4\). It never overestimates the remaining cost, but violates consistency on \(B\to A\), since \(4>1+0\).

After popping S, A is popped with \(f=3\) and G is inserted with \(f=6\). B is then popped with \(f=5\), discovering a cheaper route to A with \(g=2\). The moving marker shows this relaxation; A must be reopened and its outgoing edge relaxed again. The right-hand trace shows the popped node and the OPEN queue's resulting f-scores. G is finally popped at cost **5**, along S → B → A → G. If the implementation discards all improvements to CLOSED nodes, it returns **6** instead. This is a graph-search counterexample, not a contradiction of A* optimality with a correct reopening policy. See Dechter and Pearl (1985) in the existing References.

On MkDocs, use **Play/Pause** (keyboard Enter/Space supported) for the 12-second loop; on narrow screens, focus and scroll the figure horizontally. Reduced-motion users receive the same still fallback. All values are illustrative, not measured model or search performance. Original **CC BY-SA 4.0** teaching visual.

## Variants

- **Weighted A\*** uses \(f=g+w\,h\) with \(w>1\). It expands fewer nodes, but the path can be up to \(w\) times the optimal cost.
- **[IDA\*](ida-star.md)** repeats depth-first searches with an increasing \(f\)-bound. It uses memory linear in the depth, which makes it practical when storing the whole frontier is impossible. Korf (1985) introduced it.
- **Anytime variants** find a first solution quickly and then improve it as time allows.

## Results and limits

- With an admissible heuristic and reopening when needed, A\* is optimal, and with a consistent one it is also optimally efficient among algorithms that use the same heuristic (Dechter & Pearl, 1985).
- Its memory use is the main limit. It stores the whole frontier, so the memory grows exponentially with depth in the worst case.
- The quality of \(h\) determines the speed. A weak heuristic makes A\* behave like uniform-cost search.
- Finding a good heuristic for a new problem is usually the hardest part of applying A\*.

## Applications

- **Path planning**: shortest routes on road networks and grid maps, including robot navigation.
- **Puzzles**: sliding-tile puzzles with the Manhattan distance heuristic.
- **Planning**: heuristic state-space search in classical planning. Helmert (2006) contrasts relaxation-based heuristics with the causal-graph heuristic used by Fast Downward.

## Open questions

- Learning admissible heuristics from data is possible, but guaranteeing admissibility for a learned heuristic is hard.
- Memory-bounded variants trade time for memory, and choosing the trade-off for a given problem is still largely empirical.

## References

### Seminal papers

- Hart, P. E., Nilsson, N. J. & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions on Systems Science and Cybernetics* 4(2), 100–107. https://doi.org/10.1109/TSSC.1968.300136 — Defines A\* and proves that an admissible heuristic yields optimal paths.
- Korf, R. E. (1985). Depth-first iterative-deepening: an optimal admissible tree search. *Artificial Intelligence* 27(1), 97–109. https://doi.org/10.1016/0004-3702(85)90084-0 — Introduces IDA\*, a memory-efficient optimal search.
- Dechter, R. & Pearl, J. (1985). Generalized best-first search strategies and the optimality of A\*. *Journal of the ACM* 32(3), 505–536. https://doi.org/10.1145/3828.3830 — Analyses best-first search strategies and gives the optimality results for A\* with admissible heuristics.

### Surveys and textbooks

- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — Textbook treatment of A\* with admissible and consistent heuristics.
- Helmert, M. (2006). The Fast Downward planning system. *Journal of Artificial Intelligence Research* 26, 191–246. https://doi.org/10.1613/jair.1705 — Describes the Fast Downward planner and its causal graph heuristic, which is derived from the causal structure of the planning task.
- Hoffmann, J. & Nebel, B. (2001). The FF planning system: fast plan generation through heuristic search. *Journal of Artificial Intelligence Research* 14, 253–302. https://doi.org/10.1613/jair.855 — Heuristic search planner whose heuristic is the length of a relaxed plan.
