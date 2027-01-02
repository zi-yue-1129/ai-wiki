---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/math
tags:
  - optimization
  - quasi-Newton
aliases:
  - L-BFGS
  - Limited-memory BFGS
  - 有限記憶 BFGS
---

# L-BFGS

L-BFGS is a limited-memory quasi-Newton method. It approximates the inverse Hessian from the last few pairs of parameter and gradient differences, and it never stores the full matrix. Nocedal (1980) developed limited-storage BFGS updates; Liu and Nocedal (1989) later studied their large-scale performance and scaling.[^limited][^liu] The family overview is [Second-Order and Quasi-Newton Methods](second-order.md).

## Overview

The BFGS method builds an approximation to the inverse Hessian from observed gradient changes. Full BFGS stores a $d \times d$ matrix, which costs $O(d^2)$ memory and $O(d^2)$ time per step, and this is too much when $d$ is in the millions. L-BFGS keeps only the last $m$ pairs $(s_k, y_k)$, where $s_k = \theta_{k+1} - \theta_k$ and $y_k = \nabla L_{k+1} - \nabla L_k$. The product of the approximate inverse with the gradient is then computed with a two-loop recursion in $O(md)$ time.

## Problem

Gradient descent is slow on ill-conditioned problems, where the curvature differs widely across directions. Newton's method handles this, but it needs the Hessian. Liu and Nocedal ask whether the curvature information in a short history of gradients is enough to get most of the benefit of BFGS, at a memory cost that scales linearly with the number of variables.

## Core idea

Keep a short history of $(s_k, y_k)$ pairs, and use them to define an implicit inverse-Hessian approximation. The approximation is never formed as a matrix. Each step is a search direction obtained by applying the recursion to the current gradient, followed by a line search that chooses the step length.

## Algorithm

1. Compute the gradient $g_k$ at the current point.
2. Use the two-loop recursion over the stored pairs to compute the direction $d_k = -H_k g_k$, where $H_k$ is the implicit inverse-Hessian approximation.
3. Choose a step length $\alpha_k$ with a line search that satisfies the Wolfe conditions.
4. Set $\theta_{k+1} = \theta_k + \alpha_k d_k$, compute $s_k$ and $y_k$, and check the curvature condition below before retaining the pair. Keep at most $m$ valid pairs.

The memory parameter $m$ is typically small, and it trades approximation quality against storage.

![Animated L-BFGS two-loop recursion: retain recent curvature pairs, sweep newest to oldest, scale with H-zero, and sweep oldest to newest.](../../assets/concept-animations/lbfgs-two-loop-motion.svg)

*Original four-stage teaching animation, CC BY-SA 4.0.* The three \((s_i,y_i)\) cards are a **schematic limited-memory history**, not numerical optimisation measurements. The first loop visits stored pairs from newest to oldest to transform \(q\); an initial inverse-Hessian scale \(H_0\) produces \(r\); the second loop visits pairs from oldest to newest before the descent direction \(d=-r\) is used in a line search. The picture deliberately omits the scalar coefficients \(a_i,b_i\), which are essential to the actual recursion; it is an order-of-operations illustration, **not** a complete numerical algorithm. MkDocs supports Play/Pause and reduced-motion fallback; [view the four-step static overview](../../assets/concept-animations/lbfgs-two-loop-still.svg) on GitHub.


### Two-loop recursion

Label the $\ell \le m$ stored pairs locally as $i=0,\ldots,\ell-1$, from oldest to newest, and set $\rho_i=1/(y_i^\top s_i)$. Start with $q=g_k$. The first loop runs **newest to oldest**, saving each scalar $a_i$:[^limited]

$$
a_i=\rho_i s_i^\top q,\qquad q\leftarrow q-a_i y_i.
$$

Next set $r=H_k^{(0)}q$. A common initial scale, using the newest valid pair, is[^liu]

$$
H_k^{(0)}=\gamma_k I,\qquad
\gamma_k=\frac{s_{\ell-1}^\top y_{\ell-1}}
{y_{\ell-1}^\top y_{\ell-1}}.
$$

With no stored pairs, choose a positive initial scale instead. The second loop runs **oldest to newest**, reusing the saved $a_i$:[^limited]

$$
b_i=\rho_i y_i^\top r,\qquad
r\leftarrow r+s_i(a_i-b_i),\qquad d_k=-r
\ \text{after the loop}.
$$

The scalars $a_i,b_i$ are recursion coefficients, separate from the line-search step length $\alpha_k$. The result is $r=H_k g_k$ without constructing $H_k$.

### Curvature and the line search

The inverse-BFGS update preserves positive definiteness when its starting matrix is positive definite and each retained pair satisfies $s_i^\top y_i>0$. Consequently, $g_k^\top d_k=-g_k^\top H_k g_k<0$ for $g_k\ne0$: the computed direction is a descent direction.[^limited] For a positive step along such a direction, the Wolfe curvature condition implies[^liu]

$$
g_{k+1}^\top d_k\ge c_2 g_k^\top d_k,\qquad 0<c_2<1,
$$

and hence, by substituting $s_k=\alpha_k d_k$,

$$
s_k^\top y_k
=\alpha_k(g_{k+1}-g_k)^\top d_k
\ge \alpha_k(c_2-1)g_k^\top d_k>0.
$$

This explains why the curvature condition matters beyond decreasing the loss; sufficient decrease alone does not give this guarantee. A zero inner product makes $\rho_i$ undefined, while a negative one removes the positive-definiteness guarantee. Do not insert such a pair into the unmodified recursion. Skipping it preserves the existing valid history; damping instead changes the curvature pair and requires a specified rule. Noisy gradient differences also require care; stochastic quasi-Newton variants need additional mechanisms rather than a direct substitution of unrelated minibatch gradients.[^stochastic]

