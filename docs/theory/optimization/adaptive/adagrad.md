---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/math
tags:
  - optimization
  - adaptive methods
  - sparse features
aliases:
  - AdaGrad
  - Adaptive gradient
  - 自適應梯度
---

# AdaGrad

AdaGrad scales the step size of each parameter by the square root of the sum of all its past squared gradients. Coordinates with large accumulated squared gradients receive smaller scaling gains; the actual update also depends on the current gradient. Duchi, Hazan and Singer (2011) introduced it for online learning and stochastic optimisation. The parent overview is [Adaptive Methods](index.md).

## Overview

AdaGrad is the first widely used per-coordinate adaptive method. Its later variants, RMSProp and Adam, replace the running sum with an exponential average, which fixes its main weakness.

## Problem

With a single global learning rate, features that occur rarely receive tiny updates, while frequent features receive large ones. In sparse problems such as text with bag-of-words features, the learning rate must suit both kinds of coordinate.

## Core idea

Keep, for each coordinate \(i\), the running sum of its squared gradients. Divide the step on that coordinate by the square root of the sum. The accumulator controls a scaling gain, which multiplies the current gradient to produce the actual update.

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Concept animation; focus to scroll horizontally">
<img data-source-asset-urls src="../../../assets/concept-animations/adagrad-coordinate-gain-still.svg" data-motion-src="../../../assets/concept-animations/adagrad-coordinate-gain-motion.svg" data-still-src="../../../assets/concept-animations/adagrad-coordinate-gain-still.svg" alt="AdaGrad continuously reveals frequent and sparse gradients, their accumulated squared gradients, and their inverse-root coordinate gains" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>

*Original, continuously animated teaching graphic (CC BY-SA 4.0).* The orange dots are six **illustrative** gradient observations: the frequent coordinate has `g = (1, 1, 1, 1, 1, 1)`, while the sparse coordinate has `g = (1, 0, 0, 0, 1, 0)`. Each expanding bar represents the history `G_t = Σ g_s²`; the lines show the inverse-root gain `1 / √G_t` after observing each gradient. The frequent coordinate's gain falls every step, whereas the sparse coordinate retains its gain until the next nonzero observation. **The gain is not the actual parameter update:** a zero gradient still produces a zero update. The example sets `η = 1` and omits `ε` only for display; it is not a measured optimisation trajectory. Use the MkDocs Play/Pause control, or view the [GitHub-readable static comparison](../../../assets/concept-animations/adagrad-coordinate-gain-still.svg). Based on the update in [Duchi et al. (2011)](https://jmlr.org/papers/v12/duchi11a.html).


### Interactive calculation lab

<div data-adaptive-lab="adagrad" data-lang="en"></div>

Use **Play/Pause, Previous/Next, the seek slider, and 0.5×/1×/2× playback speed**, all keyboard-operable. Reduced-motion preferences prevent automatic playback. All values are **constructed examples, not measured model trajectories**. GitHub displays the reviewed static SVG; MkDocs provides stepwise numerical exploration. [Open the continuous SVG animation](../../../assets/concept-animations/adagrad-coordinate-gain-motion.svg).

## Algorithm

Let \(g_t\) be the gradient at step \(t\), and \(G_{t} = \sum_{s \le t} g_s \odot g_s\) the accumulated squared gradients, with \(\odot\) the elementwise product. The update is

$$
\theta_{t+1}=\theta_t-\eta\frac{g_t}{\sqrt{G_t}+\epsilon}.
$$

where the division is elementwise, \(\eta\) is the base learning rate, and \(\epsilon\) is a small constant for numerical stability.



### Coordinate gain is not the update magnitude

For the unconstrained diagonal rule above, take $G_0=0$, fixed $\eta>0$ and $\epsilon>0$, with no weight decay. For one coordinate, define the gain $a_t$ and actual change $\Delta\theta_t$:

$$
\begin{aligned}
G_t&=G_{t-1}+g_t^2,\\
a_t&=\frac{\eta}{\sqrt{G_t}+\epsilon},\\
\Delta\theta_t&=-a_tg_t.
\end{aligned}
$$

The accumulator cannot decrease, so the gain cannot increase. The actual change also depends on the current gradient; it need not shrink at every step.[^gain] A zero gradient leaves $G_t$ unchanged and gives a zero update. With positive epsilon this also holds before any nonzero gradient; omitting epsilon there would give the undefined ratio $0/0$.

