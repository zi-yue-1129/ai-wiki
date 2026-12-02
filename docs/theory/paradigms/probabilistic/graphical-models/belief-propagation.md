---
status: complete
last_reviewed: 2026-11-04
related:
  - theory/paradigms/probabilistic/graphical-models
  - theory/math/probability-statistics
tags:
  - probabilistic models
  - message passing
  - approximate inference
aliases:
  - 信念傳播
  - 和積演算法
  - Sum-product algorithm
  - Loopy belief propagation
---

# Belief Propagation

Belief propagation (BP) computes marginal distributions in a graphical model by passing messages between neighbouring nodes. On a tree the result is exact. On a graph with loops, the same updates are used as an approximation, called loopy belief propagation. Part of [Probabilistic graphical models](index.md).

## Overview

Computing a marginal \(p(x_i)\) by summing over all other variables costs exponentially in the number of variables. BP avoids this by exploiting the structure of the graph. Each factor sends a summary of what it knows about a variable to that variable, and each variable sends the combined information back. The summaries are the messages.

## Key concepts

- **Message**: a function of one variable that summarises the other parts of the graph as seen through an edge.
- **Belief**: the product of all incoming messages at a node, normalised. At convergence on a tree it is the exact marginal.
- **Sum-product rule**: a message from a factor \(f\) to a variable \(x\) sums out all other variables of \(f\), after multiplying in the incoming messages from those variables.
- **Max-product rule**: the same scheme with the sum replaced by a maximum. It computes the most probable configuration rather than the marginals.

## How it works

On a factor graph, let \(\mu_{f\to x}\) denote the message from factor \(f\) to variable \(x\), and \(\mu_{x\to f}\) the message in the other direction. The sum-product updates are

\[
\mu_{f\to x}(x) = \sum_{\mathbf{x}_f\setminus x} f(\mathbf{x}_f)\prod_{y\in \mathrm{ne}(f)\setminus x}\mu_{y\to f}(y),
\qquad
\mu_{x\to f}(x)=\prod_{g\in \mathrm{ne}(x)\setminus f}\mu_{g\to x}(x),
\]

where \(\mathrm{ne}(\cdot)\) denotes neighbours in the factor graph. On a tree, one pass from the leaves to a root and one pass back give every message once, so every belief is exact (Kschischang et al., 2001). The cost is linear in the number of edges, which is far less than the cost of summing the joint directly.

On a graph with cycles, the messages keep changing and BP is no longer guaranteed to stop. Running the same updates until they settle is called loopy BP. Its fixed points correspond to stationary points of the Bethe free energy, an approximation to the true free energy of the model. Yedidia et al. (2005) show this link and give generalised BP methods that use larger clusters of variables.

### Animated walkthrough: exact tree messages

![Four-stage factor-tree message passing: evidence, inward collection, outward distribution, and marginal beliefs](../../../../assets/concept-animations/tree-belief-propagation-motion.svg)

*Original teaching animation, CC BY-SA 4.0.* [Static GitHub preview](../../../../assets/concept-animations/tree-belief-propagation-still.svg). The MkDocs **Play/Pause** control supports keyboard Tab and Enter; reduced-motion settings select the static marginal view.

The binary factor tree is \(X_1-f_{12}-X_2-f_{23}-X_3\). For this **illustrative, exactly calculable example**, unary weights for states (0,1) are \(\phi_1=(0.9,0.1)\), \(\phi_2=(0.5,0.5)\), and \(\phi_3=(0.2,0.8)\); each pairwise factor assigns weight 2 to equal states and 1 to unequal states. First, evidence enters at the leaves. Messages travel inward through factor nodes to the root \(X_2\); then they travel outward. **Each outgoing message excludes the incoming message from its recipient**, preventing double-counting on the tree. Normalising the products of incoming messages gives \(P(X_1=0)\approx0.887\), \(P(X_2=0)\approx0.535\), and \(P(X_3=0)\approx0.230\), matching direct enumeration. The bar lengths are calculated from these toy potentials, **not empirical measurements**. Exactness applies to trees, not generally to loopy BP (Kschischang et al., 2001).

### Animated walkthrough: converged loopy beliefs can be wrong

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/bp-loopy-triangle-still.svg" data-motion-src="../../../../assets/concept-animations/bp-loopy-triangle-motion.svg" data-still-src="../../../../assets/concept-animations/bp-loopy-triangle-still.svg" alt="A binary triangle with symmetric message odds; the iterative marginal belief rises past the exact enumerated probability" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0.* [GitHub static preview](../../../../assets/concept-animations/bp-loopy-triangle-still.svg). In MkDocs, use Tab and Enter for Play/Pause; on narrow screens focus the figure and scroll with the arrow keys or swipe. Reduced-motion mode displays the static preview.