### Worked example

These are illustrative arithmetic values, not benchmark measurements. Use one stored pair $s=(1,0)^\top$, $y=(2,1)^\top$, and current gradient $g=(3,4)^\top$. Then $\rho=1/2$ and $\gamma=2/5$.

| Stage | Value |
|---|---|
| First loop | $a=3/2$, $q=g-a y=(0,5/2)^\top$ |
| Initial scaling | $r_0=\gamma q=(0,1)^\top$ |
| Second loop | $b=\rho y^\top r_0=1/2$, $r=r_0+s(a-b)=(1,1)^\top$ |
| Direction | $d=-r=(-1,-1)^\top$, $g^\top d=-7<0$ |

For an independent check, the single inverse-BFGS update gives[^limited]

$$
H=(I-\rho s y^\top)(\gamma I)(I-\rho y s^\top)+\rho ss^\top
=\begin{pmatrix}3/5&-1/5\\-1/5&2/5\end{pmatrix}.
$$

Thus $Hg=(1,1)^\top$ matches the recursion, and $Hy=s$ checks the secant equation. This $2\times2$ matrix is formed only to verify the example; L-BFGS uses the stored pairs.

## Results

Liu and Nocedal report numerical experiments on large-scale test problems. The algorithm and scaling sections support the description above; their timing comparisons depend on the test problems and implementation. This page does not reproduce those experiments or quote their performance figures.[^liu]

## Limitations

- Classical L-BFGS uses gradients of a fixed objective. Differencing gradients from unrelated minibatches can mix curvature with sampling noise. Stochastic variants can use the same sample at both endpoints or construct curvature with Hessian-vector products, together with safeguards; minibatching is not inherently incompatible with limited-memory updates.[^stochastic]
- A line search is needed at each step, and each trial point costs a gradient evaluation.
- The memory $m$ limits how much curvature history is kept. Problems whose curvature changes quickly may need a larger $m$ or a restart.

## Connections

- [Second-Order and Quasi-Newton Methods](second-order.md) is the overview, where L-BFGS sits beside K-FAC and Shampoo.
- [Kronecker-factored curvature (K-FAC)](kfac/index.md) is the stochastic, neural-network-specific alternative.
- [SGD and momentum](sgd-and-momentum/index.md) is the first-order method that L-BFGS is typically compared with on the same problems.
- [Mathematics](../math/index.md) covers the Wolfe conditions and the Hessian used in the derivation.

## Applications

- Fitting logistic regression, conditional random fields and other models where the loss is smooth and deterministic.
- Scientific and engineering optimisation problems in which gradients are exact and affordable.

## Open questions

- How should the curvature pairs be built when the gradients are noisy, so that L-BFGS can be used in stochastic training?
- What is the best choice of $m$ for a given problem class?

[^limited]: Nocedal (1980), Sections 2 and 4, [*Updating Quasi-Newton Matrices with Limited Storage*](https://courses.grainger.illinois.edu/ece544na/fa2014/nocedal80.pdf).
[^liu]: Liu & Nocedal (1989), Algorithm 2.1 and Section 4, [author-hosted paper](https://users.iems.northwestern.edu/~nocedal/PDFfiles/limited-memory.pdf). The Wolfe inequalities and inverse-Hessian scaling are used here; the numerical example is original arithmetic.
[^stochastic]: Bottou, Curtis & Nocedal (2018), Section 6.2, [*Optimization Methods for Large-Scale Machine Learning*](https://arxiv.org/abs/1606.04838), especially curvature construction and positive-definiteness safeguards.

## References

### Seminal papers

- Nocedal, J. (1980). *Updating Quasi-Newton Matrices with Limited Storage*. Mathematics of Computation, 35(151), 773–782. https://courses.grainger.illinois.edu/ece544na/fa2014/nocedal80.pdf — Develops limited-storage updates and the recursive inverse-Hessian product; Sections 2 and 4 give the matrix properties and recursion.
- Liu, D. C. & Nocedal, J. (1989). *On the Limited Memory BFGS Method for Large Scale Optimization*. Mathematical Programming, 45, 503–528. https://doi.org/10.1007/BF01589116 — Studies L-BFGS scaling and reports its numerical performance on large problems.
- Martens, J. & Grosse, R. (2015). *Optimizing Neural Networks with Kronecker-factored Approximate Curvature*. ICML. https://arxiv.org/abs/1503.05671 — A stochastic curvature method for neural networks, contrasted with full-batch quasi-Newton.
- Amari, S. (1998). *Natural Gradient Works Efficiently in Learning*. Neural Computation, 10(2), 251–276. https://doi.org/10.1162/089976698300017746 — The natural-gradient idea that quasi-Newton methods approximate in a different way.

### Surveys and textbooks

- Nocedal, J. & Wright, S. J. (2006). *Numerical Optimization*. 2nd ed. Springer. https://doi.org/10.1007/978-0-387-40065-5 — Textbook treatment of quasi-Newton methods, including limited-memory updates and the Wolfe line search.
- Nocedal, J. & Wright, S. J. (2006). *Numerical Optimization*, Chapter 7: Large-Scale Unconstrained Optimization. Springer. https://doi.org/10.1007/978-0-387-40065-5_7 — The textbook chapter on large-scale unconstrained optimisation, the setting in which limited-memory methods are usually presented.
- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. arXiv:1606.04838. https://arxiv.org/abs/1606.04838 — Survey that discusses quasi-Newton methods and their use with stochastic gradients.
