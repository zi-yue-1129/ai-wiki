---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/math
tags:
  - optimization
  - preconditioning
aliases:
  - Shampoo
  - Shampoo optimiser
  - Shampoo 最佳化器
---

# Shampoo

Shampoo is a preconditioned stochastic optimiser for tensor-valued parameters. It keeps one preconditioning matrix per tensor dimension and uses their products to rescale the gradient, so it captures structure that a diagonal method such as Adam does not. Gupta, Koren and Singer (2018) introduced it. The family overview is [Second-Order and Quasi-Newton Methods](second-order.md), and the diagonal relative is [Adam](adaptive/adam.md).

## Overview

Adaptive methods rescale each coordinate separately, which ignores correlations between parameters. Full-matrix AdaGrad uses a matrix preconditioner that captures correlations, but for a parameter with $d$ entries it needs a $d \times d$ matrix, which is too large for a neural network. Shampoo treats a matrix or tensor parameter as a tensor with one index per dimension and keeps a small preconditioner per dimension. For a matrix parameter $W \in \mathbb{R}^{m \times n}$ it keeps an $m \times m$ and an $n \times n$ matrix, which are much smaller than the full preconditioner.

## Problem

Full-matrix adaptive methods can adapt to correlations in the gradient, but their cost makes them impractical for deep networks. Gupta et al. ask whether the structure of a tensor parameter allows a preconditioner that keeps most of the benefit at a cost closer to that of diagonal methods.

## Core idea

For each dimension of the parameter tensor, accumulate a statistic built from the gradient unfolded along that dimension. For a matrix, use inverse fourth roots on its two sides; an order-$k$ tensor uses an inverse $2k$-th root per index.[^shape] The update is the gradient multiplied by the preconditioner for each dimension.

## Algorithm

For $W,G_t\in\mathbb{R}^{m\times n}$, initialise two accumulators as

$$
L_0=\epsilon I_m,\qquad R_0=\epsilon I_n,\qquad \epsilon>0.
$$

Thus $L_t$ is $m\times m$ and $R_t$ is $n\times n$. The positive initial value keeps them invertible even for rank-deficient gradients.[^shape] Accumulate before updating:

$$
L_t = L_{t-1} + G_t G_t^\top, \qquad R_t = R_{t-1} + G_t^\top G_t
$$

Then update the parameters with

$$
W_{t+1} = W_t - \eta\, L_t^{-1/4}\, G_t\, R_t^{-1/4}
$$

The paper uses a delayed update: it recomputes the inverse roots once every 20 to 100 steps, and reports that this had almost no impact on accuracy while lowering the amortised cost per step. The rule generalises to tensors by applying one such matrix to each dimension.


### Tensor order and accumulator sizes

An order-$k$ tensor has $k$ indices; this is not its matrix rank. Algorithm 2 uses one $d_i\times d_i$ accumulator per index and exponent $-1/(2k)$.[^shape]

All three **constructed shapes** below hold 24 scalar parameters. Counts are dense accumulator entries only, excluding parameters, gradients and cached inverse roots:

| Parameter shape | Order $k$ | Accumulator sizes | Entries | Exponent per factor |
|---|---|---|---|---|
| $24$ | 1 | $24\times24$ | 576 | $-1/2$ |
| $6\times4$ | 2 | $6\times6$, $4\times4$ | 52 | $-1/4$ |
| $2\times3\times4$ | 3 | $2\times2$, $3\times3$, $4\times4$ | 29 | $-1/6$ |

The dense count is $\sum_i d_i^2$, versus $(\prod_i d_i)^2=576$ for one full accumulator over the flattened vector. Reshaping can change the contractions and preconditioner; it is not merely a storage-layout choice. These counts are arithmetic, not memory or speed measurements.

### A spectral inverse-root example

Matrix powers act on eigenvalues.[^roots] For a **constructed positive-definite matrix**,

$$
\begin{aligned}
A&=\frac12\begin{pmatrix}17&15\\15&17\end{pmatrix}
=Q\operatorname{diag}(16,1)Q^\top,\\
Q&=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\end{aligned}
$$

$$
\begin{aligned}
A^{-1/4}&=Q\operatorname{diag}(1/2,1)Q^\top\\
&=\frac14\begin{pmatrix}3&-1\\-1&3\end{pmatrix}.
\end{aligned}
$$

The inverse root has negative off-diagonal entries even though every entry of $A$ is positive. Taking the scalar inverse fourth root of each cell would give a different matrix. A check is $(A^{-1/4})^4=A^{-1}$, using matrix multiplication. This example is separate from the animation's repeated-gradient construction.

