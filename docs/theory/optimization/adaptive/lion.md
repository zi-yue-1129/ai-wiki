---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/math
tags:
  - optimization
  - adaptive methods
  - memory efficiency
aliases:
  - Lion
  - EvoLved Sign Momentum
  - 符號動量
---

# Lion

Lion is an optimiser discovered by program search, whose update uses only the sign of a momentum-based quantity. Nonzero sign components have equal magnitude, while weight decay can make the full parameter steps differ.[^update] It keeps a single momentum buffer, where Adam keeps two. Chen et al. (2023) introduced it, reporting gains in accuracy and compute on image, language and diffusion tasks. The parent overview is [Adaptive Methods](index.md).

## Overview

Lion trades the per-coordinate scaling of Adam for a sign operation. This removes the second-moment state and makes nonzero sign components uniform, which changes how the learning rate must be set.

## Problem

Adam's two state buffers double the memory needed by the optimiser. For large models, this state can limit the batch size or the model size, so a method with one buffer and comparable quality is attractive.

## Core idea

Compute the update from the sign of an interpolation between the momentum and the current gradient. The sign gives each coordinate the same step size, and the momentum buffer is updated separately with a different decay rate.

## Algorithm

Use the old momentum $m_{t-1}$ to form the current direction, then store the new momentum with a separate decay. With learning rate $\eta$ and decoupled weight decay $\lambda$:[^update]

$$
\begin{aligned}
c_t&=\beta_1m_{t-1}+(1-\beta_1)g_t,\\
\theta_{t+1}&=(1-\eta\lambda)\theta_t\\
&\quad-\eta\operatorname{sign}(c_t),\\
m_t&=\beta_2m_{t-1}+(1-\beta_2)g_t.
\end{aligned}
$$

The sign operation is elementwise, with $\operatorname{sign}(0)=0$. Only the **nonzero sign component** has magnitude $\eta$; the full update also contains $-\eta\lambda\theta_t$, which depends on the parameter value.

### Direction and stored momentum can disagree

In the animation's second step, the old momentum is $0.26$, the gradient is $-1$, and the illustrative decays are $\beta_1=0.8$, $\beta_2=0.7$. This gives $c_t=0.008$ but $m_t=-0.118$. The current sign component therefore moves the parameter downward, even though the newly stored momentum is negative. Taking the sign of $m_t$ would implement a different rule.[^update]

### Separate the sign step from weight decay

For a constructed three-coordinate example, let $\theta_t=(2,-3,4)$, $c_t=(0.008,-0.5,0)$, $\eta=0.1$ and $\lambda=0.2$:

| Coordinate | Sign component | Full update |
|---|---|---|
| 1 | $-0.1$ | $-0.14$ |
| 2 | $+0.1$ | $+0.16$ |
| 3 | $0$ | $-0.08$ |

The new parameters are $(1.86,-2.84,3.92)$. In coordinate 3, a zero sign still leaves a decay contribution. The decay uses the old parameter value and is added outside the sign operation.[^update] These values are illustrative arithmetic, not model measurements or recommended hyperparameters.