Consider three binary variables on a triangle, with identical unary weights $(2,1)$ and an edge potential equal to 3 for equal states and 1 otherwise. By symmetry, all six directed pairwise BP messages share the same odds $r_n=m_n(0)/m_n(1)$ when initialized uniformly. One synchronous round and the normalized node belief obey

$$
r_{n+1}=\frac{6r_n+1}{2r_n+3},\quad r_0=1,
$$

$$
b_n(0)=\frac{2r_n^2}{1+2r_n^2}.
$$

The moving point follows the first five rounds; the lower-left bar is $r_n/2$. Connecting lines interpolate discrete updates for readability. Direct enumeration of all eight states yields total unnormalized weight 297 and weight 246 for any specified variable being zero, hence $P(X_i=0)=246/297\approx0.8283$. The positive fixed point is $r_*=(3+\sqrt{17})/4$, giving a belief of about 0.864, not the exact marginal. This is an explicit counterexample to confusing convergence with exactness on a cyclic graph (see Yedidia et al., 2005 in References). All values are calculated toy potentials, not measured model results.

### Animated walkthrough: sum versus max elimination

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/bp-sum-max-elimination-still.svg" data-motion-src="../../../../assets/concept-animations/bp-sum-max-elimination-motion.svg" data-still-src="../../../../assets/concept-animations/bp-sum-max-elimination-still.svg" alt="A two-by-two joint weight table; summing favors X equals zero while maximizing favors X equals one" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0.* [GitHub static preview](../../../../assets/concept-animations/bp-sum-max-elimination-still.svg). In MkDocs, use Tab and Enter for Play/Pause; on narrow screens focus the figure and scroll with the arrow keys or swipe. Reduced-motion mode displays the static preview.

For binary $X,Y$, take the unnormalized joint weights (rows $X$, columns $Y$)

$$
W=\begin{bmatrix}4&3\\0.5&5\end{bmatrix}.
$$

Sum-product eliminates $Y$ by adding the row entries: the resulting weights are $(7,5.5)$, or probabilities $(0.56,0.44)$ after dividing by 12.5. Max-product instead retains the best compatible entry in each row, $(4,5)$. Thus the marginal mode of $X$ is 0, but the unique joint MAP configuration is $(X,Y)=(1,1)$. The two colored sum segments accumulate, then the orange max bars select the larger value; outlines mark the winning rows. Intermediate lengths are visual interpolation, not additional probabilistic states. The weights are synthetic teaching values. On larger trees max-product recovers a joint optimum by tracing compatible maximizing assignments, not by interpreting max scores as normalized marginal probabilities (Kschischang et al., 2001 in References).

### Animated walkthrough: damping oscillatory messages

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/bp-damped-oscillation-still.svg" data-motion-src="../../../../assets/concept-animations/bp-damped-oscillation-motion.svg" data-still-src="../../../../assets/concept-animations/bp-damped-oscillation-still.svg" alt="Normalized binary message probabilities with and without damping; undamped values alternate around one half while damped values approach it monotonically" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0.* [GitHub static preview](../../../../assets/concept-animations/bp-damped-oscillation-still.svg). In MkDocs, use Tab and Enter for Play/Pause; on narrow screens focus the figure and scroll with the arrow keys or swipe. Reduced-motion mode displays the static preview.

Consider a symmetric binary triangle with unit unary potentials and pair weights 1 for equal states and 3 for unequal states. Initialize all six directed messages to the same normalized vector $(p_0,1-p_0)=(0.9,0.1)$. The undamped synchronous update is $F(p)=(p+3(1-p))/4=0.75-0.5p$. Mixing equal parts of the previous normalized message and the new normalized message instead gives $G(p)=0.5p+0.5F(p)=0.375+0.25p$. Both have fixed point $p_*=0.5$, but the error multiplier is $-0.5$ without damping and $0.25$ with damping.

The blue solid curve alternates above and below the fixed point; the teal dashed curve approaches it from above. Moving markers follow six synchronous rounds, with linear interpolation between discrete updates. The vertical axis is a **message component**, not a node marginal. This analytic toy example demonstrates that damping can reduce oscillations; it is neither an empirical measurement nor a general guarantee of convergence or improved marginal accuracy. The choice of normalization and probability-space damping matters.

