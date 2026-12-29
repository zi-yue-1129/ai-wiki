---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/math
tags:
  - optimization
  - adaptive methods
aliases:
  - RMSProp
  - Root mean square propagation
  - 均方根傳播
---

# RMSProp

RMSProp scales each parameter's step by a running average of its recent squared gradients, rather than by the sum over all of training. The average discounts old gradients; actual steps still depend on the current gradient and learning-rate schedule. Hinton's lecture slides introduce the method and credit Tijmen Tieleman's unpublished work.[^lecture] The parent overview is [Adaptive Methods](index.md).

## Overview

RMSProp is a small change to AdaGrad: an exponential moving average replaces the cumulative sum. Adam also tracks squared gradients, but uses bias correction as well as a first-moment estimate. Setting Adam's momentum coefficient to zero therefore does not by itself recover this RMSProp update.[^bias]

## Problem

AdaGrad's accumulated sum is nondecreasing and can keep growing, reducing its effective learning rate. In non-convex deep networks, this decay can stop learning long before a good solution is reached.

## Core idea

Keep an exponential average of each coordinate's squared gradients, and divide the gradient by its square root. Older observations receive exponentially smaller weights, with the decay rate controlling how quickly their influence fades.[^lecture]

## Algorithm

The following is the **uncentered, momentum-free** variant. Let $g_t$ be the gradient, $\eta$ the learning rate, $0\leq\beta<1$ the decay, and $v_0=0$ the initial squared-gradient accumulator.[^implementation] The elementwise updates are

$$
v_t = \beta v_{t-1} + (1-\beta)g_t\odot g_t,
$$

$$
\theta_{t+1}=\theta_t-\eta\frac{g_t}{\sqrt{v_t}+\epsilon}.
$$

Here $\epsilon>0$ stabilises the denominator and is added **after** the square root, as in PyTorch's RMSprop. An old squared gradient's contribution is multiplied by $\beta$ at every subsequent step; there is no hard cutoff after a fixed number of steps.

### Zero initialisation and early steps

For one coordinate with a constant nonzero gradient $g$, zero initialisation and **$\epsilon=0$ for this calculation**, the recurrence gives

$$
\begin{aligned}
v_t&=(1-\beta^t)g^2,\\
|\Delta\theta_t|&=\frac{\eta}{\sqrt{1-\beta^t}}.
\end{aligned}
$$

Here $\Delta\theta_t=\theta_{t+1}-\theta_t$. For an illustrative $\beta=0.9$, $g=2$ and $\eta=0.1$, the first accumulator is $v_1=0.4$ and the first update magnitude is about $0.3162$, approaching $0.1$ as the accumulator warms up. Thus the nominal learning rate is not a per-coordinate step bound. Adam's second-moment bias correction would divide $v_t$ by $1-\beta^t$; it is absent from this RMSProp rule.[^bias]

The animation below deliberately starts at $v_0=(1,1)$, so it illustrates changing gradients rather than this zero-initialisation example.

### Epsilon placement and implementation options

The two denominators below are different algorithms for the same literal $\epsilon$. For a **constructed scalar example** with $g=10^{-4}$, $v=10^{-8}$, $\epsilon=10^{-8}$ and $\eta=1$:

| Epsilon placement | Denominator | Update magnitude |
|---|---|---|
| After the root | $\sqrt v+\epsilon$ | $0.9999$ |
| Inside the root | $\sqrt{v+\epsilon}$ | $0.7071$ |

The magnitudes are rounded to four decimal places. PyTorch's API note explicitly distinguishes its placement from TensorFlow's.[^implementation] Record the formula, accumulator initialisation, decay, momentum and centered setting when reproducing an experiment. With momentum enabled, the scaled gradients also feed a momentum buffer; with centering enabled, the square of a running mean gradient is subtracted from the second-moment estimate. Those variants are not represented by the two basic updates above.

