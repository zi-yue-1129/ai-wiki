---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/search
  - theory/paradigms/reinforcement-learning
tags:
  - search
  - game playing
  - sampling
aliases:
  - 蒙地卡羅樹搜尋
  - MCTS
  - UCT
  - Monte Carlo tree search
---

# Monte Carlo Tree Search

Monte Carlo tree search (MCTS) builds a search tree by repeating four steps: selection, expansion, simulation and backpropagation. It estimates the value of moves from random playouts, and a bandit rule decides where to search next. Part of [Search algorithms](index.md).

## Overview

Alpha–beta needs a good static evaluation, which is hard to write for games such as Go. MCTS avoids this by estimating values from the outcomes of random games. It grows the tree where the estimates are promising and uncertain, so the search concentrates on useful lines without a full-width expansion.

## Key concepts

- **Playout (rollout)**: a fast, usually random, simulation from a position to the end of the game.
- **Exploration–exploitation**: choosing between moves with high estimated value and moves with few visits.
- **UCB1 rule**: a child is chosen to maximise \(\bar{x}_j+c\sqrt{\ln N/n_j}\), where \(\bar{x}_j\) is the mean outcome, \(n_j\) the child's visit count and \(N\) the parent's count. Auer et al. (2002) analyse this bound for the bandit problem.
- **UCT**: the tree policy that applies UCB1 at every node visited during selection. Kocsis and Szepesvári (2006) introduced it for MCTS.

## How it works

Each iteration starts at the root and does four things:

1. **Selection**: descend the tree by choosing children with the UCB1 rule until a node with unexplored moves is reached.
2. **Expansion**: add one child for an unexplored move.
3. **Simulation**: play out the game from the new node, usually with random moves, to a terminal result.
4. **Backpropagation**: update the visit count and mean outcome of every node on the path.

After the budget of iterations, the move with the most visits, or the highest mean, is chosen. Coulom (2007) compares different backup operators, the rules for combining child results into a parent's value, in Go programs.

### UCT: recompute the scores after a rollout

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-uct-reselection-still.svg" data-still-src="../../../../assets/concept-animations/mcts-uct-reselection-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-uct-reselection-motion.svg" alt="UCT scores for A and B before and after B receives a zero reward; the preferred child changes from B to A." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub static preview](../../../../assets/concept-animations/mcts-uct-reselection-still.svg)

*Original teaching animation (CC BY-SA 4.0).* Use the site Play/Pause control or the static preview above. The blue segment is the empirical mean and the teal segment is the exploration bonus. In this single-agent example the parent has 10 visits, A has 6 total reward over 8 visits, and B has 1 over 2 visits. Set the exploration coefficient to 1. The initial scores are A = 1.286 and B = 1.573, so select B despite its lower empirical mean. A rollout returns zero; the parent now has 11 visits and B has 3, with total reward unchanged. Recompute **both** scores: A = 1.297 and B = 1.227. A is now preferred. The growing bars reveal the recomputed terms, not intermediate fractional visit counts. A's bonus increases slightly because the parent count grows even though A was not sampled. These illustrative scores are not probabilities or measured model results. Unvisited children require separate handling before applying the finite-count formula (e.g. expand them first). See Kocsis and Szepesvári (2006) and Auer et al. (2002) in References.

### Backup: whose return is stored?

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mcts-perspective-backup-still.svg" data-still-src="../../../../assets/concept-animations/mcts-perspective-backup-still.svg" data-motion-src="../../../../assets/concept-animations/mcts-perspective-backup-motion.svg" alt="A player-one win is backed up from leaf to root; the signed return is positive for player one and negative for player two, and all three visit counts increase." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[GitHub static preview](../../../../assets/concept-animations/mcts-perspective-backup-still.svg)

