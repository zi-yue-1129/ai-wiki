---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/paradigms/unsupervised/density-and-generative-models/flow/flow-matching
  - theory/paradigms/unsupervised/density-and-generative-models/flow
tags:
  - flow matching
  - optimal transport
  - minibatch
aliases:
  - OT-CFM
  - Minibatch optimal transport
  - 小批次最優傳輸流匹配
---

# Minibatch OT Flow Matching

Minibatch OT flow matching, or OT-CFM, comes from Tong et al. (2024). It keeps the conditional flow matching objective but changes how noise samples and data points are paired. Within each training minibatch it solves an optimal transport problem between the two sets, and it trains on the pairs given by the transport plan. The result is straighter flows that are more stable to train, with an inexpensive approximation to optimal transport.

## Overview

Conditional flow matching pairs each data point with an independent noise sample. The authors argue that this independent pairing leaves the regression target with high variance. Their appendix reports that minibatch optimal transport "greatly reduces variance of the regression target", and their experiments show straighter, easily integrated flows. The abstract states that OT-CFM "creates simpler flows that are more stable to train" and leads to faster inference. Pairing within a minibatch by optimal transport keeps the cost of the pairing step local to the batch, which is what makes it practical for large datasets.

## Key concepts

- **Minibatch transport plan**: an optimal transport plan between a batch of noise samples \(x_0\) and a batch of data samples \(x_1\), computed within the training batch.
- **Conditional path**: a Gaussian around the linear interpolation \(\mu_t = t\,x_1 + (1-t)\,x_0\) with a small standard deviation \(\sigma\).
- **Regression target**: the direction \(x_1 - x_0\) of the paired points.

## How it works

For each training batch, the method:

1. Draws source points \(x_0\) and target points \(x_1\).
2. Solves an optimal transport problem between the two batches to get a transport plan over pairs.
3. Resamples the pairs \((x_0, x_1)\) from that plan instead of pairing them independently.
4. Samples \(t\sim\mathcal U[0,1]\) and a point \(x\) from a Gaussian around \(\mu_t\) with standard deviation \(\sigma\).
5. Regresses \(v_\theta(t, x)\) onto \(x_1 - x_0\) with a squared-error loss.

The optimal transport batch need not match the optimisation batch size. When the transport batch covers the full support, the method recovers exact optimal transport between the two distributions. With a batch size of one, the method reduces to standard conditional flow matching.

## Visual walkthrough: minibatch pairing and crossing paths

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/otcfm-minibatch-coupling-still.svg" data-motion-src="../../../../../../assets/concept-animations/otcfm-minibatch-coupling-motion.svg" data-still-src="../../../../../../assets/concept-animations/otcfm-minibatch-coupling-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Two time-position diagrams compare crossed and optimal pairings of equally weighted points. Moving markers coincide midway only for the crossed pairing.">
</div>
</div>

*Original teaching visual, CC BY-SA 4.0.* [GitHub-readable static fallback](../../../../../../assets/concept-animations/otcfm-minibatch-coupling-still.svg). The MkDocs Play/Pause control is keyboard accessible; reduced-motion preferences show the static figure.

For a two-point batch with equal mass, take source positions $0,4$ and target positions $1,5$. The crossed assignment $(0\to5,4\to1)$ has mean squared transport cost $(25+9)/2=17$; the sorted assignment $(0\to1,4\to5)$ costs $(1+1)/2=1$. The latter is the optimal assignment for this one-dimensional squared-distance example. Both panels trace straight conditional means $x_t=(1-t)x_0+tx_1$; the markers coincide at $t=0.5$ in the crossed case, despite conflicting conditional velocities $5$ and $-3$. The OT assignment has equal velocities $1,1$. The dashed vertical line is the current time, not another trajectory. The static view shows $t=0.35$. This is a schematic zero-noise limit of the conditional path, not a learned ODE or a measured speedup; a random independent pairing need not be crossed, and minibatch OT does not guarantee globally optimal transport. See Tong et al. (2024) in References.

**Reading the figure: conditional versus marginal regression.** At the left-panel intersection $t=0.5$, $x=2.5$, the two conditional targets are 5 and −3. For this equal-weight, zero-noise example, the squared-error optimum at that shared input is their mean, 1, but the irreducible conditional mean squared error is 16. Both right-panel targets equal 1, so this conflict is absent there. This illustrates regression at the intersection only, not the variance of the entire continuous-time training objective or measured model performance.


## Visual walkthrough: transport-plan mass constraints

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/otcfm-plan-marginals-still.svg" data-motion-src="../../../../../../assets/concept-animations/otcfm-plan-marginals-motion.svg" data-still-src="../../../../../../assets/concept-animations/otcfm-plan-marginals-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Four matrix bars redistribute mass from off-diagonal to diagonal cells while the row and column totals remain one half and the cost falls from 17 to 1.">
</div>
</div>

*Original teaching visual, CC BY-SA 4.0.* [GitHub-readable static fallback](../../../../../../assets/concept-animations/otcfm-plan-marginals-still.svg). The MkDocs Play/Pause control is keyboard accessible; reduced-motion preferences show the static figure.

The previous figure compares two assignments. A transport plan instead permits fractional mass: for the same equally weighted endpoints, let $\lambda\in[0,1]$ be the fraction assigned to the sorted coupling.

$$
P_\lambda=\frac12
\begin{bmatrix}
\lambda&1-\lambda\\
1-\lambda&\lambda
\end{bmatrix}
$$

