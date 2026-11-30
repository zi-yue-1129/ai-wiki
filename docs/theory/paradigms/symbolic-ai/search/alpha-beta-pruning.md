---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/search
tags:
  - search
  - game playing
  - adversarial search
aliases:
  - α–β 剪枝
  - Alpha-beta pruning
  - Minimax
  - 極小極大搜尋
---

# Alpha–Beta Pruning

Alpha–beta pruning is a way of computing the minimax value of a two-player game tree while skipping branches that cannot affect the result. It returns exactly the minimax value, with fewer nodes examined. Part of [Search algorithms](index.md).

## Overview

In a two-player zero-sum game, one player maximises the evaluation and the other minimises it. Minimax search evaluates the whole tree up to a fixed depth and backs values up through the max and min levels. Alpha–beta keeps two bounds during the search: \(\alpha\), the best value the maximiser can already guarantee, and \(\beta\), the best value the minimiser can already guarantee. When a branch cannot improve on these bounds, it is cut off.

## Key concepts

- **Minimax value**: the value of a node when both players play optimally to the search depth.
- **Alpha bound**: the lower bound on the maximising player's value at a node.
- **Beta bound**: the upper bound on the minimising player's value at a node.
- **Cutoff**: stopping the expansion of a node once \(\alpha \ge \beta\), because the rest of its children cannot change the result.

## How it works

The search is depth-first. At a maximising node, each child is searched with the current \(\alpha\) and \(\beta\), and \(\alpha\) is raised whenever a child returns a larger value. At a minimising node, \(\beta\) is lowered in the same way. When \(\alpha\ge\beta\), the remaining children are pruned. The returned value is the same as plain minimax, because pruned branches could not have changed it.

The number of leaves examined depends on move ordering. Searching the strongest moves first lets more branches be pruned.

### Animated example: when a branch can be skipped

![Alpha–beta pruning animation: left MIN returns three, root alpha becomes three, right MIN observes two, and its unvisited sibling is safely pruned.](../../../../assets/concept-animations/alpha-beta-cutoff-motion.svg)

[Static four-stage overview for GitHub](../../../../assets/concept-animations/alpha-beta-cutoff-still.svg)

Read the game tree **left to right**, with depth-first evaluation. The left MIN node receives leaf values **3** and **5**, returning **3**, so the root MAX node sets its lower bound to \(\alpha=3\). The first leaf of the right MIN node is **2**, making its current upper bound \(\beta=2\). Because \(\beta\le\alpha\), no value of the **unvisited** sibling can make this MIN subtree preferable to the left branch; the root result remains **3**. The crossed-out leaf is deliberately marked **?**, not a value known to the algorithm. All leaf values and search order are **illustrative, not measured game positions**.

On MkDocs, **Play/Pause** controls the eight-second animation. GitHub readers can open the static overview. This is an original **CC BY-SA 4.0** illustration of the standard alpha–beta procedure described by Knuth and Moore (1975), already cited below.

### Animated comparison: ordering changes the work, not the answer

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/alpha-beta-ordering-still.svg" data-still-src="../../../../assets/concept-animations/alpha-beta-ordering-still.svg" data-motion-src="../../../../assets/concept-animations/alpha-beta-ordering-motion.svg" alt="Two orders of the same MAX tree with three MIN groups: strong-first evaluates five leaves while weak-first evaluates nine; both return seven." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub static preview](../../../../assets/concept-animations/alpha-beta-ordering-still.svg)

The root is MAX; its three MIN children have leaves A = (7, 8, 9), B = (2, 4, 6), and C = (3, 5, 6). The order inside every group is unchanged. In the upper trace, A is evaluated first, raising root \(\alpha\) to 7. B's first leaf gives \(\beta=2\) and C's first gives \(\beta=3\); each is already at most 7, so the remaining leaves are skipped (orange crosses, not evaluated values). Only **5 of 9** leaves are evaluated.

The lower trace orders the root's children B → C → A. The root lower bound grows from 2 to 3 to 7; no cutoff occurs before the last leaf of any group. It evaluates **9 of 9** leaves. Both runs return the same exact minimax value, 7. The animation aligns the group slots for comparison, not wall-clock runtime; crossed slots represent skipped work. This example instantiates the standard alpha-beta procedure of Knuth and Moore (1975), cited below.

On MkDocs, use **Play/Pause** (keyboard Enter/Space supported) for the 12-second loop; on narrow screens, focus and scroll the figure horizontally. Reduced-motion users receive the same still fallback. All values are illustrative, not measured model or search performance. Original **CC BY-SA 4.0** teaching visual.

## Variants

- **Iterative deepening with alpha–beta** searches to increasing depths and reuses move-ordering information from shallower searches.
- **Principal variation search** searches the first child with a full window and the others with a null window, which saves work when ordering is good.
- **Quiescence search** extends the search at unstable positions, such as during captures in chess, to reduce the horizon effect.

## Results and limits

- Alpha–beta returns the minimax value. Its pruning does not change the answer.
- Its benefit depends on move ordering. Poor ordering removes little work.
- Plain depth limits cause the horizon effect, so quiescence or extra search is usually added.
- Alpha–beta needs a static evaluation function at the leaves, and designing it well is a large part of the engineering effort. Campbell et al. (2002) describe how Deep Blue combined alpha–beta search, implemented partly in hardware, with an evaluation function that was largely hand-tuned.

## Applications

- **Chess programs**: alpha–beta with a hand-designed evaluation drove the program Deep Blue (Campbell et al., 2002).
- **Board games**: checkers, Othello and similar games where the branching factor is moderate.
- **Teaching and benchmarks**: a standard example of adversarial search in AI courses.

## Open questions

- Learned evaluation functions can improve alpha–beta, but errors in the learned evaluation can compound with search depth.
- For games with very large branching factors, such as Go, alpha–beta is less effective than sampling-based search (Silver et al., 2016).

## References

### Seminal papers

- Shannon, C. E. (1950). XXII. Programming a computer for playing chess. *The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science* 41(314), 256–275. https://doi.org/10.1080/14786445008521796 — Early proposal of minimax search with a static evaluation function for chess.
- Knuth, D. E. & Moore, R. W. (1975). An analysis of alpha-beta pruning. *Artificial Intelligence* 6(4), 293–326. https://doi.org/10.1016/0004-3702(75)90019-3 — Analyses the pruning performance of alpha–beta.

### Surveys and textbooks

- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — Textbook treatment of minimax and alpha–beta.
- Campbell, M., Hoane, A. J. & Hsu, F.-h. (2002). Deep Blue. *Artificial Intelligence* 134(1–2), 57–83. https://doi.org/10.1016/S0004-3702(01)00129-1 — Describes an alpha–beta search system in practice.
- Browne, C. B. et al. (2012). A survey of Monte Carlo tree search methods. *IEEE Transactions on Computational Intelligence and AI in Games* 4(1), 1–43. https://doi.org/10.1109/TCIAIG.2012.2186810 — Compares alpha–beta with sampling-based search for games.
- Silver, D. et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature* 529(7587), 484–489. https://doi.org/10.1038/nature16961 — Compares tree search with learned evaluation in Go.