[^lecture]: Hinton, with Srivastava and Swersky, Lecture 6e in References; the RMSProp slides credit Tijmen Tieleman's unpublished work.
[^bias]: Kingma and Ba (2015), §3 and §5, listed in References, discuss zero-initialisation bias and differences from RMSProp.
[^implementation]: PyTorch 2.13's *RMSprop* API documentation, listed in References; its algorithm and notes specify zero initialisation, optional momentum/centering and epsilon placement.

![Four-stage RMSProp animation comparing coordinate-wise gradient magnitudes, squared-gradient exponential averages and scaled steps.](../../../assets/concept-animations/rmsprop-adaptive-memory-motion.svg)

*Original teaching animation, CC BY-SA 4.0.* The two coordinates have gradients (4, 1), (4, 1), (1, 4), (1, 4). With illustrative $\beta=0.5$, $v_0=(1,1)$, $\epsilon=0$ and $\eta=1$, the EMA values are (8.50, 1.00), (12.25, 1.00), (6.63, 8.50) and (3.81, 12.25). Blue bars show gradient magnitudes; teal bars show $|g_t|/\sqrt{v_t}$, **before applying the negative update sign**. This toy calculation is not a measured training trajectory, and its hyperparameters are chosen for visibility rather than as recommended defaults. MkDocs provides Play/Pause and a reduced-motion fallback; [view the four-step static overview](../../../assets/concept-animations/rmsprop-adaptive-memory-still.svg) on GitHub.

## Key results

This page quotes no benchmark numbers. The lecture slides describe the squared-gradient averaging idea; Kingma and Ba (2015) discuss how Adam differs in its momentum construction and bias correction.[^lecture][^bias]

## Limitations

- The basic rule lacks zero-initialisation bias correction, so early updates can be larger than their steady-gradient limit.
- The momentum-free rule does not smooth update directions; implementations can optionally add momentum.[^implementation]
- The decay rate and learning rate both need tuning.

## Connections

- [AdaGrad](adagrad.md) is the method RMSProp modifies, by replacing the sum with an average.
- [Adam](adam.md) adds momentum and bias correction to the same scaling.
- [Adaptive Methods](index.md) is the overview where RMSProp sits beside the other per-coordinate variants.

## Applications

- Training recurrent networks and early deep models, where it was widely used before Adam became the default.

## Open questions

- Does the choice of decay rate matter as much as the learning rate for non-stationary gradients?
- How does RMSProp's behaviour change when it is combined with the bias correction of Adam?

## References

### Seminal papers

- Hinton, G., with Srivastava, N. and Swersky, K. *Neural Networks for Machine Learning, Lecture 6e: rmsprop — Divide the gradient by a running average of its recent magnitude*. University of Toronto lecture slides. https://www.cs.toronto.edu/~hinton/coursera/lecture6/lec6.pdf — Introduces squared-gradient averaging, credits Tieleman's unpublished work and discusses momentum extensions.
- Duchi, J., Hazan, E. & Singer, Y. (2011). Adaptive Subgradient Methods for Online Learning and Stochastic Optimization. *Journal of Machine Learning Research*, 12. https://jmlr.org/papers/v12/duchi11a.html — The cumulative-sum method that RMSProp replaces with an average.
- Kingma, D. P. & Ba, J. (2015). *Adam: A Method for Stochastic Optimization*. ICLR. https://arxiv.org/abs/1412.6980 — Uses the same exponential average of squared gradients, with momentum and bias correction.
- Loshchilov, I. & Hutter, F. (2019). *Decoupled Weight Decay Regularization*. ICLR 2019. https://arxiv.org/abs/1711.05101 — The decoupled weight decay used with adaptive methods of this family. Checked: the ICLR 2019 poster page https://iclr.cc/virtual/2019/poster/935 lists the same title.

### Official documentation

- PyTorch contributors. *RMSprop*, PyTorch 2.13 API documentation. https://docs.pytorch.org/docs/2.13/generated/torch.optim.RMSprop.html — Specifies accumulator initialisation, optional momentum and centering, and epsilon placement. Accessed 2026-12-19.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — Survey of adaptive stochastic methods and their trade-offs.
