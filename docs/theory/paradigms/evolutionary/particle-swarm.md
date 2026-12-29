---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/paradigms/evolutionary
  - theory/optimization
tags:
  - swarm
  - population-based
  - optimisation
aliases:
  - Particle swarm optimisation
  - PSO
  - 粒子群最佳化
---

# Particle Swarm Optimisation

Particle swarm optimisation (PSO) searches a continuous space with a population of particles. Each particle moves through the space, pulled toward the best position it has found and the best position found by its neighbours. No gradient is used.

## Overview

Part of [Evolutionary & Swarm Intelligence](index.md). The parent page compares PSO with genetic algorithms, evolution strategies and ant colony optimisation.

## Problem

Many continuous objectives can be evaluated but not differentiated, or are noisy and multi-modal. A method is needed that explores a space using only function values, and that does not require a population to converge on one point.

## Core idea

Kennedy and Eberhart (1995) model each particle as having a position \(x_i\) and a velocity \(v_i\). At each step, the velocity is updated toward two attractors: the best position that particle has visited (\(p_i\)) and the best position visited by the swarm or by its neighbourhood (\(g\)). Because the velocity carries momentum from the previous step, particles overshoot and search around the attractors instead of stopping at them.

## Algorithm

With random numbers \(r_1, r_2\) drawn uniformly from \([0,1]\) at each step, the standard form is

\[
\begin{aligned}
v_i &\leftarrow \omega\,v_i + c_1r_1(p_i-x_i)
\\ &\quad + c_2r_2(g-x_i),
\\ x_i &\leftarrow x_i+v_i.
\end{aligned}
\]

where \(\omega\) is an inertia weight, and \(c_1\) and \(c_2\) weight the pull toward personal and neighbourhood bests. The inertia term was added later by Shi and Eberhart (1998); the original 1995 formulation has no such weight. After each move, \(p_i\) and \(g\) are updated if the new position is better. The method is not guaranteed to converge; in practice the swarm settles near the best region found.

### Boundary handling: position and velocity are separate choices

The update above can leave a bounded search space. Limiting the magnitude of the velocity does not by itself keep the position inside the box.[^bounds] For coordinate bounds $l_j\leq x_j\leq u_j$, first distinguish the proposed position $y$ from the position that will be evaluated. One possible position repair is coordinatewise clipping:

$$
\begin{aligned}
y_j&=x_j+v_j^{\mathrm{new}},\\
x_j^{\mathrm{new}}&=\min(u_j,\max(l_j,y_j)).
\end{aligned}
$$

This formula says nothing about the velocity stored for the next iteration. Retaining it, setting the offending component to zero, or changing its sign gives different subsequent dynamics. Bound-handling choices can affect search bias and performance, so the rule belongs in the algorithm specification.[^bounds]

For a **constructed one-dimensional example**, use the interval $[0,1]$, current position $x=0.9$ and proposed velocity $v^{\mathrm{new}}=0.4$. The uncorrected position is $y=1.3$. Three explicitly defined policies give:

| Policy for this example | New position | Stored velocity |
|---|---|---|
| Clip position, retain velocity | 1 | 0.4 |
| Clip position, zero velocity | 1 | 0 |
| Reflect position and reverse velocity | 0.7 | −0.4 |

The reflected row uses $x^{\mathrm{new}}=2u-y$ and reverses the velocity after a single upper-bound crossing. A large overshoot can cross several boundaries; one reflection is then insufficient and must be repeated, or replaced by an equivalent rule that handles all crossings. The table defines these illustrative policies, not a universal naming convention or a recommended default.

For a box-constrained implementation that repairs every proposal, the evaluation order is:

1. Compute the proposed velocity and position from the current swarm state.
2. Apply the declared position repair and velocity rule.
3. Evaluate the objective at the repaired, feasible position.
4. Compare that evaluation with the personal and neighbourhood best records, storing each position together with its matching score.

For example, minimising $f(x)=x^2$ with initial personal best $p=0.9$ gives score $0.81$. Clipping to 1 gives score 1 and retains the old personal best; reflecting to $0.7$ gives $0.49$ and updates it to $0.7$. Recording an unevaluated proposal or pairing a repaired position with the proposal's score corrupts this memory.

All numbers here are exact toy calculations, not benchmark results. Box repair alone does not enforce additional constraints, such as a nonlinear inequality coupling several coordinates.

