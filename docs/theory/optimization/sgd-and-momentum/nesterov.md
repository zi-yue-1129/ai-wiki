---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/math
tags:
  - optimization
  - momentum
aliases:
  - Nesterov 加速梯度
  - Nesterov 動量
  - Nesterov momentum
  - Nesterov accelerated gradient
---

# Nesterov Momentum

Nesterov momentum is a variant of heavy-ball momentum that computes the gradient at a look-ahead point, the position the momentum is about to carry the parameters to, rather than at the current point. This corrects the velocity before it is applied. It is the momentum form most often used with SGD for convolutional networks. The overview is on the [SGD and Momentum](index.md) page, and the method it modifies is [heavy-ball momentum](heavy-ball.md).

## Overview

Heavy-ball momentum can overshoot, because the velocity is applied before the gradient at the new point is known. Nesterov proposed evaluating the gradient at the point the velocity alone would reach. The resulting method has a provably better worst-case rate than plain gradient descent on smooth convex problems, which heavy-ball is not known to achieve in general.

## Key concepts

- **Look-ahead point**: \(\theta_{t-1} - \eta\beta v_{t-1}\), where the momentum alone would take the parameters.
- **Gradient accumulator**: $v_t$ stores accumulated gradients; the signed parameter displacement is $-\eta v_t$ in the convention below.
- **Acceleration**: a faster convergence rate than plain gradient descent on smooth convex problems.

## How it works

For fixed learning rate $\eta>0$ and momentum $0<\beta<1$, write the look-ahead form as[^lookahead]

$$
\begin{aligned}
v_t&=\beta v_{t-1}
+\nabla L(\theta_{t-1}-\eta\beta v_{t-1}),\\
\theta_t&=\theta_{t-1}-\eta v_t.
\end{aligned}
$$

Here $v_t$ is a **gradient accumulator**; the signed parameter displacement is $-\eta v_t$. Sutskever et al. write their velocity as that displacement, so signs and learning-rate placement must be matched when comparing formulas.[^lookahead]

### The stored point in the current-gradient form

Define the look-ahead coordinate $y_t=\theta_t-\eta\beta v_t$. With $v_0=b_0=0$ and $y_0=\theta_0$, an equivalent recurrence is

$$
\begin{aligned}
g_t&=\nabla L(y_{t-1}),\\
b_t&=\beta b_{t-1}+g_t,\\
y_t&=y_{t-1}-\eta(g_t+\beta b_t).
\end{aligned}
$$

This is the form documented for PyTorch 2.16 SGD with Nesterov enabled, **zero dampening and no weight decay**, for minimisation. Its stored parameter corresponds to $y_t$, while its momentum buffer corresponds to $b_t=v_t$.[^implementation] The gradient is evaluated at the currently stored $y_{t-1}$; an additional forward pass to form a separate look-ahead gradient is unnecessary.

To check the change of variables, substitute the first recurrence into $y_t=\theta_t-\eta\beta v_t$:

$$
y_t=y_{t-1}
-\eta\left[(1+\beta)g_t+\beta^2v_{t-1}\right]
=y_{t-1}-\eta(g_t+\beta v_t).
$$

Thus the two forms agree on their gradient query points after the coordinate transformation. Comparing $\theta_t$ directly with a framework's stored $y_t$ would compare different points.

### A two-step quadratic example

Use the **constructed loss** $L(z)=z^2/2$, $\eta=0.1$, $\beta=0.9$ and $\theta_0=y_0=1$ with zero initial state:

| Step $t$ | Accumulator $v_t=b_t$ | Base point $\theta_t$ | Look-ahead / stored point $y_t$ |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 1 | 1 | 0.9 | 0.81 |
| 2 | 1.71 | 0.729 | 0.5751 |

The first form evaluates its second gradient at $0.9-0.1\cdot0.9\cdot1=0.81$, exactly the point stored by the second form. A first stored value of 0.81 therefore does not contradict the base-point value 0.9. These are arithmetic examples, not measured network trajectories.

### Scope of the rearrangement

This derivation assumes fixed $\eta$ and $\beta$, aligned initial states and the same loss gradients. Learning-rate schedules, changing momentum, dampening or regularisation require their own recurrence comparison; the fixed-coefficient coordinate map should not be reused unchanged. Coordinate equivalence alone is not a convergence theorem.