*Original teaching animation (CC BY-SA 4.0).* Use Play/Pause or the static preview. In this alternating-turn, two-player zero-sum example, each node stores cumulative return W from the perspective of the player to move there, plus visits N. A leaf evaluation or rollout is +1 for player one. The marker moves from leaf to root, updating the leaf (0/0 to 1/1), the opponent node (−1/2 to −2/3), and the root (2/4 to 3/5). Here W/N in the figure denotes the pair of statistics, not a computed ratio when N is zero. For visited nodes the mean is W divided by N. For this convention, a parent comparing an opponent child uses the negative of that child's mean in the exploitation term, not the child's mean directly. An alternative convention stores returns from one fixed player's perspective and chooses max or min accordingly. Do not mix the two conventions. The example assumes no intermediate reward or discount and is schematic, not a benchmark. See the backup discussion in Browne et al. (2012) in References.

For the complete selection–expansion–evaluation–backup cycle and learned evaluators, see [MCTS and self-play](../../reinforcement-learning/mcts-and-self-play/index.md).

## Variants

- **UCT** is the standard selection rule, and most MCTS implementations use it.
- **RAVE** (rapid action value estimation) shares statistics between moves that appear at different points in the tree. It was used to speed up early learning in Go programs (Gelly & Silver, 2011).
- **Learned policies and values**: AlphaGo used neural networks to guide selection and to estimate values alongside rollouts (Silver et al., 2016). AlphaGo Zero later trained from self-play without human game records (Silver et al., 2017).

## Results and limits

- MCTS works without a hand-written evaluation function, and additional iterations can improve estimates, though finite-budget performance need not improve monotonically.
- Random playouts can be misleading in games where a single move decides the outcome, so the simulation policy matters.
- The method needs many iterations for accurate estimates, which makes it expensive in time-limited settings.
- Browne et al. (2012) survey the variants and their behaviour across games.

## Applications

- **Go**: MCTS with neural networks reached strong play in Go (Silver et al., 2016).
- **General game playing**: MCTS handles many games with little game-specific knowledge.
- **Planning**: sampling-based search for decision problems with large branching factors.

## Open questions

- Choosing the exploration constant and the simulation policy for a new game still relies on tuning.
- Combining MCTS with learned models, and understanding when learned values help or hurt, is an active area.
- Extending MCTS to imperfect information and to continuous action spaces is harder than the perfect-information case.

## References

### Seminal papers

- Kocsis, L. & Szepesvári, C. (2006). Bandit based Monte-Carlo planning. In *Machine Learning: ECML 2006*, Lecture Notes in Computer Science, 282–293. https://doi.org/10.1007/11871842_29 — Introduces UCT, which applies the UCB1 rule at every node of the tree, and analyses its convergence on finite-horizon problems.
- Coulom, R. (2007). Efficient selectivity and backup operators in Monte-Carlo tree search. In *Computers and Games*, Lecture Notes in Computer Science, 72–83. https://doi.org/10.1007/978-3-540-75538-8_7 — Compares backup operators, the rules for combining child results, in Go programs.
- Auer, P., Cesa-Bianchi, N. & Fischer, P. (2002). Finite-time analysis of the multiarmed bandit problem. *Machine Learning* 47(2–3), 235–256. https://doi.org/10.1023/A:1013689704352 — Gives the UCB1 bound that the selection rule depends on.
- Gelly, S. & Silver, D. (2011). Monte-Carlo tree search and rapid action value estimation in computer Go. *Artificial Intelligence* 175, 1856–1875. https://doi.org/10.1016/j.artint.2011.03.007 — Introduces RAVE, which shares statistics between moves across the tree, and reports its use in Go.
- Silver, D. et al. (2017). Mastering the game of Go without human knowledge. *Nature* 550, 354–359. https://doi.org/10.1038/nature24270 — Trains a Go program from self-play alone, combining a neural network with tree search.

### Surveys and textbooks

- Browne, C. B. et al. (2012). A survey of Monte Carlo tree search methods. *IEEE Transactions on Computational Intelligence and AI in Games* 4(1), 1–43. https://doi.org/10.1109/TCIAIG.2012.2186810 — Survey of MCTS variants and applications.
- Silver, D. et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature* 529(7587), 484–489. https://doi.org/10.1038/nature16961 — Combines MCTS with deep networks to reach expert-level Go.
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — Textbook background on adversarial and sampling-based search.