[^shape]: Gupta, Koren and Singer (2018), §1.1 and Algorithm 1 for matrix dimensions/initialisation; §4.2 and Algorithm 2 for the general tensor rule. See the [full paper](https://arxiv.org/pdf/1802.09568) listed in References.
[^roots]: Gupta, Koren and Singer (2018), §2, definition of spectral matrix powers, listed in References.

### Seeing the two-sided preconditioner evolve

<div role="region" tabindex="0" aria-label="Horizontally scrollable animation diagram" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img src="../../assets/concept-animations/shampoo-eigenmode-still.svg" data-motion-src="../../assets/concept-animations/shampoo-eigenmode-motion.svg" data-still-src="../../assets/concept-animations/shampoo-eigenmode-still.svg" data-source-asset-urls="true" style="width:640px;min-width:640px;max-width:none;height:auto" alt="A repeated two-by-two gradient builds left and right Shampoo accumulators while the preconditioned update attenuates the dominant eigenmode more strongly." width="640" height="360" />
</div>
</div>

*Original continuous teaching animation (CC BY-SA 4.0).* In a deliberately small **analytic** example, each step reuses $G=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$, starting with $L_0=R_0=I$. Thus $L_t=R_t=I+tG^2$ for $t=0,\ldots,6$. Because $G$ is symmetric with eigenvalues $3$ and $1$, the eigenvalues of the preconditioned update $U_t=L_t^{-1/4}G R_t^{-1/4}$ are

$$
\sigma_1(U_t)=\frac{3}{\sqrt{1+9t}},\qquad \sigma_2(U_t)=\frac{1}{\sqrt{1+t}}.
$$

The blue accumulator cells darken as statistics build, while the orange update and the two mode bars shrink; the larger mode is reduced more strongly relative to its original size. Values at whole-number steps are analytic, with interpolation used only for legible movement. **Repeated identical gradients and the pictured magnitudes are teaching assumptions, not observed training data, throughput or convergence results.** On MkDocs, use Play/Pause (keyboard supported) or the reduced-motion still. [GitHub-readable static view](../../assets/concept-animations/shampoo-eigenmode-still.svg).

On narrow screens, swipe horizontally or focus the region and use the left/right arrow keys. Matrix inverse fourth roots are spectral functions, not elementwise powers; an order-$k$ tensor uses exponent $-1/(2k)$. Positive-definite accumulators start at $\epsilon I$; this toy uses $\epsilon=1$. Here $U_0=G$ is a pre-accumulation reference; actual steps accumulate before updating. Time advances from 0 to 6 and holds before replay, without reversing the accumulation. Colours are qualitative; bars use 140 pixels per unit.

## Results

The abstract reports that the per-step runtime of Shampoo is "comparable to that of simple gradient methods such as SGD, AdaGrad, and Adam", even though the update rule is more complex. In experiments with state-of-the-art deep learning models, the paper reports Shampoo "converging considerably faster than commonly used optimizers". The abstract gives no numeric figures, so comparisons should be taken from the paper's experiments.

## Limitations

- Computing the inverse roots is expensive, so the paper recomputes them on a delayed schedule. The refresh interval is an extra hyperparameter, and the paper's finding that it barely affects accuracy is for its own experiments.
- The method is most natural for matrix and tensor parameters. For an order-one tensor (a vector), the original rule uses a full-matrix inverse square root, not automatically a diagonal method.
- The convergence comparison is an empirical claim. Its advantage over Adam depends on how well the preconditioners are tuned.

## Key methods

- [Adaptive methods](adaptive/index.md) is the family of diagonal preconditioners that Shampoo generalises. [Adam](adaptive/adam.md) is its main representative.
- [K-FAC](kfac/index.md) is a related structured preconditioner, built from the Fisher matrix rather than gradient statistics.
- [L-BFGS](lbfgs.md) is the quasi-Newton method that builds curvature from gradient differences over a short history.

## Connections

- [Second-Order and Quasi-Newton Methods](second-order.md) is the overview where Shampoo sits beside L-BFGS and K-FAC.
- [Mathematics](../math/index.md) covers the matrix square roots and Kronecker structure used in the update.

## Applications

- Training large neural networks, where the matrix parameters of attention and feed-forward layers are the natural targets.
- Research on faster optimisers for large language models, which often compares against Adam.

## Open questions

- How should the inverse roots be refreshed so that the cost is bounded without losing the convergence advantage?
- Which tensor shapes benefit most from the structured preconditioner, and where does a diagonal method suffice?

## References

### Seminal papers

- Gupta, V., Koren, T. & Singer, Y. (2018). *Shampoo: Preconditioned Stochastic Tensor Optimization*. ICML. https://arxiv.org/abs/1802.09568 — Introduces Shampoo, a per-dimension matrix preconditioner for tensor parameters, with per-step runtime comparable to first-order methods.
- Martens, J. & Grosse, R. (2015). *Optimizing Neural Networks with Kronecker-factored Approximate Curvature*. ICML. https://arxiv.org/abs/1503.05671 — A different structured preconditioner for neural networks, built from the Fisher matrix.
- Liu, D. C. & Nocedal, J. (1989). *On the Limited Memory BFGS Method for Large Scale Optimization*. Mathematical Programming, 45, 503–528. https://doi.org/10.1007/BF01589116 — The quasi-Newton method for large problems that uses curvature without storing a matrix.
- Amari, S. (1998). *Natural Gradient Works Efficiently in Learning*. Neural Computation, 10(2), 251–276. https://doi.org/10.1162/089976698300017746 — The natural gradient, which structured preconditioners aim to approximate.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — Survey of adaptive and preconditioned stochastic methods and their trade-offs.
