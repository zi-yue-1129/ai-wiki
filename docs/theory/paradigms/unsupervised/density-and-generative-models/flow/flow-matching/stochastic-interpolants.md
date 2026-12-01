---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching
  - theory/paradigms/unsupervised/density-and-generative-models/diffusion
tags:
  - flow matching
  - stochastic interpolants
  - diffusion models
aliases:
  - Stochastic interpolants
  - 隨機插值
---

# Stochastic Interpolants

Stochastic interpolants are a framework by Albergo and Vanden-Eijnden (2023) for building a time-dependent path between two distributions and learning a velocity field along it. The framework covers flow matching and diffusion models as two members of one family. The follow-up work by Albergo, Boffi and Vanden-Eijnden adds a noise term to the interpolant and connects the construction more closely to diffusion. The family overview is on the [Flow Matching](index.md) page.

## Overview

Earlier flow and diffusion methods each fix one way of connecting noise to data. A stochastic interpolant is a general function \(I(t, x_0, x_1)\) of a noise sample \(x_0\) and a data sample \(x_1\), with boundary conditions that place \(x_0\) at \(t=0\) and \(x_1\) at \(t=1\). Any choice of interpolant gives a probability path, and a velocity field can be learned for it. This separates the choice of path from the training method.

## Key concepts

- **Interpolant** \(I(t, x_0, x_1)\): a function with \(I(0, x_0, x_1) = x_0\) and \(I(1, x_0, x_1) = x_1\), and with \(|\partial_t I| \le C_1 |x_0 - x_1|\). The paper's example is the trigonometric choice 

    $$
    \begin{aligned}
    I(t,x_0,x_1)&=\cos(\tfrac\pi2t)x_0\\
    &\quad+\sin(\tfrac\pi2t)x_1.
    \end{aligned}
    $$
- **Probability path**: the distribution of \(I_t = I(t, x_0, x_1)\) when \(x_0\) and \(x_1\) are drawn independently from their marginals \(\rho_0\) and \(\rho_1\).
- **Velocity**: the time derivative \(\partial_t I_t\). Its conditional expectation given \(I_t = x\) is the marginal velocity field \(v(t, x)\).

## How it works

The paper learns a velocity estimate \(\hat v_t\) by minimising

$$
\begin{aligned}
V&=\hat v_t(I_t),\\
D&=\partial_t I_t,\\
G(\hat v)&=\mathbb E[\|V\|^2-2D\cdot V].
\end{aligned}
$$

For square-integrable targets and an unrestricted estimator, the minimiser (almost everywhere) is the marginal velocity:

$$
v(t,x)=\mathbb E[D\mid I_t=x]
$$

The squared-error form $\mathbb E\|V-D\|^2$ differs from $G$ by the estimator-independent constant $\mathbb E\|D\|^2$, so the minimisers and first variations agree. The squared error at the optimum is not generally zero. Sampling integrates the learned ODE from $t=0$ to $t=1$.

## Visual walkthrough: fixed-endpoint noise bridge

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/interpolant-noise-bridge-still.svg" data-motion-src="../../../../../../assets/concept-animations/interpolant-noise-bridge-motion.svg" data-still-src="../../../../../../assets/concept-animations/interpolant-noise-bridge-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Three fixed-noise interpolant curves and a moving vertical slice show the conditional standard deviation expanding and vanishing at the endpoints.">
</div>
</div>

*Original teaching visual, CC BY-SA 4.0.* [GitHub-readable static fallback](../../../../../../assets/concept-animations/interpolant-noise-bridge-still.svg). The MkDocs Play/Pause control is keyboard accessible; reduced-motion preferences show the static figure.

Fix the endpoints at $x_0=-1$ and $x_1=1$, choose the linear mean $I(t)=-1+2t$ and $\gamma(t)=2.4t(1-t)$, and draw $z\sim\mathcal N(0,1)$ once per path. The illustrative paths $x_t=I(t)+\gamma(t)z$ for $z=-1,0,1$ share both endpoints. At $t=0.5$ the conditional mean is zero and the conditional standard deviation is $0.6$; the shaded region is the mean plus or minus one conditional standard deviation, not the full support or the unconditional marginal. The vertical slice moves through time; the static view is at $t=0.5$. The same $z$ is retained along each curve, rather than redrawn every time step. These are conditional interpolants, not trajectories from a learned probability-flow ODE or SDE, and the values are schematic. See Albergo, Boffi and Vanden-Eijnden (2023) in References.

**Reading the figure: velocity and score are different fields.** In this fixed-endpoint example, for $0<t<1$, let $\mu=-1+2t$ and $\sigma=\gamma(t)>0$. The conditional Gaussian score is $s=-(x-\mu)/\sigma^2$ and its mean velocity is $b=2+\dot\gamma(t)(x-\mu)/\sigma$. At $t=0.5$, $\dot\gamma=0$, so the velocity equals 2 at every position, whereas the score still depends on position. These are analytic fields of the illustrated conditional Gaussian, not the unconditional fields for random endpoints or model measurements.


