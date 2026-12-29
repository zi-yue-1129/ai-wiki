---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/math
  - theory/deep-learning
tags:
  - optimization
  - sharpness
  - scale invariance
aliases:
  - ASAM
  - Adaptive sharpness-aware minimisation
  - 自適應銳度感知最小化
---

# Adaptive Sharpness-Aware Minimisation (ASAM)

ASAM is a variant of [SAM](sharpness-aware-minimisation.md) whose neighbourhood is scaled by the size of each weight. Because of that scaling, its sharpness measure does not change when the weights of a network are rescaled without changing the function it computes. Kwon et al. (2021) introduced it at ICML 2021.

## Overview

Like SAM, ASAM wraps a base optimiser and takes two gradient evaluations per step. The change is in the shape of the neighbourhood the perturbation may reach, not in the outer training loop.

## Problem

SAM uses a ball of fixed radius $\rho$ in weight space. Many networks have layers, such as ReLU networks followed by batch normalisation, that let the weights be rescaled while the function stays the same. Under such a rescaling the fixed-radius sharpness changes, so a measured sharpness can be a poor guide to generalisation. The paper notes that the appropriate $\rho$ for SAM depends on the scale of the weights along the training trajectory.

## Core idea

Define the neighbourhood relative to the weights: a perturbation may be large where the weights are large and small where they are small. Sharpness is then measured in a scale-invariant way, and the training objective follows from the same neighbourhood.

## Algorithm

ASAM defines adaptive sharpness with a normalisation operator $T_w$. The paper's element-wise choice is

$$
T_w = \mathrm{diag}(|w_1|, \ldots, |w_k|).
$$

The adaptive sharpness is

$$
\max_{\|T_w^{-1}\varepsilon\|_p \le \rho} L_S(w + \varepsilon) - L_S(w),
$$

where $1 \le p \le \infty$. Its first-order approximation for $p = 2$ gives the perturbation

$$
\hat\varepsilon(w) = \rho\,\frac{T_w^2 \nabla_w L_S(w)}{\|T_w \nabla_w L_S(w)\|_2}.
$$

The training step then uses the gradient at the perturbed point, exactly as in SAM:

$$
g = \nabla_w L_B\big(w + \hat\varepsilon(w)\big).
$$

The paper also gives a filter-wise choice of $T_w$ for convolutional layers, in which the diagonal entries for a filter use that filter's $\ell_2$ norm and the remaining weights use absolute values.


### Why the perturbation contains two weight scalings

For $p=2$, fix $T_w$ at the current weights and let $g_0=\nabla L_B(w)$. With the change of coordinates $u=T_w^{-1}\varepsilon$, the linearised inner problem maximises $(T_w g_0)^\top u$ over $\|u\|_2\le\rho$. Cauchy–Schwarz gives, when $T_w g_0\ne0$,

$$u^\star=\rho\,\frac{T_w g_0}{\|T_w g_0\|_2},\qquad \hat\varepsilon=T_w u^\star.$$

One scaling converts the gradient into the normalised coordinates; the other maps the displacement back to weight coordinates. This explains the $T_w^2$ numerator. Normalising $T_w^2g_0$ by its own Euclidean norm would define a different perturbation.

### One two-gradient update

Algorithm 1 uses the same mini-batch $B$ for both gradients and updates from the original weights:[^asam-step]

1. Save $w$ and evaluate $g_0$ there; form $T_w$ and $\hat\varepsilon$.
2. Evaluate $g_1=\nabla L_B(q)$ at the temporary point $q=w+\hat\varepsilon$. Treat the computed perturbation as constant in this gradient; differentiating through its construction would implement a different update.
3. Restore the original $w$, then apply the base update once. For the paper's SGD form, this is $w_{\mathrm{next}}=w-\alpha(g_1+\lambda w)$.

Here $\alpha$ is the learning rate and $\lambda$ the weight-decay coefficient. The temporary ascent displacement is a probe, not part of the stored parameter update.

### Constructed quadratic example

Use $L_B(w)=\tfrac12(w_1^2+w_2^2)$, $w=(2,1)$, $\rho=0.1$ and plain SGD with $\alpha=0.1$, no momentum and $\lambda=0$. All weights are nonzero; this example omits the stabiliser. Then $g_0=(2,1)$, $T_w=\operatorname{diag}(2,1)$ and $\|T_wg_0\|_2=\sqrt{17}$, so

$$\hat\varepsilon=\frac{0.1}{\sqrt{17}}(8,1)\approx(0.194029,0.024254).$$

The weighted norm $\|T_w^{-1}\hat\varepsilon\|_2$ is exactly $0.1$. For this quadratic, $g_1=q$:

| Quantity | Coordinates, rounded to six decimals |
| --- | --- |
| Temporary probe $q$ | $(2.194029,\ 1.024254)$ |
| Correct update $w-0.1g_1$ | $(1.780597,\ 0.897575)$ |
| Updating from $q$ instead: $q-0.1g_1$ | $(1.974626,\ 0.921828)$ |

The last row differs from the correct update by exactly $\hat\varepsilon$ before rounding. This is an analytic calculation with invented inputs, not an ASAM benchmark or a claim that the linearised perturbation exactly solves the nonlinear inner maximisation.

### Visualising the adaptive neighbourhood