For an **illustrative sequence**, use $g_t=(1,0,3)$ and $\eta=1$. Set $\epsilon=0$ only for this table; its first gradient is nonzero:

| Step | Accumulator $G_t$ | Gain $a_t$ | Actual change |
|---|---|---|---|
| 1 | $1$ | $1$ | $-1$ |
| 2 | $1$ | $1$ | $0$ |
| 3 | $10$ | $1/\sqrt{10}$ | $-3/\sqrt{10}$ |

The gain decreases at step 3, but the update magnitude rises from zero to about $0.9487$. These are constructed calculations, not a measured training trajectory.

### A bound for this basic rule

Because $G_t$ includes the current squared gradient, $\sqrt{G_t}\geq |g_t|$. Consequently,

$$
|\Delta\theta_t|
=\frac{\eta|g_t|}{\sqrt{G_t}+\epsilon}
\leq\eta.
$$

This is a per-coordinate bound for the stated rule, not a convergence guarantee or a bound on a vector's total norm. Nondecreasing accumulation also does not imply unbounded growth: after the final nonzero gradient, the accumulator and gain remain constant. The concern about diminishing gains applies when squared gradients keep accumulating.[^gain]

[^gain]: Duchi, Hazan and Singer (2011), listed in References, develop diagonal adaptive scaling in the [original paper](https://jmlr.org/papers/volume12/duchi11a/duchi11a.pdf). Zeiler (2012), §2.2, discusses AdaGrad's accumulating denominator. The examples and bound here spell out the basic unregularised update shown above.

## Key results

The abstract of Duchi et al. (2011) presents a family of subgradient methods that dynamically incorporate knowledge of the geometry of the data observed in earlier iterations. It describes the effect as finding needles in haystacks, meaning rare but informative features are no longer drowned out by frequent ones. This page does not quote numerical results, because the abstract gives none.

## Limitations

- The accumulated sum never decreases, so the coordinate gain cannot increase when the base learning rate is fixed. Training can stall before convergence, especially in deep networks, which motivated RMSProp and Adam.
- The base learning rate still needs tuning, and the best value depends on the problem.
- The diagonal rule stores one accumulator per parameter; methods that also store momentum need additional state.

## Connections

- [Adaptive Methods](index.md) is the overview where AdaGrad sits beside RMSProp, Adam and the later variants.
- [RMSProp](rmsprop.md) replaces the sum with an exponential average, which discounts older gradients rather than keeping a cumulative sum.
- [Adam](adam.md) combines the per-coordinate scaling with a momentum term and bias correction.
- [Shampoo](../shampoo.md) extends the per-coordinate idea to full matrix preconditioners.

## Applications

- Training linear models and embeddings on sparse features, where the method was designed to help.
- Early deep-learning experiments, before the exponential-average variants became standard.

## Open questions

- Can the accumulator be reset or decayed in a principled way without losing the benefit on sparse features?
- How does AdaGrad's geometry-aware scaling compare with the matrix preconditioners of Shampoo and SOAP on deep networks?

## References

### Seminal papers

- Duchi, J., Hazan, E. & Singer, Y. (2011). Adaptive Subgradient Methods for Online Learning and Stochastic Optimization. *Journal of Machine Learning Research*, 12, 2121–2159. https://jmlr.org/papers/v12/duchi11a.html — Introduces AdaGrad, which scales each coordinate by its accumulated squared gradients.
- McMahan, H. B. & Streeter, M. (2010). *Adaptive Bound Optimization for Online Convex Optimization*. arXiv. https://arxiv.org/abs/1002.4908 — An earlier analysis of per-coordinate adaptive step sizes for online convex optimisation, from the same line of work as AdaGrad.
- Zeiler, M. D. (2012). *ADADELTA: An Adaptive Learning Rate Method*. arXiv. https://arxiv.org/abs/1212.5701 — Replaces AdaGrad's ever-growing sum with a decaying average and needs no manually tuned global learning rate.
- Gupta, V., Koren, T. & Singer, Y. (2018). *Shampoo: Preconditioned Stochastic Tensor Optimization*. arXiv. https://arxiv.org/abs/1802.09568 — Extends the per-coordinate AdaGrad idea to full matrix preconditioners.
- Kingma, D. P. & Ba, J. (2015). *Adam: A Method for Stochastic Optimization*. ICLR. https://arxiv.org/abs/1412.6980 — Combines the per-coordinate scaling with momentum and bias correction.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — Survey of adaptive stochastic methods and their trade-offs in large-scale training.
