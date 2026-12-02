---
status: complete
last_reviewed: 2026-11-14
related:
  - theory/paradigms/probabilistic/graphical-models
  - theory/math/probability-statistics
tags:
  - probabilistic models
  - state estimation
  - time series
aliases:
  - Kalman filtering
  - Linear Gaussian filtering
  - 卡爾曼濾波
---

# Kalman Filter

The Kalman filter recursively estimates a hidden state from a linear dynamical model and noisy observations. For Gaussian initial beliefs and additive Gaussian noise, it maintains the exact filtering posterior using a mean and a covariance, instead of storing the full observation history. This is a continuous-state instance of [probabilistic graphical-model inference](index.md).

## Problem and assumptions

The model has a transition and a measurement equation:

$$
x_t=F_tx_{t-1}+B_tu_t+w_t,\quad w_t\sim\mathcal N(0,Q_t),
$$

$$
y_t=H_tx_t+v_t,\quad v_t\sim\mathcal N(0,R_t).
$$

Assume independent process and measurement noise, known model matrices, and a Gaussian prior. The estimator alternates **prediction** and **measurement correction**; its covariance describes estimation uncertainty, not the absolute error on one particular trajectory. [Kalman (1960)](https://doi.org/10.1115/1.3662552) developed this recursive approach.

## How the update works

**Predict:**

$$
\hat x_t^-=F_t\hat x_{t-1}^++B_tu_t,\qquad
P_t^-=F_tP_{t-1}^+F_t^\top+Q_t.
$$

**Correct:**

$$
S_t=H_tP_t^-H_t^\top+R_t,\qquad
K_t=P_t^-H_t^\top S_t^{-1},
$$

$$
\hat x_t^+=\hat x_t^-+K_t(y_t-H_t\hat x_t^-).
$$

In exact arithmetic the covariance update is $P_t^+=(I-K_tH_t)P_t^-$. The Joseph form $(I-KH)P^-(I-KH)^\top+KRK^\top$ is preferred when numerical symmetry and positive semidefiniteness matter. The gain weights the **innovation** according to relative uncertainty.

## Animated example: gain-weighted Gaussian fusion

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-gain-fusion-still.svg" data-motion-src="../../../../assets/concept-animations/kalman-gain-fusion-motion.svg" data-still-src="../../../../assets/concept-animations/kalman-gain-fusion-still.svg" alt="Gaussian prediction, observation likelihood, and gain-weighted posterior update" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original educational animation, CC BY-SA 4.0.* [GitHub-readable final-state SVG](../../../../assets/concept-animations/kalman-gain-fusion-still.svg). The MkDocs site adds **Play/Pause** controls; Tab and Enter/Space operate the button, and reduced-motion preference selects the final state. On narrow screens, scroll the figure horizontally.

For an **invented scalar example** with $H=1$, prior $\hat x^-=3$, $P^-=1.44$, observation $y=7$, and measurement variance $R=0.64$:

$$
K=\frac{1.44}{1.44+0.64}=0.6923,\quad
\hat x^+=3+K(7-3)\approx5.769,
$$

$$
P^+=(1-K)1.44\approx0.443.
$$

The dashed curves show the prior and a likelihood-shaped observation profile; the solid curve morphs toward the corrected Gaussian belief. **All curves are peak-normalised for visual comparison, not drawn to a common probability-density area scale.** The intermediate morph is visual interpolation, **not extra filtering iterations or measured model behaviour**. In particular, the observation curve is a likelihood in the latent state, not a second posterior.

## Animated example: repeated covariance prediction and correction

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-riccati-variance-still.svg" data-motion-src="../../../../assets/concept-animations/kalman-riccati-variance-motion.svg" data-still-src="../../../../assets/concept-animations/kalman-riccati-variance-still.svg" width="640" height="360" alt="Four prediction-correction cycles approach a steady posterior variance of 0.5." style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original 12-second instructional SVG animation, CC BY-SA 4.0.* [GitHub-readable static preview](../../../../assets/concept-animations/kalman-riccati-variance-still.svg). MkDocs provides **Play/Pause** (Tab and Enter/Space), with a static reduced-motion fallback. Focus the figure and use arrow keys to scroll horizontally on narrow screens.

For a synthetic scalar random walk ($F=H=1$), use $Q=0.5$, $R=1$ and $P_0^+=2$. With fixed model parameters and independent Gaussian noises, the covariance recursion is independent of measured values:

$$
P_t^-=P_{t-1}^++Q,\qquad
P_t^+=\frac{RP_t^-}{P_t^-+R}.
$$

Orange circles show predicted variances; teal squares show corrected variances. The four corrected values are $5/7,\ 17/31,\ 65/127,\ 257/511$ (0.714, 0.548, 0.512, 0.503 approximately). The dashed line marks the positive fixed point $P^*=0.5$ of $P^*=(P^*+0.5)/(P^*+1.5)$; the steady predicted variance is 1. Even at steady state, process noise increases uncertainty before each correction. Segments interpolate discrete calculations, not continuous-time dynamics. These are analytic teaching values, not measured trajectory errors or a general multivariate convergence guarantee (Kalman, 1960).

## Animated example: uncertainty during missing observations

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-missed-measurements-still.svg" data-motion-src="../../../../assets/concept-animations/kalman-missed-measurements-motion.svg" data-still-src="../../../../assets/concept-animations/kalman-missed-measurements-still.svg" width="640" height="360" alt="Posterior variance increases during three missed measurements and decreases when observations resume; the fully observed baseline stays at 0.5." style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original 10-second instructional SVG animation, CC BY-SA 4.0.* [GitHub-readable static preview](../../../../assets/concept-animations/kalman-missed-measurements-still.svg). MkDocs provides Play/Pause (Tab and Enter/Space), with a static reduced-motion fallback. Focus the figure and use arrow keys to scroll horizontally on narrow screens.

Start the same scalar random walk at its steady posterior variance $P_0^+=0.5$, with $F=H=1$, $Q=0.5$ and $R=1$. When the measurement is unavailable, perform prediction but no correction, so $P_t^+=P_t^-=P_{t-1}^++Q$. This assumes that missingness itself provides no state information.

The orange path skips observations at steps 1–3: the posterior variances are $1,\ 1.5,\ 2$. At step 4 a measurement returns, giving $P_4^-=2.5$ and $P_4^+=5/7$; the next corrected value is $17/31$. The dashed teal baseline remains at $0.5$ when every step has an observation. The shaded interval marks the missing observation steps. Segments interpolate discrete computations; the variances describe analytic uncertainty in this synthetic example, not observed tracking errors. Missing measurements are not zero-valued measurements.

## Animated example: observing a correlated state

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-correlated-correction-still.svg" data-motion-src="../../../../assets/concept-animations/kalman-correlated-correction-motion.svg" data-still-src="../../../../assets/concept-animations/kalman-correlated-correction-still.svg" width="640" height="360" alt="A covariance ellipse contracts after observing x1; the marginal variance of unobserved x2 also decreases." style="width:640px;min-width:640px;max-width:none;height:auto">
</div>
</div>

*Original 10-second instructional SVG animation, CC BY-SA 4.0.* [GitHub-readable static preview](../../../../assets/concept-animations/kalman-correlated-correction-still.svg). MkDocs provides Play/Pause (Tab and Enter/Space), with a static reduced-motion fallback. Focus the figure and use arrow keys to scroll horizontally on narrow screens.

Consider a zero-mean synthetic Gaussian prior with observation $y=0$, $H=(1,0)$ and $R=0.25$. The measurement directly observes only the first coordinate, but the prior coordinates are correlated:

$$
P^-=\begin{bmatrix}1&0.8\\0.8&1\end{bmatrix},
\qquad K=\begin{bmatrix}0.8\\0.64\end{bmatrix}.
$$

Since $P^+=P^- - P^-H^\top(HP^-H^\top+R)^{-1}HP^-$, the corrected covariance is

$$
P^+=\begin{bmatrix}0.2&0.16\\0.16&0.488\end{bmatrix}.
$$

The dashed prior and teal posterior ellipses have unit Mahalanobis radius (not a one-dimensional 68% probability interval). The marginal variance bars start at 1 and end at 0.2 and 0.488. The cross-covariance couples measurement information into the unobserved coordinate; if the prior cross-covariance were zero, its variance would not change in this update. The mean remains zero for this observation. The intermediate ellipse and bars are independently interpolated for visibility, not additional observations, a covariance recursion, or exact intermediate posteriors. All values are analytic teaching values, not measured sensor accuracy (Kalman, 1960).

## Interactive calculation: Kalman gain and Gaussian correction

Change the **predicted variance** $P^-$, **measurement variance** $R$, or synthetic observation $y$. Use Previous/Next or the seek control to inspect prediction, innovation and correction. The graphic recomputes $K=P^-/(P^-+R)$, $\hat x^+=3+K(y-3)$ and $P^+=(1-K)P^-$ from the chosen inputs; the predicted mean is fixed at 3. **All three curves are peak-normalised** to compare shapes rather than absolute probability densities. Increasing $R$ makes the update trust the prior more; increasing $P^-$ increases its reliance on the observation.

**New calculated view — innovation versus correction.** The extra three-track SVG reveals the predicted mean, the observation and the corrected mean on the *same state axis*. The shift is exactly $K(y-3)$, not the innovation $y-3$ unless $K=1$. Its posterior variance is $(1-K)P^-$. The phase display and all three tracks respond to the existing controls; on GitHub this script-free preview represents the synthetic default inputs, not a measured trace.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-innovation-lab-still.svg" alt="Static GitHub preview of scalar Kalman mean-shift tracks" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**Normalised innovation diagnostic.** A third computed SVG uses $z=(y-3)/\sqrt{P^-+R}$ and $\mathrm{NIS}=z^2$ to compare the synthetic residual with its predictive scale. Shading $|z|\leq1.96$ denotes a 95% reference **only if Gaussian innovations are correctly modelled and calibrated**, not a statistical validation result from one invented observation. The observation marker appears only after prediction, and the existing playback/seek controls update the diagram.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-nis-still.svg" alt="Synthetic Kalman standardised innovation and Gaussian reference interval" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**Calculated comparison — prior and observation weighting.** The fourth synchronized SVG shows the exact scalar convex combination $\mu^+=(1-K)\mu^-+Ky$, where $K=P^-/(P^-+R)$. The blue and orange bar segments indicate **relative weights**, while dots show the prior, observation and posterior mean on the same state axis. Lowering $R$ gives the observation more weight; this is neither learned trust nor an empirical calibration result. The posterior dot appears only after the correction step.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-trust-weights-still.svg" alt="Kalman gain weighting prior and observation with the corrected mean on the state axis" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**Additional computed diagnostic — Joseph covariance budget.** The new synchronized SVG separates the scalar Joseph update into the variance contributed by prediction uncertainty and that contributed by measurement noise:

$$
P^+=(1-K)^2P^-+K^2R,\qquad K=\frac{P^-}{P^-+R}.
$$

For the synthetic defaults, these contributions are approximately $0.136$ and $0.307$, summing to $P^+\approx0.443$. Both terms are nonnegative. The graphic uses a shared absolute variance scale: the stacked posterior bar is shorter than the prior bar; it is **not** a percentage-of-cause claim about a real sensor. Joseph contributions are shown only at the correction phase; Play/Pause, Seek, single-step and the existing variance controls recompute the chart.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-joseph-contributions-still.svg" alt="Static GitHub preview: prior and observation-noise contributions to corrected Kalman variance" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

**Additional computed perspective — information adds, variance does not.** For the scalar model with independent Gaussian errors, the posterior **precision** (inverse variance) is the sum of the prior and observation precisions:

$$
\frac{1}{P^+}=\frac{1}{P^-}+\frac{1}{R}.
$$

The synchronized sixth SVG shows prior information, incoming measurement information and the final stacked total on one absolute precision scale. Prediction shows only the prior; the measurement term appears next; their sum appears only after correction. Change $P^-$ or $R$ to see the contributions recomputed. The synthetic default has precisions $0.694+1.563=2.257$, equivalent to $P^+\approx0.443$. This does **not** measure information from a real sensor; it is the reciprocal-variance identity for this illustrative independent scalar Gaussian model.

<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Illustration; use left/right arrows to scroll">
<img data-source-asset-urls src="../../../../assets/concept-animations/kalman-precision-addition-still.svg" alt="GitHub preview: additive prior and measurement precisions in the Kalman posterior" style="width:700px;min-width:700px;max-width:none;height:auto">
</div>

<div class="bayesian-filter-lab" data-lab="kalman" data-lang="en"><p class="bayesian-filter-fallback">Interactive numerical experiment requires JavaScript. The static preview and worked example above remain available.</p></div>

The values and transitions are an **independently computed scalar illustration**, not measured filtering accuracy or a sequence of actual observations.

## Strengths and limits

- The recursion is computationally economical and exact under the stated linear-Gaussian assumptions; Kalman–Bucy filtering extends related ideas to continuous time.
- Wrong noise covariances can make the gain overconfident or slow to respond. Numerical implementations should check covariance conditioning.
- Nonlinear, multimodal or strongly non-Gaussian posteriors cannot generally be represented by one Gaussian. Compare [particle filtering](particle-filter.md) for a sample-based alternative.
- Filtering uses observations up to time $t$; *smoothing* may also use later measurements and answers a different question.

## References

### Seminal papers

- Kalman, R. E. (1960). *A New Approach to Linear Filtering and Prediction Problems*. Journal of Basic Engineering. https://doi.org/10.1115/1.3662552 — Derives recursive state-space filtering from dynamic models and covariance propagation.
- Kalman, R. E. & Bucy, R. S. (1961). *New Results in Linear Filtering and Prediction Theory*. Journal of Basic Engineering. https://doi.org/10.1115/1.3658902 — Derives the continuous-time covariance equation for optimal linear filters.
- Gordon, N. J., Salmond, D. J. & Smith, A. F. M. (1993). *Novel approach to nonlinear/non-Gaussian Bayesian state estimation*. IEE Proceedings F. https://doi.org/10.1049/ip-f-2.1993.0015 — Introduces a sampling alternative for non-Gaussian filtering.

### Surveys and textbooks

- Wainwright, M. J. & Jordan, M. I. (2008). *Graphical Models, Exponential Families, and Variational Inference*. Foundations and Trends in Machine Learning. https://doi.org/10.1561/2200000001 — Places state-space inference in the wider graphical-model framework.
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Textbook treatment of Gaussian inference and state-space models.