<div role="region" tabindex="0" aria-label="Horizontally scrollable animation diagram" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img src="../../assets/concept-animations/asam-neighborhood-still.svg" data-motion-src="../../assets/concept-animations/asam-neighborhood-motion.svg" data-still-src="../../assets/concept-animations/asam-neighborhood-still.svg" data-source-asset-urls="true" style="width:640px;min-width:640px;max-width:none;height:auto" alt="A rotating gradient direction produces a circular SAM perturbation and a weight-scaled elliptical ASAM perturbation; the maximum first-order steps differ." width="640" height="360" />
</div>
</div>

*Original continuous teaching animation (CC BY-SA 4.0).* The dashed ray is a gradient direction; the orange arrow is the maximiser of its first-order loss increase over each neighbourhood. For the **illustrative** weights $w=(2,1)$, radius $\rho=0.8$, and $T_w=\operatorname{diag}(2,1)$, the SAM ball has radius $0.8$ and the ASAM ellipse has semiaxes $1.6$ and $0.8$. For gradient $g=(1,1)$, the SAM displacement is $(0.566,0.566)$ while ASAM gives $(1.431,0.358)$ (rounded). The angle sweeps between $0^\circ$ and $90^\circ$; the endpoints follow the respective first-order solutions, with interpolated motion between sample angles. These are **analytic toy values, not a training trajectory or a measured generalisation result**. The MkDocs player provides Play/Pause with keyboard access and a reduced-motion still; the [GitHub-readable static comparison](../../assets/concept-animations/asam-neighborhood-still.svg) works without scripting.

On narrow screens, swipe horizontally or focus the region and use the left/right arrow keys. The toy uses nonzero weights and omits stabilisation. Zero coordinates make the raw diagonal operator singular; the paper uses $T_w+\eta I$ with $\eta>0$ for stability. A zero weighted gradient also requires an explicit zero-gradient convention rather than division by zero.

## Key results

The paper reports mean and standard deviation over several runs, for maximum test accuracy:

- **CIFAR-10, DenseNet-121**: SAM 92.00 ± 0.17; ASAM 93.33 ± 0.04 (5 runs).
- **CIFAR-10, WideResNet-28-10**: SAM 96.98 ± 0.04; ASAM 97.28 ± 0.07 (5 runs).
- **ImageNet, ResNet-50**, top-1 accuracy: SAM 76.39 ± 0.03; ASAM 76.63 ± 0.18 (3 runs).

The paper states that ASAM "generally surpasses SGD and SAM". The gains over SAM in these tables are small, mostly a fraction of a percentage point.

## Limitations

- The gains over SAM are small in the paper's own tables. On ImageNet the difference is within a few standard deviations of the runs.
- The choice of $T_w$ is a design decision. The element-wise and filter-wise versions define different neighbourhoods, and the paper does not claim that either is optimal.
- The paper says the appropriate $\rho$ for ASAM does not depend on the weight scale in the way SAM's does, but it does not give a shared default. Values of $\rho$ are therefore not directly comparable between SAM and ASAM.
- The paper gives no explicit per-step cost for ASAM. Since the update has the same two-gradient structure as SAM's, the inferred cost is the same as SAM's, plus the cost of applying $T_w$.

## Connections

- [SAM](sharpness-aware-minimisation.md) is the fixed-radius method that ASAM modifies. Read it first.
- [Convergence, Loss Landscapes and Sharpness](theory-and-landscapes.md) is the overview that places both methods among the landscape results.
- [Sharp minima](sharp-minima.md) is the flatness hypothesis that the scale-invariance argument refines.
- [Adaptive methods](adaptive/index.md) also rescale updates by weight-dependent quantities, though Adam and its relatives do it with gradient statistics rather than with the weights.

## Applications

- Training convolutional image classifiers on CIFAR-10 and ImageNet, the benchmarks the paper reports.

## Open questions

- Does scale invariance explain the generalisation gains, or does the gain come from the change in effective neighbourhood size?
- How should $T_w$ be chosen for architectures beyond the ones the paper tests?

[^asam-step]: Kwon et al. (2021, below), §4 and Algorithm 1 specify the $p=2$ perturbation and update from the original weights; §3 describes stabilisation with $T_w+\eta I$. https://arxiv.org/pdf/2102.11600

## References

### Seminal papers

- Kwon, J., Kim, J., Park, H. & Choi, I. K. (2021). *ASAM: Adaptive Sharpness-Aware Minimization for Scale-Invariant Learning of Deep Neural Networks*. ICML 2021, PMLR 139. https://arxiv.org/abs/2102.11600 — Defines scale-invariant adaptive sharpness and the ASAM objective, and reports small gains over SAM on CIFAR-10 and ImageNet.
- Foret, P., Kleiner, A., Mobahi, H. & Neyshabur, B. (2021). *Sharpness-Aware Minimization for Efficiently Improving Generalization*. ICLR 2021. https://arxiv.org/abs/2010.01412 — The fixed-radius method that ASAM modifies.
- Keskar, N. S., et al. (2017). *On Large-Batch Training for Deep Learning: Generalization Gap and Sharp Minima*. ICLR 2017. https://arxiv.org/abs/1609.04836 — The sharp-minima hypothesis that the adaptive measure is meant to test.
- Dinh, L., Pascanu, R., Bengio, S. & Bengio, Y. (2017). *Sharp Minima Can Generalize For Deep Nets*. ICML 2017, PMLR 70. https://proceedings.mlr.press/v70/dinh17b.html — Shows that reparametrisation changes sharpness without changing the function, which is the problem ASAM addresses.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — Survey of the stochastic gradient methods that both SAM and ASAM wrap.