[^lookahead]: Sutskever et al. (2013), §2, equations (3)–(4), listed in References.
[^implementation]: PyTorch 2.16, *SGD*, algorithm box and momentum-convention note, listed in References; checked 2026-12-29.

![Animated Nesterov momentum: momentum predicts a look-ahead point, the gradient is evaluated there, and the corrected step starts from the original weights.](../../../assets/concept-animations/nesterov-lookahead-motion.svg)

*Original four-stage teaching animation, CC BY-SA 4.0.* The orange dashed arrow is the momentum-only prediction; the teal arrow sketches the negative-gradient correction at the look-ahead point, and the final blue arrow starts at the **original** weights. The points and arrow lengths are illustrative, not measured optimisation trajectories. MkDocs provides Play/Pause and a reduced-motion fallback; [view the GitHub-readable static overview](../../../assets/concept-animations/nesterov-lookahead-still.svg).

## Key methods

### Accelerated gradient (Nesterov, 1983; see Nesterov, 2004)

- **Problem:** gradient descent on smooth convex problems has a worst-case rate of \(O(1/T)\), and momentum methods such as heavy-ball do not improve that rate in general.
- **Core idea:** evaluate the gradient at a look-ahead point that the momentum alone would reach, so the step is corrected before it is taken.
- **Equation or algorithm:** the update above, with \(\eta\) the step size and \(\beta\) the momentum coefficient, which must be chosen from the smoothness and convexity constants for the theory to hold.
- **Results:** Nesterov (2004) and Bubeck (2014) show that the method has a faster worst-case convergence rate than plain gradient descent for smooth convex functions. This page follows their presentation, and the numerical constants are not repeated here.
- **Limitations:** the guarantees are for smooth convex problems. Deep networks are neither, so the benefit in practice is empirical and depends on tuning.

## Connections

- [Heavy-ball momentum](heavy-ball.md) is the method this variant corrects.
- The parent [SGD and Momentum](index.md) page compares plain SGD and momentum in practice.
- [Adam](../adaptive/adam.md) uses a momentum term of the same kind, without the look-ahead.

## Open questions

- Does the look-ahead correction matter for stochastic gradients with large noise?
- Under what conditions does Nesterov momentum outperform heavy-ball for deep networks?

## References

### Seminal papers

- Sutskever, I., Martens, J., Dahl, G. & Hinton, G. (2013). On the importance of initialization and momentum in deep learning. ICML. https://proceedings.mlr.press/v28/sutskever13.html — Shows that Nesterov-style momentum, with careful initialisation, trains deep and recurrent networks.

- Polyak, B. T. (1964). Some methods of speeding up the convergence of iteration methods. *USSR Computational Mathematics and Mathematical Physics*. doi:[10.1016/0041-5553(64)90137-5](https://doi.org/10.1016/0041-5553(64)90137-5) — The heavy-ball method that Nesterov's variant modifies.

### Surveys and textbooks

- Goodfellow, I., Bengio, Y. & Courville, A. (2016). *Deep Learning*, Chapter 8. MIT Press. https://www.deeplearningbook.org/ — Textbook treatment of momentum and Nesterov momentum in training, free online.
- Bubeck, S. (2014). Convex Optimization: Algorithms and Complexity. https://arxiv.org/abs/1405.4980 — Monograph that presents accelerated gradient descent and its complexity analysis.
- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). Optimization Methods for Large-Scale Machine Learning. *SIAM Review*. https://arxiv.org/abs/1606.04838 — Survey of momentum variants and their behaviour in stochastic training.
- Nesterov, Y. (2004). *Introductory Lectures on Convex Optimization: A Basic Course*. Springer. doi:[10.1007/978-1-4419-8853-9](https://doi.org/10.1007/978-1-4419-8853-9) — Textbook treatment of accelerated gradient methods and their worst-case rates on smooth convex functions.

### Official documentation

- PyTorch. *SGD*, version 2.16 documentation. https://docs.pytorch.org/docs/2.16/generated/torch.optim.SGD.html — Specifies Nesterov buffer updates, first-step initialisation and the gradient-buffer convention used in the comparison.
