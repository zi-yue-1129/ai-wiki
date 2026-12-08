---
status: draft
tags:
  - continual learning
  - catastrophic forgetting
---

# SI: Synaptic Intelligence

Synaptic Intelligence (SI) estimates parameter importance from the learning trajectory. During a task each parameter accumulates credit for reducing the loss; at task boundaries this credit is normalised for later learning.[^si] See [regularisation-based continual learning](index.md).

## How it works

For task $\nu$, write $g_k=\partial L_\nu/\partial\theta_k$ and let $\delta\theta_k$ denote the actual parameter update. The online approximation is

$$
\omega_k^\nu=-\sum_t g_k(t)\,\delta\theta_k(t).
$$

In the infinitesimal-step limit on a fixed differentiable loss, the sum of credits equals the loss decrease along the path. Individual credits need not depend only on endpoints. The discrete approximation is affected by step size, gradient noise and the optimiser; the actual update need not equal minus the raw gradient.

## Same endpoints, different parameter credit

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/si-path-credit-still.svg" data-motion-src="../../../../assets/concept-animations/si-path-credit-motion.svg" data-still-src="../../../../assets/concept-animations/si-path-credit-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two coordinate paths from (1,1) to (0,0). The x-first path credits x 1.5 and y 0.5; the y-first path reverses them. Each reduces loss by 2.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/si-path-credit-still.svg).*

Take $L(x,y)=(x+y)^2/2$, starting at $(1,1)$ and ending at $(0,0)$. Both partial derivatives equal $x+y$. On the left, vary $x$ first with $y=1$, then vary $y$ with $x=0$:

$$
\omega_x=-\int_1^0(x+1)\,dx=1.5,\qquad
\omega_y=-\int_1^0 y\,dy=0.5.
$$

Reversing the coordinate order reverses the credits. Both paths reduce loss from 2 to 0. The moving markers show prescribed coordinate paths, not SGD trajectories. Bar keyframes use exact midpoint integrals for each half-coordinate segment; interpolation is schematic. Total loss reduction does not identify unique per-parameter attribution.

## Consolidate importance at task boundaries

SI normalises each task's credit by net parameter displacement $\Delta_k^\nu$ and positive damping constant $\xi$:

$$
\Omega_k^\mu=\sum_{\nu<\mu}\frac{\omega_k^\nu}{(\Delta_k^\nu)^2+\xi}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/si-task-importance-still.svg" data-motion-src="../../../../assets/concept-animations/si-task-importance-motion.svg" data-still-src="../../../../assets/concept-animations/si-task-importance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Task A moves a parameter from 0 to 1, B from 1 to 1.5. Both credits are 1. Their importance increments are 0.8 and 2.0; accumulated importance becomes 2.8.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/si-task-importance-still.svg).*

Use illustrative credits $\omega^A=\omega^B=1$, displacements $\Delta^A=1$, $\Delta^B=0.5$, and $\xi=0.25$. Increments are $1/(1+0.25)=0.8$ and $1/(0.25+0.25)=2$. At the second boundary, cumulative importance is $2.8$. The orange bar changes only at task boundaries; the parameter marker moves during each task. These are prescribed updates and credits, not measured trajectories.

After each task update the reference parameter to its current value and reset the running credit. With final anchor $\tilde\theta=1.5$, the later-task penalty is $c\,2.8(\theta-1.5)^2$ in this scalar example, using the original convention without a factor of one half. In general,

$$
\tilde L_\mu=L_\mu+c\sum_k\Omega_k^\mu(\theta_k-\tilde\theta_k)^2.
$$

Damping limits amplification when net displacement is small; it does not make noisy attribution exact.

## Finite-step credit is not exact loss reduction

Equation 1 of the original paper is a local approximation.[^si] For a scalar quadratic $L(\theta)=\theta^2/2$ with $\theta=1$, a gradient step of size $\eta$ gives $\delta\theta=-\eta$. The pre-update-gradient credit and the exact loss decrease differ:

$
\omega_{\rm step}=\eta,\qquad L(1)-L(1-\eta)=\eta-\frac{\eta^2}{2}.
$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/si-finite-step-bias-still.svg" data-motion-src="../../../../assets/concept-animations/si-finite-step-bias-motion.svg" data-still-src="../../../../assets/concept-animations/si-finite-step-bias-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two curves versus step size eta: local credit grows linearly to 3; actual loss decrease is zero at eta 2 and falls to minus 1.5 at eta 3.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/si-finite-step-bias-still.svg).*

The cursor compares independent one-step experiments, each starting from 1; it is not a training trajectory. At $\eta=1$ credit is 1 while the decrease is 0.5. At $\eta=2$ the loss is unchanged, and at $\eta=3$ the loss increases from 0.5 to 2 despite positive credit. The difference is exactly $\eta^2/2$. The moving markers interpolate densely sampled positions on the analytic curves. This illustrates finite-step quadrature error, not a recommendation to take unstable learning rates.

## Momentum and signed step credit

The actual update, not the negative raw gradient, determines credit. For a constructed heavy-ball momentum example on the same scalar loss, let $v_0=0$, $\theta_0=4$, $\beta=0.75$ and $\eta=0.5$:

$
v_t=\beta v_{t-1}+\theta_{t-1},\quad
\delta\theta_t=-\eta v_t,\quad
\theta_t=\theta_{t-1}+\delta\theta_t.
$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/si-momentum-credit-still.svg" data-motion-src="../../../../assets/concept-animations/si-momentum-credit-motion.svg" data-still-src="../../../../assets/concept-animations/si-momentum-credit-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Three momentum steps move theta from 4 to 2 to minus 0.5 to minus 2.125; signed credits are 8, 5 and minus 0.8125. The last bar extends left of zero.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/si-momentum-credit-still.svg).*

| Step | Pre-update gradient | Velocity | Update | Step credit |
| --- | ---: | ---: | ---: | ---: |
| 1 | 4 | 4 | -2 | 8 |
| 2 | 2 | 5 | -2.5 | 5 |
| 3 | -0.5 | 3.25 | -1.625 | -0.8125 |

At step 3 the gradient is negative but momentum still moves the parameter left, so the signed contribution is negative. The animation draws the actual update segment and then reveals its credit. The sum of these discrete contributions is 12.1875, not the exact net loss reduction. This is a local signed contribution, not a claim that final consolidated importance must be negative, and no clipping rule is assumed.

## Connections and limitations

Unlike [EWC](ewc.md), which estimates importance from Fisher information, SI accumulates loss-reduction credit online. MAS uses output sensitivity instead. SI stores per-parameter statistics and an anchor instead of old examples. The diagonal surrogate does not preserve all parameter interactions; regularisation trades off retention against adaptation. A high credit does not guarantee retained test accuracy. The original experiments concern sequential classification, not a universal guarantee for task-free or class-incremental streams.

## References

- Zenke, F., Poole, B. & Ganguli, S. (2017). Continual Learning Through Synaptic Intelligence. ICML. https://proceedings.mlr.press/v70/zenke17a.html — Introduces path credit, damping and accumulated importance.
- Kirkpatrick, J. et al. (2017). Overcoming catastrophic forgetting in neural networks. PNAS. https://arxiv.org/abs/1612.00796 — Introduces a Fisher-weighted quadratic penalty to protect previously important parameters.
- Aljundi, R. et al. (2018). Memory Aware Synapses: Learning what (not) to forget. ECCV. https://arxiv.org/abs/1711.09601 — Uses output sensitivity as an alternative importance signal.
- De Lange, M. et al. (2021). A continual learning survey: Defying forgetting in classification tasks. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — Compares continual classification methods and their stability–plasticity trade-offs across task sequences.
- Parisi, G. I. et al. (2019). Continual Lifelong Learning with Neural Networks: A Review. Neural Networks. https://arxiv.org/abs/1802.07569 — Surveys continual learning and its biological motivation.

[^si]: Zenke, Poole & Ganguli (2017), [Continual Learning Through Synaptic Intelligence](https://proceedings.mlr.press/v70/zenke17a.html), equations 1–5. — Defines the path integral, damping and cumulative parameter importance used here.