## Visual walkthrough: spatial score versus velocity

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/interpolant-score-velocity-still.svg" data-motion-src="../../../../../../assets/concept-animations/interpolant-score-velocity-motion.svg" data-still-src="../../../../../../assets/concept-animations/interpolant-score-velocity-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="A spatial cursor sweeps across the midpoint Gaussian. Velocity arrows always point right with equal length, while the score arrows shrink to zero at the mean and reverse direction.">
</div>
</div>

*Original teaching visual, CC BY-SA 4.0.* [GitHub-readable static fallback](../../../../../../assets/concept-animations/interpolant-score-velocity-still.svg). The MkDocs Play/Pause control is keyboard accessible; reduced-motion preferences show the static figure.

Hold interpolation time at $t=0.5$ in the preceding fixed-endpoint example, so the conditional density is $\mathcal N(0,0.36)$. The blue density curve is vertically rescaled for display. The moving dashed cursor probes spatial positions from −1 to 1, not increasing time. The two rows compare

$$
b(0.5,x)=2,\qquad s(0.5,x)=-x/0.36.
$$

Arrow lengths use the same illustrative scale of 28 pixels per field unit; the score arrow fades near its zero to avoid an arrowhead at zero length. Velocity remains positive even at the mean, whereas score points toward the mean and changes sign at zero. The still probes $x=0.6$, giving score approximately −1.667. These are distinct analytic conditional fields, not a particle trajectory, unconditional random-endpoint marginal, SDE drift, or measured model output. See Albergo, Boffi and Vanden-Eijnden (2023) in References.

## Visual walkthrough: drift and diffusion current balance

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/interpolant-current-balance-still.svg" data-motion-src="../../../../../../assets/concept-animations/interpolant-current-balance-motion.svg" data-still-src="../../../../../../assets/concept-animations/interpolant-current-balance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="A spatial probe across the midpoint Gaussian changes the forward drift and signed diffusion current per density, while their sum stays constant at two.">
</div>
</div>

*Original teaching visual, CC BY-SA 4.0.* [GitHub-readable static fallback](../../../../../../assets/concept-animations/interpolant-current-balance-still.svg). The MkDocs Play/Pause control is keyboard accessible; reduced-motion preferences show the static figure.

For the forward SDE with noise amplitude $\sqrt{2\varepsilon}$, the forward drift is $b+\varepsilon s$. Writing its Fokker–Planck equation as a continuity equation, the probability current is

$$
\begin{aligned}
J&=(b+\varepsilon s)\rho-\varepsilon\partial_x\rho\\
&=b\rho.
\end{aligned}
$$

Here $\varepsilon$ depends only on time, and $s=\partial_x\log\rho$. Thus the score correction to drift cancels the diffusion current; the SDE and probability-flow ODE have the same density evolution when using the exact fields and matching initial distributions.

At the midpoint of the fixed-endpoint example, take $\varepsilon=0.36$, so $b=2$ and $s=-x/0.36$. The three signed bars show the forward drift $2-x$, diffusion current per density $x$, and total current per density 2. The cursor probes spatial positions at fixed time, not sample trajectories; the density curve is vertically rescaled. The still selects $x=0.5$, where 1.5 + 0.5 = 2. This is an analytic conditional example, not a trained model or a numerical SDE simulation. See Albergo, Boffi and Vanden-Eijnden (2023) in References.

## Key methods

### Building Normalizing Flows with Stochastic Interpolants (Albergo & Vanden-Eijnden, 2023)

- **Problem:** flow and diffusion models are usually presented as separate constructions, which makes it hard to compare their paths or to choose one for a new problem.
- **Core idea:** define the path by an interpolant between samples from two distributions, and learn the velocity along it by regression. Any interpolant satisfying the boundary conditions is allowed.
- **Equation or algorithm:** the regression objective \(G(\hat v)\) above, with the interpolant chosen by the designer. Each step draws \(t\), \(x_0\) and \(x_1\), forms \(I_t\), and updates \(\hat v\) on the objective. Sampling uses the probability flow ODE.
- **Results:** the paper reports density estimation and image generation experiments rather than one benchmark. On the five tabular datasets in its table, the method beats FFJORD on four, while FFJORD is slightly better on BSDS300. On CIFAR-10 and ImageNet 32×32 the FID values are, in the paper's words, "proximal to those from diffusions, though slightly behind the best results." The paper also reports image experiments at 128×128.
- **Limitations:** the paper states that the drift and diffusion coefficients of the associated SDE are singular at \(t=0\) and \(t=1\), so the ODE is the practical sampler. The choice of interpolant is left to the designer.

### Stochastic Interpolants: A Unifying Framework for Flows and Diffusions (Albergo, Boffi & Vanden-Eijnden, 2023)