[^update]: Chen et al. (2023), Algorithm 2 and Program 1, listed in References; the [full paper](https://arxiv.org/pdf/2302.06675) separates the sign update, weight decay and momentum update. The authors' implementation in References follows this order.


<img data-source-asset-urls src="../../../assets/concept-animations/lion-sign-momentum-still.svg" data-motion-src="../../../assets/concept-animations/lion-sign-momentum-motion.svg" data-still-src="../../../assets/concept-animations/lion-sign-momentum-still.svg" alt="Five-step Lion gradient sequence, interpolated momentum signal and equal-length sign-based parameter steps" width="640" height="360" loading="lazy">

*Original teaching animation (CC BY-SA 4.0).* In this **illustrative, one-coordinate** example, $g_t=(-1,-1,1,-1,1)$, $m_0=0.8$, $\beta_1=0.8$ and $\beta_2=0.7$. The orange bars show $c_t=\beta_1m_{t-1}+(1-\beta_1)g_t$, while the blue bars show the current gradients. The green or amber arrows show $\Delta\theta_t=-\eta\operatorname{sign}(c_t)$ **before adding decoupled weight decay**: nonzero sign steps have equal magnitude even though the gradients and $c_t$ differ. At $t=1$ and $t=2$, a negative current gradient still produces a positive $c_t$, demonstrating momentum's influence. The schematic numbers and trajectory are **not measured training results**; the example uses non-default hyperparameters solely for clarity. The indicator sweeps through five time steps; on the MkDocs site use Play/Pause (keyboard accessible), or consult the [GitHub-readable static fallback](../../../assets/concept-animations/lion-sign-momentum-still.svg). This animation omits weight decay and parameter trajectories; refer to [Chen et al. (2023)](https://arxiv.org/abs/2302.06675).

The blend bars share an exact scale of 100 SVG units per unit of $c_t$ (so the small positive second blend is genuinely small). The cursor visits steps in increasing order, holds at step 5, then restarts; motion between columns is a reading guide, not an intermediate optimiser state.

## Key results

The abstract reports that Lion improves ViT accuracy on ImageNet by up to 2% and saves up to 5× pre-training compute on JFT. It reports diffusion-model FID gains with up to 2.3× less training compute, and language results similar to or better than Adam. The abstract notes that Lion needs a smaller learning rate than Adam, because the sign update has a larger norm.

## Limitations

- The sign discards magnitude information, so coordinates with very different gradient scales are treated alike in each step.
- The learning rate and weight decay must be retuned relative to Adam, since the update norm differs.
- The results cover specific tasks, and the abstract makes no claim for every architecture.

## Connections

- [Adaptive Methods](index.md) is the overview where Lion sits beside Adam, AdamW and the memory-light variants.
- [Adam](adam.md) is the two-buffer method that Lion simplifies.
- [AdamW](adamw.md) provides the decoupled weight decay that Lion also uses.
- [Adafactor](adafactor.md) is another memory-saving approach, which factorises the second moment instead of removing it.

## Applications

- Training vision transformers and diffusion models, where the paper reports gains.
- Pre-training large models where optimiser memory is a bottleneck.

## Open questions

- Why does the sign update work as well as it does, and does it generalise across tasks beyond those reported?
- How should the learning rate be scaled when moving between Adam and Lion?

## References

### Seminal papers

- Chen, X., Liang, C., Huang, D., Real, E., Wang, K., Liu, Y., Pham, H., Dong, X., Luong, T., Hsieh, C.-J., Lu, Y. & Le, Q. V. (2023). *Symbolic Discovery of Optimization Algorithms*. arXiv. https://arxiv.org/abs/2302.06675 — Introduces Lion, a sign-based optimiser that keeps a single momentum buffer.
- Kingma, D. P. & Ba, J. (2015). *Adam: A Method for Stochastic Optimization*. ICLR. https://arxiv.org/abs/1412.6980 — The two-buffer method that Lion is compared against.
- Loshchilov, I. & Hutter, F. (2017). *Decoupled Weight Decay Regularization*. ICLR. https://arxiv.org/abs/1711.05101 — The decoupled weight decay used in Lion's update.
- Shazeer, N. & Stern, M. (2018). *Adafactor: Adaptive Learning Rates with Sublinear Memory Cost*. ICML 2018, PMLR 80, pp. 4596–4604. https://proceedings.mlr.press/v80/shazeer18a.html — Another memory-saving adaptive method, for comparison.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — Survey of adaptive stochastic methods and their trade-offs in large-scale training.

### Official implementation

- Google Research (2023). *lion_pytorch.py*. https://github.com/google/automl/blob/master/lion/lion_pytorch.py — Authors' implementation, separating parameter decay, the sign of the old-momentum blend and the stored momentum update. Accessed 2026-12-22.