### Animated walkthrough: max-product traceback

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/bp-max-traceback-still.svg" data-motion-src="../../../../assets/concept-animations/bp-max-traceback-motion.svg" data-still-src="../../../../assets/concept-animations/bp-max-traceback-still.svg" alt="Two binary pairwise tables send maximum scores to root B; the winning root state is traced back to compatible leaf assignments A equals zero and C equals one" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0.* [GitHub static preview](../../../../assets/concept-animations/bp-max-traceback-still.svg). In MkDocs, use Tab and Enter for Play/Pause; on narrow screens focus the figure and scroll with the arrow keys or swipe. Reduced-motion mode displays the static preview.

Take the binary chain $A-B-C$ with unit unary weights. The pairwise weight table for $AB$ (rows A, columns B) is $((4,1),(2,3))$, and the table for $BC$ (rows B, columns C) is $((1,5),(4,1))$. First maximize each incoming factor over its leaf state and store the maximizing argument for each possible root state. The unnormalized incoming max messages to B are $(4,3)$ from A and $(5,4)$ from C. Their componentwise product gives root scores $(20,12)$, so choose $B=0$.

The return sweep follows the stored arguments conditional on the chosen root: the winning cell in column B0 of AB gives $A=0$, and the winning cell in row B0 of BC gives $C=1$. The unique joint optimum is $(0,0,1)$ with unnormalized weight 20. The colored outlines first mark conditional maxima, then the orange outlines mark the compatible traceback choices; moving dots show inward and outward information flow. The root scores are max weights, not marginal probabilities, and tie cases require compatible choices. These are synthetic exact teaching values, not empirical results. The exact tree computation follows the sum/max framework of Kschischang et al. (2001) in References.

## Variants

- **Max-product** and its log-space version, **min-sum**, compute the most probable configuration on trees and are used in decoding.
- **Generalised belief propagation** passes messages between clusters of variables rather than single variables, which improves accuracy on graphs with short loops (Yedidia et al., 2005).
- **Damped updates** average the new message with the old one to make loopy BP converge more often.

## Results and limits

- On trees, BP is exact and runs in time linear in the graph size. This is the main result that makes it useful.
- On loopy graphs, BP can converge to an accurate approximation in practice, and it can also oscillate or converge to poor fixed points. There is no general guarantee.
- The Bethe approximation can be inaccurate when the graph is dense or the potentials are strong.
- Message passing on factor graphs is the common foundation of iterative decoding of error-correcting codes (Kschischang et al., 2001).

## Applications

- **Error-correcting codes**: iterative message passing decodes turbo codes and low-density parity-check codes.
- **Sequence models**: the forward–backward algorithm for [hidden Markov models](hidden-markov-models.md) is BP on a chain.

## Open questions

- Convergence conditions for loopy BP are known only for restricted classes of graphs and potentials.
- Choosing clusters for generalised BP, which trades accuracy against cost, has no general recipe.
- BP-based learning and inference in large models with dense, heterogeneous factors remain an active area of work.

## References

### Seminal papers

- Kschischang, F. R., Frey, B. J. & Loeliger, H.-A. (2001). Factor graphs and the sum-product algorithm. *IEEE Transactions on Information Theory* 47(2), 498–519. https://doi.org/10.1109/18.910572 — Unifies belief propagation as the sum-product algorithm on factor graphs and shows exactness on trees.
- Yedidia, J. S., Freeman, W. T. & Weiss, Y. (2005). Constructing free-energy approximations and generalized belief propagation algorithms. *IEEE Transactions on Information Theory* 51(7), 2282–2312. https://doi.org/10.1109/tit.2005.850085 — Shows that loopy BP fixed points correspond to Bethe free-energy stationary points and introduces generalised BP.

### Surveys and textbooks

- Wainwright, M. J. & Jordan, M. I. (2008). Graphical models, exponential families, and variational inference. *Foundations and Trends in Machine Learning*. https://doi.org/10.1561/2200000001 — Connects message passing with variational approximations.
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Repository for Murphy's textbook series; covers belief propagation on trees and loopy graphs.
- Lauritzen, S. L. & Spiegelhalter, D. J. (1988). Local computations with probabilities on graphical structures and their application to expert systems. *Journal of the Royal Statistical Society, Series B* 50(2), 157–194. https://doi.org/10.1111/j.2517-6161.1988.tb01721.x — Local computation on junction trees, the exact-inference counterpart of message passing.
