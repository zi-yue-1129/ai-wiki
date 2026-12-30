---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/math
tags:
  - optimization
  - learning rate
aliases:
  - Cyclical learning rates
  - CLR
  - Learning-rate range test
  - 循環學習率
---

# Cyclical Learning Rates

Cyclical learning rates (CLR) vary the learning rate between a lower and an upper bound, repeatedly, instead of decaying it monotonically. Smith (2017) proposed the method and found the bounds with a short test in which the rate increases linearly. The parent overview is [Learning-Rate Schedules and Warm-up](learning-rate-schedules.md).

## Overview

Most schedules assume the rate should only fall over time. Smith argues that a larger rate lets the optimiser cross saddle-point plateaus more quickly, while a smaller rate lets it settle into a minimum. Cycling between the two covers both needs without a fixed decision about when to lower the rate.

## Problem

The learning rate is, in the paper's words, "the most important hyper-parameter to tune" for deep networks. Finding a good constant rate, or a good decay schedule, takes many training runs. Smith asks whether a simple, cheap rule can find a useful range of rates and then cycle within it.

## Core idea

Estimate two bounds, \(\eta_{\min}\) and \(\eta_{\max}\), with a learning-rate range test: increase the rate linearly over several epochs and watch the accuracy. Then cycle the rate between those bounds for the rest of training.

### Schedule in motion: triangular versus triangular2

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Learning-rate schedule animation">
<div style="width:640px">
<img data-source-asset-urls src="../../assets/concept-animations/clr-triangular2-sweep-still.svg" data-motion-src="../../assets/concept-animations/clr-triangular2-sweep-motion.svg" data-still-src="../../assets/concept-animations/clr-triangular2-sweep-still.svg" style="display:block;width:640px;height:auto" alt="Triangular and triangular2 schedules share a time cursor: fixed peaks versus amplitudes halved each cycle.">
</div>
</div>

*Original animation by AI Wiki, CC BY-SA 4.0.*

The shared time cursor compares **triangular** (teal, fixed peaks) with **triangular2** (orange, halved amplitudes) over three equal-duration cycles. With illustrative bounds \(\eta_{\min}=0.10\), \(\eta_{\max}=1.00\) and half-cycle length \(s=2\), triangular reaches 1.00 every cycle, while triangular2 peaks at **1.00, 0.55, 0.325**. Both markers follow the same schedule time; where the curves coincide in cycle 1, their markers overlap. These are prescribed learning rates, **not model weights, accuracy or measured training results**.

The triangular2 envelope can be read directly from the three peaks: the excursion above the fixed lower bound is proportional to \(1,\;1/2,\;1/4\) for cycles 1–3. More generally, for zero-indexed cycle \(k\), the peak is \(\eta_{\min}+(\eta_{\max}-\eta_{\min})/2^k\). This is a schematic schedule, not an empirical training trace.

On MkDocs, use **Play/Pause** (Tab, Enter or Space); reduced-motion preferences show the static comparison. On small screens, focus the figure and use the arrow keys to scroll. The earlier single-policy view remains available as a [triangular2 animation](../../assets/concept-animations/clr-triangular2-motion.svg) and [static diagram](../../assets/concept-animations/clr-triangular2-still.svg).

Comparison figure: [static preview](../../assets/concept-animations/clr-triangular2-sweep-still.svg) · [complete animation](../../assets/concept-animations/clr-triangular2-sweep-motion.svg).

## Algorithm

**Range test.** Train for a few epochs while the rate rises linearly from a small value to a large one, and plot accuracy against the rate. The lower bound is where accuracy starts to rise. The upper bound is where accuracy slows, becomes erratic, or starts to fall. The paper suggests setting the lower bound to one third or one quarter of the upper bound. The test takes 8 epochs for CIFAR-10 and 4 epochs for GoogLeNet in the paper.

**Cycle policies.** With a step size \(s\) measured in iterations and \(t\) the current iteration, the *triangular* policy uses

\[
\mathrm{cycle} = \left\lfloor 1 + \frac{t}{2s} \right\rfloor,\qquad x = \left|\frac{t}{s} - 2\,\mathrm{cycle} + 1\right|,\qquad \eta_t = \eta_{\min} + (\eta_{\max} - \eta_{\min})\max(0,\, 1 - x)
\]

so the rate rises and falls linearly, once per \(2s\) iterations. The *triangular2* policy halves the amplitude after each cycle. The *exp_range* policy shrinks the bounds exponentially over time. The paper reports that the choice of window shape made little difference, and it uses the triangular window as the simplest.

**Step size.** The paper finds results "quite robust" to the cycle length, and suggests a step size of 2 to 10 times the number of iterations in an epoch. For CIFAR-10 with 500 iterations per epoch it uses a step size of 2,000 (a 4,000-iteration cycle). For AlexNet and GoogLeNet on ImageNet it uses 30,000 iterations.

## PyTorch cycle lengths and momentum

PyTorch 2.16's `CyclicLR` separately sets the rising length $u$ (`step_size_up`) and falling length $d$ (`step_size_down`). Omitting $d$ makes it equal to $u$; the full cycle has $u+d$ scheduler advances.[^runtime]

For a triangular cycle with positive $u,d$, its normalised ramp is

$$
a=t\bmod(u+d),\qquad
q(a)=
\begin{cases}
a/u,&0\le a\le u,\\
(u+d-a)/d,&u<a<u+d,
\end{cases}
\qquad
\eta_t=\eta_{\min}+(\eta_{\max}-\eta_{\min})q(a).
$$