The bars show each cell's mass on a scale from zero to one half. Every row and column sums to one half, so every intermediate matrix is a feasible coupling. The squared-distance costs of the four cells (row-major order) are 1, 25, 9, 1. Hence the mean cost is $17-16\lambda$, which decreases from 17 to 1; the static view shows $\lambda=0.5$ and cost 9, corresponding to the independent uniform coupling. The moving dot indicates the cost, not transported particles. This is a schematic family of feasible plans, not the iterations of a particular OT solver, a learned flow, or a measured speedup. OT-CFM samples endpoint pairs from the plan; see Tong et al. (2024) in References.

## Visual walkthrough: regression with overlapping conditional paths

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../../../assets/concept-animations/otcfm-noisy-regression-still.svg" data-motion-src="../../../../../../assets/concept-animations/otcfm-noisy-regression-motion.svg" data-still-src="../../../../../../assets/concept-animations/otcfm-noisy-regression-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="A spatial probe over two Gaussian components changes the posterior mass of the +5 and -3 velocity targets and moves their conditional mean.">
</div>
</div>

*Original teaching visual, CC BY-SA 4.0.* [GitHub-readable static fallback](../../../../../../assets/concept-animations/otcfm-noisy-regression-still.svg). The MkDocs Play/Pause control is keyboard accessible; reduced-motion preferences show the static figure.

Return to the crossed pairs from the first figure, but now use a constant conditional standard deviation of 0.5 and hold time at $t=0.25$. Their means are 1.25 and 3.25 and their target velocities are +5 and −3. With equal prior mass, Bayes' rule gives the posterior weight of the first pair and the least-squares optimal marginal velocity:

$$
\begin{aligned}
p(x)&=\frac{1}{1+\exp(8(x-2.25))},\\
v^*(x)&=5p(x)-3(1-p(x)).
\end{aligned}
$$

The dashed line probes space, not time; the two density curves use a common rescaled height. The blue and red segments represent posterior probabilities, which sum to one. The green dot shows the velocity expectation on a signed scale. At the static probe $x=2.25$, both weights are 0.5, so the mean is 1. The conditional target variance there is 16, even though the component means no longer coincide. Unlike the zero-noise crossing, the two Gaussian conditionals overlap at interior positions. The animation linearly interpolates 17 analytic samples; this schematic equal-weight mixture is not a measured model output or an OT solver. See Tong et al. (2024) in References.

## Key methods

### Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport (Tong et al., 2024)

- **Problem:** independent pairing in conditional flow matching gives a regression target with high variance, which makes training harder and produces flows that are less straight, so sampling needs more steps.
- **Core idea:** resample the noise-data pairs according to an optimal transport plan computed on each minibatch. The objective keeps the conditional form of flow matching.
- **Equation or algorithm:** the regression of \(v_\theta(t, x)\) onto \(x_1 - x_0\), where \(x\) is drawn from a Gaussian around \(\mu_t\) and \((x_0, x_1)\) come from the minibatch transport plan. The loss is the squared error of this regression.
- **Results:** the abstract states that OT-CFM "creates simpler flows that are more stable to train" and leads to faster inference. The paper's text says OT-CFM "performs significantly better with a small number of function evaluations" on CIFAR-10, but the table gaps are small: FID 3.58 against 3.66 for I-CFM with adaptive integration, and 4.44 against 4.46 with 100 Euler steps. In a low-dimensional test, the normalised path energy on N→8gaussians is 0.018 for OT-CFM against 0.222 for I-CFM. The appendix reports significantly lower objective variance than CFM, which the authors link to easier training.
- **Limitations:** the minibatch transport plan is an approximation, and exact optimal transport needs a batch that covers the full support. Solving the assignment adds cost to each batch. The CIFAR-10 gains are small in the reported table, so the claimed advantage rests mainly on the low-dimensional and single-cell experiments.

## Connections

- [Conditional flow matching](conditional-flow-matching.md) is the objective this method keeps, with a different pairing rule.
- [Rectified flow](rectified-flow.md) straightens paths by reflow, which is an alternative to changing the pairing.
- [Stochastic interpolants](stochastic-interpolants.md) give the general framework in which the choice of coupling and interpolant can be compared.
- For the optimal transport background, see Peyré and Cuturi (2018) in the references below.

## Open questions

- How large the minibatch needs to be before the approximation to optimal transport stops improving.
- Whether the variance reduction carries over to very high-resolution or non-image data.

## References

### Seminal papers

- Tong, A., Fatras, K., Malkin, N., Huguet, G., Zhang, Y., Rector-Brooks, J., Wolf, G. & Bengio, Y. (2024). *Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport*. TMLR. https://arxiv.org/abs/2302.00482 — Introduces minibatch OT pairing and the OT-CFM objective described on this page.
- Lipman, Y., Chen, R. T. Q., Ben-Hamu, H., Nickel, M. & Le, M. (2023). *Flow Matching for Generative Modeling*. ICLR. https://arxiv.org/abs/2210.02747 — The conditional flow matching objective that OT-CFM modifies.
- Liu, X., Gong, C. & Liu, Q. (2022). *Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow*. arXiv; ICLR 2023. https://arxiv.org/abs/2209.03003 — An alternative route to straight paths, through reflow.
- Albergo, M. S. & Vanden-Eijnden, E. (2023). *Building Normalizing Flows with Stochastic Interpolants*. ICLR. https://arxiv.org/abs/2209.15571 — The interpolant framework within which the coupling choice can be analysed.

### Optimal transport background

- Peyré, G. & Cuturi, M. (2018). *Computational Optimal Transport*. arXiv. https://arxiv.org/abs/1803.00567 — Introduces the computational methods behind the optimal transport plans used in minibatch pairing.
