---
status: complete
last_reviewed: 2026-11-14
related:
  - theory/paradigms/probabilistic/graphical-models
  - theory/paradigms/probabilistic/mcmc
tags:
  - probabilistic models
  - state estimation
  - Monte Carlo
aliases:
  - Bootstrap particle filter
  - Sequential importance resampling
  - 粒子濾波器
---

# Particle Filter

A particle filter approximates a sequential Bayesian filtering distribution by a weighted set of samples. Unlike a single-Gaussian [Kalman filter](kalman-filter.md), it can represent non-Gaussian and potentially multimodal beliefs, subject to finite-sample error. The bootstrap or sampling-importance-resampling (SIR) filter is the canonical example introduced by [Gordon et al. (1993)](https://doi.org/10.1049/ip-f-2.1993.0015).

## Core idea

For a state-space model with transition $p(x_t\mid x_{t-1})$ and observation likelihood $p(y_t\mid x_t)$, the Bayesian filtering recursion predicts from the previous posterior and reweights using the new measurement. The particle approximation is

$$
p(x_t\mid y_{1:t})\approx\sum_{i=1}^{N}w_t^{(i)}\delta(x_t-x_t^{(i)}),\qquad \sum_iw_t^{(i)}=1.
$$

For the bootstrap proposal, each predicted particle is sampled from the transition model. If the previous population was resampled to equal weights, its unnormalised importance weight is simply the observation likelihood (otherwise multiply by its previous weight):

$$
\tilde w_t^{(i)}=p(y_t\mid x_t^{(i)}),\qquad
w_t^{(i)}=\frac{\tilde w_t^{(i)}}{\sum_j\tilde w_t^{(j)}}.
$$

A subsequent **resampling** step selects ancestors with probabilities proportional to their weights and returns an equal-weight particle population. Resampling does not create new posterior information; it reallocates finite computational effort toward plausible states.

## Animated example: weighting and ancestor resampling

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-weight-resampling-still.svg" data-motion-src="../../../../assets/concept-animations/particle-weight-resampling-motion.svg" data-still-src="../../../../assets/concept-animations/particle-weight-resampling-still.svg" alt="Particle likelihood weighting and systematic ancestor resampling" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original educational animation, CC BY-SA 4.0.* [GitHub-readable final-state SVG](../../../../assets/concept-animations/particle-weight-resampling-still.svg). MkDocs provides **Play/Pause** using keyboard-operable controls; reduced-motion users see the static descendant population. On a narrow screen, scroll horizontally.

The ten **illustrative** predicted scalar states are

$$
x=(1.0,2.1,2.9,3.7,4.4,5.3,6.1,6.6,7.4,8.8).
$$

The synthetic observation is $y=6.6$, with likelihood

$$
p(y\mid x)\propto\exp(-(x-y)^2/(2\cdot1.3^2)).
$$

 Normalising these likelihoods gives the bar heights. A fixed-offset **systematic resampling** example with thresholds $(0.045,0.145,\ldots,0.945)$ selects the **zero-based ancestor indices** $(4,5,6,6,6,7,7,8,8,9)$.

The animation moves each selected descendant from its ancestor to the lower row; tiny horizontal offsets separate identical descendants **only for visibility** and are **not process noise or sample mutation**. The ten positions, measurement, and selected indices are artificial teaching values, **not real observations, an empirical posterior, or a stochastic trajectory measurement**.

## Animated example: genealogical degeneracy across resampling rounds

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-ancestry-collapse-still.svg" data-motion-src="../../../../assets/concept-animations/particle-ancestry-collapse-motion.svg" data-still-src="../../../../assets/concept-animations/particle-ancestry-collapse-still.svg" width="640" height="360" alt="Four particles per column with initial ancestor labels; selected parent edges reduce distinct initial ancestors from four to one despite equal weights." style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original 12-second instructional SVG animation, CC BY-SA 4.0.* [GitHub-readable static preview](../../../../assets/concept-animations/particle-ancestry-collapse-still.svg). MkDocs provides **Play/Pause** (Tab and Enter/Space), with a static reduced-motion fallback. Focus the figure and use arrow keys to scroll horizontally on narrow screens.

Weight-based ESS describes concentration of **current weights**, not diversity of ancestral trajectories. Consider four initially equal-weight particles labelled A, B, C and D. Three successive resampling rounds use fixed zero-based parent-index lists $(0,0,2,2)$, $(0,1,1,3)$ and $(1,1,2,2)$, each indexing the immediately preceding column.

The extending edges indicate selected ancestry links. Inherited initial labels in the four columns are ABCD, AACC, AAAC and AAAA; the distinct initial ancestor counts are $4,2,2,1$. Yet with equal post-resampling weights $w_i=1/4$, the weight-based ESS is always $1/\sum_i w_i^2=4$, including the initial equal-weight column.

Repeated selection can discard ancestral trajectories, particularly relevant to trajectory smoothing. Subsequent transition noise can spread current states but cannot recover discarded ancestral paths in this fixed genealogy. Row positions are not physical states. The parent lists illustrate possible selections, not measured degeneracy rates or inevitable collapse in every run (Kitagawa, 1996; Arulampalam et al., 2002).

## Animated example: offspring-count variance under two resampling schemes

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-resampling-count-variance-still.svg" data-motion-src="../../../../assets/concept-animations/particle-resampling-count-variance-motion.svg" data-still-src="../../../../assets/concept-animations/particle-resampling-count-variance-still.svg" width="640" height="360" alt="Exact probability mass accumulates into offspring-count histograms for multinomial and systematic resampling; both have expected count 1.5 but different variance." style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original 10-second instructional SVG animation, CC BY-SA 4.0.* [GitHub-readable static preview](../../../../assets/concept-animations/particle-resampling-count-variance-still.svg). MkDocs provides Play/Pause (Tab and Enter/Space), with a static reduced-motion fallback. Focus the figure and use arrow keys to scroll horizontally on narrow screens.

Take two particles A and B with normalized weights $(3/4,1/4)$ and resample two descendants. Let $K$ be the number of copies of A. With multinomial resampling the two draws are independent, so $K\sim\mathrm{Binomial}(2,3/4)$.

For systematic resampling in the order A, B, draw a single offset $U\sim\mathrm{Uniform}[0,1/2)$ and use thresholds $U,U+1/2$. The first always selects A; the second selects A if $U<1/4$ and B otherwise. Hence the exact probability masses for counts $0,1,2$ are

| Method | 0 | 1 | 2 | Variance |
| --- | ---: | ---: | ---: | ---: |
| Multinomial | 1/16 | 6/16 | 9/16 | 3/8 |
| Systematic | 0 | 1/2 | 1/2 | 1/4 |

Both methods have $\mathbb E[K]=3/2$. The blue bars accumulate the four ordered outcomes BB, BA, AB, AA; the teal bars accumulate the two offset intervals. Partial bar heights are unnormalised accumulated probability mass, not changing weights or a time-varying posterior. This is an exact finite synthetic example, not measured algorithm performance or a general variance ordering for arbitrary test functions and particle orderings.

## Animated example: bootstrap versus observation-adapted proposal

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-adapted-proposal-still.svg" data-motion-src="../../../../assets/concept-animations/particle-adapted-proposal-motion.svg" data-still-src="../../../../assets/concept-animations/particle-adapted-proposal-still.svg" width="640" height="360" alt="Two proposal distributions produce unequal versus constant importance weights and the same unnormalised target mass for states A and B." style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original 10-second instructional SVG animation, CC BY-SA 4.0.* [GitHub-readable static preview](../../../../assets/concept-animations/particle-adapted-proposal-still.svg). MkDocs provides Play/Pause (Tab and Enter/Space), with a static reduced-motion fallback. Focus the figure and use arrow keys to scroll horizontally on narrow screens.

Condition on one fixed ancestor with a two-state transition $p=(0.8,0.2)$ and likelihood $\ell=(0.25,1)$ for a fixed observation. The unnormalised target mass is $p\ell=(0.2,0.2)$, so the conditional posterior is $(0.5,0.5)$. For a proposal $q$ with support on both states, the incremental importance weight is

$$
w(x)=\frac{p(x\mid x_{t-1})p(y_t\mid x)}{q(x\mid x_{t-1},y_t)}.
$$

The bootstrap proposal $q=p$ yields weights $(0.25,1)$, whereas the fully adapted conditional proposal $q=p\ell/\sum_x p(x)\ell(x)$ yields constant weights $(0.4,0.4)$. In both rows, multiplying the proposal mass by the weight reconstructs the same unnormalised target. The animation reveals the weights and products in order; intermediate bar lengths are visual interpolation, not repeated sampling.

Under their respective proposals, the expected incremental weight is 0.4 in both cases, with variance 0.09 for bootstrap and zero for the adapted proposal. This is an exact finite example conditional on one ancestor. Different ancestors can still have different predictive likelihoods, and the adapted conditional proposal can be difficult to sample from. Equal conditional incremental weights do not imply zero global particle-filter error. These are schematic values rather than empirical performance measurements (Arulampalam et al., 2002; Doucet, 2006).

## Interactive calculation: likelihoods, ESS and systematic resampling

Adjust the **observation** $y$, likelihood standard deviation $\sigma$, and systematic offset $u_0\in[0,0.1)$. Step through predicted samples, likelihood weights, cumulative weights and selected descendants. The display computes $\mathrm{ESS}=1/\sum_i w_i^2$ before resampling. Changing $u_0$ can alter the selected ancestors **without altering the normalised importance weights**. A repeated descendant is a selected ancestor copy, not a new transition or added noise.

**New calculated view — inverse CDF resampling.** The second SVG partitions the interval $[0,1]$ into segments of length $w_i$ and places ten equally spaced thresholds $u_j=u_0+j/10$. Each threshold selects the first cumulative weight strictly greater than it (half-open intervals); only the fourth display stage reveals the chosen zero-based ancestor indices. Changing $u_0$ moves the thresholds but leaves the interval widths and the *pre-resampling* ESS unchanged. The GitHub snapshot below shows the invented default inputs; it is not empirical resampling performance.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-cdf-thresholds-still.svg" alt="Static GitHub preview of systematic resampling thresholds against cumulative particle weights" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**Expected versus realised offspring.** A third recomputed SVG compares $Nw_i$ with the **integer number of selected ancestor copies** after systematic resampling. Blue expected mass appears after weighting; orange realised copies appear only at resampling. Changing the offset can change multiplicities and distinct ancestors without changing the weights or **pre-resampling** ESS. Both totals equal ten. This is one deterministic toy selection, not a model measurement or a Monte Carlo performance estimate.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-offspring-still.svg" alt="Expected importance-weight offspring versus realised systematic resampling copies" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**Calculated comparison — resampling-induced mean shift.** A fourth synchronized SVG compares the weighted mean $\bar x_w=\sum_iw_ix_i$ before resampling with the equal-weight descendant mean $\bar x_r=N^{-1}\sum_jx_{a_j}$. Changing the systematic offset can change this **signed finite-sample difference**, but not the original weights or pre-resampling ESS. The descendant marker is shown only at the resampling step. This deterministic toy draw is **not evidence of improved filtering accuracy or measured uncertainty**.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-mean-shift-still.svg" alt="Particle importance-weighted mean and realised resampled mean compared on a shared state axis" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**Additional computed diagnostic — cumulative-count discrepancy.** Systematic resampling uses equally spaced thresholds; for each ancestor boundary $i$, the new chart recomputes the signed difference between *realised cumulative descendants* and *expected cumulative mass*:

$$
D_i=\sum_{j=1}^{i}N_j-N\sum_{j=1}^{i}w_j,\qquad |D_i|<1 \quad (u_0\in[0,1/N),\;i=1,\dots,N).
$$

This strict bound follows from the single uniformly shifted threshold lattice, **not** from assuming independently sampled ancestors. It holds for cumulative prefixes, not for the sum of absolute errors across all individual ancestors. The trajectory is revealed only at resampling; moving $u_0$ changes the realised counts while leaving weight-derived expectations unchanged. The ten-particle figure is one deterministic teaching draw, not a performance benchmark.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-systematic-discrepancy-still.svg" alt="GitHub preview: systematic resampling cumulative count minus expected weight-derived offspring" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**New sensitivity experiment — likelihood width versus weight degeneracy.** A fifth computed SVG sweeps the synthetic likelihood standard deviation $\sigma$ from $0.4$ to $3.0$ while holding the ten predicted positions and the current artificial observation $y$ fixed. At each width it recomputes

$$
w_i(\sigma)\propto\exp(-(x_i-y)^2/(2\sigma^2))
$$

 and

$$
\mathrm{ESS}(\sigma)=1/\sum_iw_i(\sigma)^2.
$$

 The orange point marks the current slider value. Narrowing the likelihood concentrates importance weights and typically lowers ESS; this particular fixed-particle Gaussian example yields a nondecreasing ESS as $\sigma$ increases. The curve appears only **after likelihood weighting** and does not depend on the resampling offset $u_0$. This is a deterministic sensitivity scan, **not an empirical accuracy or Monte Carlo convergence curve**.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/particle-ess-sensitivity-still.svg" alt="Synthetic particle ESS across likelihood widths with a live slider marker" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

<div class="bayesian-filter-lab" data-lab="particle" data-lang="en"><p class="bayesian-filter-fallback">Interactive numerical experiment requires JavaScript. The static preview and worked example above remain available.</p></div>

These ten states and observations are **synthetic teaching values**, not empirical state estimates. Each step is a display phase of one update, not an additional particle-filter iteration.

## Interpretation and limits

- Large likelihood weights produce more descendants in this particular resampling realisation. Small-weight ancestors can disappear; the filtering distribution is only approximated.
- The effective sample size $\mathrm{ESS}=1/\sum_i(w_t^{(i)})^2$ is commonly used to decide whether resampling is warranted; doing it every step may accelerate sample impoverishment.
- A small or poorly placed particle population may entirely miss an important mode. Increasing the number of samples raises computational cost.
- After resampling, a *new* prediction uses the transition kernel; resampling itself is selection with replacement, not a diffusion step.
- The bootstrap proposal can be inefficient when observations are very informative relative to the transition dynamics. More advanced proposals and auxiliary filters can help.

## References

### Seminal papers

- Gordon, N. J., Salmond, D. J. & Smith, A. F. M. (1993). *Novel approach to nonlinear/non-Gaussian Bayesian state estimation*. IEE Proceedings F. https://doi.org/10.1049/ip-f-2.1993.0015 — Introduces the bootstrap particle filter for sequential Bayesian state estimation.
- Kitagawa, G. (1996). *Monte Carlo Filter and Smoother for Non-Gaussian Nonlinear State Space Models*. Journal of Computational and Graphical Statistics. https://doi.org/10.1080/10618600.1996.10474692 — Develops Monte Carlo filtering and smoothing of nonlinear systems.

### Surveys and textbooks

- Arulampalam, M. S., Maskell, S., Gordon, N. & Clapp, T. (2002). *A Tutorial on Particle Filters for Online Nonlinear/Non-Gaussian Bayesian Tracking*. IEEE Transactions on Signal Processing. https://doi.org/10.1109/78.978374 — Explains SIS, SIR, degeneracy, and practical variants.
- Doucet, A. (2006). *Sequential Monte Carlo Methods*. Encyclopedia of Statistical Sciences. https://doi.org/10.1002/0471667196.ess5089 — Reviews sequential importance sampling and resampling.
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Broader introduction to Bayesian filtering and inference.