Take **constructed values** $u=2$, $d=4$, $\eta_{\min}=0.1$ and $\eta_{\max}=1.0$. The momentum column uses SGD, triangular mode, `cycle_momentum=True`, `base_momentum=0.8` and `max_momentum=0.9`:[^runtime]

| Scheduler advances $t$ | Ramp $q$ | Learning rate | SGD momentum coefficient |
|---|---|---|---|
| 0 | 0 | 0.100 | 0.900 |
| 1 | 0.5 | 0.550 | 0.850 |
| 2 | 1 | 1.000 | 0.800 |
| 3 | 0.75 | 0.775 | 0.825 |
| 4 | 0.5 | 0.550 | 0.850 |
| 6 | 0 | 0.100 | 0.900 |
| 8 | 1 | 1.000 | 0.800 |

The ascent lasts two advances and the descent four. These are scheduler outputs, not parameter changes or training measurements.

`cycle_momentum` defaults to True, so this configuration changes **both learning rate and momentum**. Set `cycle_momentum=False` for a learning-rate-only comparison.[^runtime]

PyTorch calls for `scheduler.step()` after `optimizer.step()`, per training batch.[^runtime] Here $t=0$ denotes initialisation; later rows show the rate after $t$ scheduler advances. Keep that call count distinct from epochs when setting cycle lengths.

[^runtime]: PyTorch 2.16, *`CyclicLR`*, parameter descriptions and step ordering, listed in References; checked 2026-12-30.

## Results

- **CIFAR-10, Caffe.** With a fixed rate, accuracy reaches 81.4% at 70,000 iterations. The triangular2 policy reaches 81.4% at 25,000 iterations.
- **Five-run averages.** For CIFAR-10 and CIFAR-100 with ResNet, Stochastic Depth and DenseNet networks, the paper reports accuracy of 93.6/72.5, 94.5/75.4 and 94.9/75.9 with CLR. Fixed-rate baselines reach 91.8 to 94.6 on CIFAR-10 and 71.2 to 75.3 on CIFAR-100.
- **ImageNet.** AlexNet reaches 58.0% with a fixed rate at 400,000 iterations, and 58.4% with triangular2 at the same count. GoogLeNet reaches 63.0% with a fixed rate at 420,000 iterations, and 64.4% with triangular2 at the same count.

## Limitations

- **Bounds are architecture-specific.** The range test is run for each architecture and dataset, so the bounds must be re-estimated for a new model.
- **Stopping point.** The paper recommends ending training at the end of a cycle, so the rate is low when training stops. Stopping at the peak would leave a noisy model.
- **Replacing a schedule.** The paper suggests replacing each constant-rate phase with at least three cycles, and four or more is better. This makes a cycle a cost decision as well as a choice of shape.
- **Baselines of its time.** The comparisons use fixed-rate and step-decay training on 2015 to 2016 networks. The paper does not test Transformers or the warm-up schedules that became common later.

## Variants and related schedules

- **Triangular, triangular2 and exp_range** are the three policies in the paper, differing in how the amplitude changes over cycles.
- **[Cosine annealing with warm restarts](cosine-annealing-warm-restarts.md)** also restarts the rate, but it decays along a cosine curve inside each run and lengthens the runs over time.

## Connections

- [Learning-Rate Schedules and Warm-up](learning-rate-schedules.md) is the overview that places this method among the others.
- [Gradual warm-up](gradual-warm-up.md) also uses a linear rise of the rate, and the range test in this method plays a similar role.
- [Loss landscape](theory-and-landscapes.md) explains why a larger rate may help the optimiser move through flat regions and saddle points.

## Open questions

- When does a cyclical schedule outperform a well-tuned decay, and when does it not?
- How should the cycle length be chosen for a given budget?
- Does a cyclical rate help adaptive methods such as [Adam](adaptive/adam.md), which already scale each parameter's step?

## References

### Seminal papers

- Smith, L. N. (2017). *Cyclical Learning Rates for Training Neural Networks*. WACV 2017, pp. 464–472. doi:[10.1109/WACV.2017.58](https://doi.org/10.1109/WACV.2017.58) — Proposes cycling the learning rate between bounds found by a linear range test. Preprint: https://arxiv.org/abs/1506.01186
- Loshchilov, I. & Hutter, F. (2017). *SGDR: Stochastic Gradient Descent with Warm Restarts*. ICLR 2017. https://arxiv.org/abs/1608.03983 — Periodic restarts with a cosine decay inside each run, for comparison with cyclical rates.
- Goyal, P., et al. (2017). *Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour*. arXiv. https://arxiv.org/abs/1706.02677 — Gradual warm-up and the linear scaling rule, a different way of changing the rate at the start of training.
- Vaswani, A., et al. (2017). *Attention Is All You Need*. NeurIPS 2017. https://arxiv.org/abs/1706.03762 — Linear warm-up followed by inverse-square-root decay, a monotone schedule that cyclical rates are often compared with.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review, 60(2), 223–311. doi:[10.1137/16M1080173](https://doi.org/10.1137/16M1080173) — Survey of step-size choices for stochastic gradient methods, the background to a range test.

### Official documentation

- PyTorch. *CyclicLR*, version 2.16 documentation. https://docs.pytorch.org/docs/2.16/generated/torch.optim.lr_scheduler.CyclicLR.html — Documents separate rising and falling lengths, momentum cycling and scheduler call order.