[^bounds]: Bonyadi and Michalewicz (2017), Section 3.1.1, explains why limiting velocity alone does not bound position; see the [author-hosted full text](https://cs.adelaide.edu.au/~zbyszek/PapersRB/PSOreview.pdf). Helwig, Branke and Mostaghim (2013), in References, reports bound-handling effects on bias and performance; its university repository provides the abstract and bibliographic record.

## Animated walkthrough: personal and global bests

<div style="max-width:100%;overflow-x:auto" role="group" aria-label="Particle swarm best-position memory animation" tabindex="0">
<div style="width:640px">
<img data-source-asset-urls src="../../../assets/concept-animations/particle-swarm-best-still.svg" data-motion-src="../../../assets/concept-animations/particle-swarm-best-motion.svg" data-still-src="../../../assets/concept-animations/particle-swarm-best-still.svg" alt="Three particles move over a two-dimensional quadratic objective. Dashed rings retain each particle's personal best, a teal halo marks the swarm's global best, and the best objective value decreases over iterations." width="640" height="360">
</div>
</div>

*Original CC BY-SA 4.0 teaching animation.* [Static GitHub and reduced-motion preview](../../../assets/concept-animations/particle-swarm-best-still.svg). On MkDocs, use **Play animation / Pause animation** (keyboard Enter or Space); horizontally scroll the figure on narrow screens.

The **solid particles** are current positions $x_i$, the **dashed rings** retain each personal best $p_i$, and the **teal ring** tracks the global best $g$. The background ellipses are level sets of the illustrative objective $f(x,y)=(x-4)^2+(y-3)^2$, not a fitted response surface. The example holds $\omega=0.6$ and the two *effective* pull coefficients $c_1r_1=c_2r_2=0.7$ fixed to make one reproducible trajectory; normal PSO resamples the random multipliers. The initial best objective is $5.20$; subsequent illustrated best values include $1.27$ and $0.51$ (rounded). Only the discrete positions at iteration boundaries are PSO updates; the smooth travel between them is a visual interpolation. **All positions and values are synthetic, not an empirical optimisation benchmark.** See Kennedy and Eberhart (1995) and Shi and Eberhart (1998) in References.

Initial conditions, in the figure's colour order:

- Blue: position $(1.2,5.2)$, velocity $(0.6,-0.1)$.
- Gold: position $(5.4,4.8)$, velocity $(-0.4,-0.2)$.
- Purple: position $(2.3,1.2)$, velocity $(0.2,0.4)$.

Each initial personal best equals its position; the gold particle is the initial global best. Each round computes all velocities from the same pre-update positions, velocities, personal bests and global best, then moves and evaluates the new positions before updating the best records.

The thin dashed paths show the precomputed illustrative trajectories, not only the history evaluated so far.

## Key results

This page does not quote results from Kennedy and Eberhart (1995), since the paper was not checked against its full text.

## Limitations

- No convergence guarantee in general. Results depend on the inertia and attraction parameters, which need tuning.
- Performance degrades in high-dimensional problems, where a fixed number of particles covers little of the space.
- Constraints and discrete variables need extra handling; the basic method assumes a continuous, box-bounded space.

## Connections

- [Evolutionary & Swarm Intelligence](index.md) places PSO among the population methods.
- [Ant colony optimisation](ant-colony.md) is the swarm method for discrete routing problems.
- [Zeroth-order and evolutionary optimisation](../../optimization/zeroth-order-and-evolutionary.md) covers the gradient-free methods that estimate search directions from function values.

## Applications

- Hyperparameter and parameter tuning when gradients are unavailable.
- Engineering design, where simulators are the only objective.

## Open questions

- How should the inertia and attraction parameters be set, or adapted during a run?
- How well does PSO scale to high-dimensional deep-learning problems compared with gradient methods?

## References

### Seminal papers

- Kennedy, J. & Eberhart, R. (1995). *Particle swarm optimization*. Proceedings of ICNN'95 - International Conference on Neural Networks, 4, 1942–1948. https://doi.org/10.1109/ICNN.1995.488968 — Introduces PSO, in which each particle moves toward its own best and the swarm's best position.
- Eberhart, R. C. & Shi, Y. (2001). *Particle swarm optimization: developments, applications and resources*. Proceedings of the IEEE Congress on Evolutionary Computation. https://doi.org/10.1109/cec.2001.934374 — Reviews early developments and applications of PSO.
- Shi, Y. & Eberhart, R. (1998). *A modified particle swarm optimizer*. Proceedings of the 1998 IEEE International Conference on Evolutionary Computation, 69–73. https://doi.org/10.1109/ICEC.1998.699146 — Adds the inertia weight to the velocity update, the form used in the equation above.
- Clerc, M. & Kennedy, J. (2002). *The particle swarm: explosion, stability, and convergence in a multidimensional complex space*. IEEE Transactions on Evolutionary Computation, 6, 58–73. https://doi.org/10.1109/4235.985692 — Analyses the particle dynamics and introduces a constriction coefficient for the velocity update.
- Poli, R. (2008). *Analysis of the publications on the applications of particle swarm optimisation*. Journal of Artificial Evolution and Applications. https://doi.org/10.1155/2008/685175 — Surveys the published applications of PSO.
- Bonyadi, M. R. & Michalewicz, Z. (2017). *Particle swarm optimization for single objective continuous space problems: a review*. Evolutionary Computation, 25, 1–54. https://doi.org/10.1162/evco_r_00180 — Reviews PSO variants for single-objective continuous problems.

- Helwig, S., Branke, J. & Mostaghim, S. (2013). *Experimental analysis of bound handling techniques in particle swarm optimization*. IEEE Transactions on Evolutionary Computation, 17(2), 259–271. https://wrap.warwick.ac.uk/id/eprint/49962/ — Compares boundary-handling techniques and their effects on search bias and performance; the university record provides the abstract and publication metadata.

## Further learning

- [Particle swarm optimisation on Wikipedia](https://en.wikipedia.org/wiki/Particle_swarm_optimization) gives an accessible overview of the variants.