- **Problem:** the 2022 framework uses a deterministic interpolant, so it does not cover the stochastic sampler family in one construction with flows.
- **Core idea:** add a noise term to the interpolant. The general stochastic interpolant is \(x_t = I(t, x_0, x_1) + \gamma(t)\,z\), with \(z\sim\mathcal N(0, I)\) independent of \((x_0, x_1)\), \(\gamma(0)=\gamma(1)=0\) and \(\gamma(t)>0\) on \((0,1)\). The density of \(x_t\) matches the target at \(t=0\) and \(t=1\) exactly, which is what the paper means by bridging two densities in finite time.
- **Equation or algorithm:** denote the velocity and score estimates evaluated along the stochastic interpolant by:

    $$
    \begin{aligned}
    B_t&=\hat b(t,x_t),\\
    S_t&=\hat s(t,x_t),\\
    \dot x_t&=\partial_t I+\dot\gamma(t)z.
    \end{aligned}
    $$

    The quadratic loss integrands for each time and path sample are:

    $$
    \begin{aligned}
    \ell_b&=\tfrac12\|B_t\|^2-\dot x_t\cdot B_t,\\
    \ell_s&=\tfrac12\|S_t\|^2+\gamma(t)^{-1}z\cdot S_t.
    \end{aligned}
    $$

    Integrating over time and taking the sample expectation gives the training objectives:

    $$
    \begin{aligned}
    \mathcal L_b[\hat b]&=\int_0^1\mathbb E[\ell_b]\,\mathrm dt,\\
    \mathcal L_s[\hat s]&=\int_0^1\mathbb E[\ell_s]\,\mathrm dt.
    \end{aligned}
    $$

    At interior times under the paper's regularity conditions, the minimisers are:

    $$
    \begin{aligned}
    b(t,x)&=\mathbb E[\dot x_t\mid x_t=x],\\
    \eta_z(t,x)&=\mathbb E[z\mid x_t=x],\\
    s(t,x)&=-\gamma(t)^{-1}\eta_z(t,x).
    \end{aligned}
    $$

    Forward and backward SDEs with diffusion coefficient $\varepsilon(t)$ share these marginals. The paper also relates score-based diffusion models to one-sided interpolants after a change of time.
- **Results:** the paper is mainly a framework and proof paper. Its experiments section covers two-dimensional and 128-dimensional Gaussian mixtures and image generation. The numerical results were not checked in full for this page, so no figures are quoted here.
- **Limitations:** the SDE coefficients are singular at the endpoints, as in the 2022 paper. The paper also shows that optimising the interpolant recovers the Schrödinger bridge, but it notes that this optimisation is not needed in practice, since any fixed interpolant gives a bias-free model.

## Connections

- [Conditional flow matching](conditional-flow-matching.md) is one interpolant in this framework, namely the Gaussian optimal-transport path.
- [Rectified flow](rectified-flow.md) uses the linear interpolant \(t\,x_1 + (1-t)\,x_0\).
- [DDPM](../../diffusion/ddpm.md) and the [Diffusion Models](../../diffusion/index.md) page cover the diffusion side of the framework.

## Open questions

- Which interpolant gives the best sampling efficiency for a given data type.
- How the SDE and ODE samplers compare in quality and speed, given that the SDE coefficients are singular at the endpoints.

## References

### Seminal papers

- Albergo, M. S. & Vanden-Eijnden, E. (2023). *Building Normalizing Flows with Stochastic Interpolants*. ICLR. https://arxiv.org/abs/2209.15571 — Introduces the interpolant framework, the regression objective \(G(\hat v)\), and the tabular and image experiments described on this page.
- Albergo, M. S., Boffi, N. M. & Vanden-Eijnden, E. (2023). *Stochastic Interpolants: A Unifying Framework for Flows and Diffusions*. arXiv. https://arxiv.org/abs/2303.08797 — Adds the noise term \(\gamma(t) z\), the forward and backward SDEs, and the quadratic drift and score objectives described on this page.
- Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M. & Le, M. (2023). *Flow Matching for Generative Modeling*. ICLR. https://arxiv.org/abs/2210.02747 — The conditional flow matching objective, which is a special case of the interpolant framework.

### Diffusion background

- Song, Y., Sohl-Dickstein, J., Kingma, D. P., Kumar, A., Ermon, S. & Poole, B. (2021). *Score-Based Generative Modeling through Stochastic Differential Equations*. ICLR. https://arxiv.org/abs/2011.13456 — The SDE view of diffusion models, which the stochastic-interpolant SDEs generalise.
- Sohl-Dickstein, J., Weiss, E. A., Maheswaranathan, N. & Ganguli, S. (2015). *Deep Unsupervised Learning using Nonequilibrium Thermodynamics*. ICML. https://arxiv.org/abs/1503.03585 — The early diffusion model that the interpolant framework generalises.
