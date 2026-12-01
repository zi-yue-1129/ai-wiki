---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/math/probability-statistics
tags:
  - probabilistic models
  - approximate inference
  - scalable learning
aliases:
  - 隨機變分推論
  - Stochastic variational inference
  - SVI
---

# Stochastic Variational Inference

Stochastic variational inference (SVI) fits a variational approximation to very large datasets by using noisy gradients computed on minibatches. It uses natural-gradient updates for the global latent variables and the Robbins–Monro step-size conditions for convergence. Part of [Variational inference](index.md).

## Overview

Mean-field updates need a full pass over the data for each step, which becomes impractical for millions of documents. SVI replaces the full pass with a random minibatch. Each step uses a scaled estimate of the update computed from the minibatch, so on average it moves in the same direction as the exact update, with added noise. Hoffman et al. (2013) develop this for conjugate models with local and global latent variables.

## Key concepts

- **Global and local variables**: global variables are shared across the dataset, and local variables are specific to each data point.
- **Natural gradient**: a gradient rescaled by the geometry of the variational family. For exponential families it has a simple form that matches the conjugate updates.
- **Robbins–Monro conditions**: step sizes \(\rho_t\) with \(\sum_t \rho_t = \infty\) and \(\sum_t \rho_t^2 < \infty\) are step-size requirements for stochastic approximation; convergence additionally needs assumptions on the noise and objective (Robbins & Monro, 1951).
- **Minibatch scaling**: the minibatch estimate is multiplied by the ratio of dataset size to batch size, so its expectation equals the full update.

## How it works

For each step, sample a minibatch of data points, optimise the local variables for those points, compute the natural-gradient estimate for the global variables from the minibatch, and move the global variables by a step of size \(\rho_t\):

\[
\lambda_{t+1} = (1-\rho_t)\,\lambda_t + \rho_t\,\hat\lambda_t,
\]

where \(\lambda\) are the global variational parameters and \(\hat\lambda_t\) is the estimate obtained from the minibatch. The update is an average between the current value and the minibatch's estimate of the optimum.

For models that are not conjugate, SVI can use black-box gradient estimators in its place, which trades exactness for generality (Ranganath et al., 2014).


### Animated walkthrough: minibatch updates of a global parameter

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="Stochastic variational inference animation">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/svi-minibatch-global-still.svg" data-motion-src="../../../../assets/concept-animations/svi-minibatch-global-motion.svg" data-still-src="../../../../assets/concept-animations/svi-minibatch-global-still.svg" alt="Three differently coloured batches of a twelve-point dataset provide scaled stochastic estimates, and the shared global variational parameter moves gradually towards each estimate." width="640" height="360">
</div>
</div>

*Original continuous teaching animation (CC BY-SA 4.0).* Twelve observations are shown only to explain sampling: each randomly selected batch has $B=3$, so the minibatch contribution to a full-data sufficient statistic is scaled by $N/B=4$. The three **constructed** proposals $\hat\lambda_t=(0.8,0.5,0.65)$ and step sizes $\rho_t=(0.25,0.30,0.20)$ move a scalar coordinate from $\lambda_0=0.20$ to $0.35$, $0.395$ and $0.446$ by 

\[
\lambda_{t+1}=(1-\rho_t)\lambda_t+\rho_t\hat\lambda_t
\]

. The diagram visualises a **single global coordinate** of the conjugate natural-gradient update after local optimisation, not an empirical training trajectory or a general ELBO convergence guarantee. The three displayed batches are illustrative independently chosen samples; the diagram does not mean that data must be visited without replacement. On MkDocs use Play/Pause; the [GitHub-readable still](../../../../assets/concept-animations/svi-minibatch-global-still.svg) displays the global update history. Reduced-motion settings start paused; narrow screens may scroll horizontally. See Hoffman et al. (2013) in References.

The batch selection and active row share one clock. Only the active batch estimate pulses; the global marker then moves between exact discrete updates. This motion is visual interpolation, not additional optimisation steps. The small history is a fixed reference to the three updates, not already observed future data. The loop resets directly rather than taking a reverse optimisation step.


### Animated walkthrough: unbiased minibatch scaling and estimator variance

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="Minibatch estimator distribution animation">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/svi-batch-estimator-distribution-still.svg" data-motion-src="../../../../assets/concept-animations/svi-batch-estimator-distribution-motion.svg" data-still-src="../../../../assets/concept-animations/svi-batch-estimator-distribution-still.svg" alt="Six pairs of four values are highlighted in turn; each pair adds one sixth of probability to the corresponding scaled-total bin, compared with the single-item estimator." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0.* Fix the local contributions at $(0,0,2,2)$ and sample distinct indices uniformly without replacement within a batch. The full sum is four; a batch of size $B$ estimates it by

$$
\widehat T_B=\frac4B\sum_{i\in S_B}u_i.
$$

For $B=1$, the totals 0 and 8 each have probability one half. For $B=2$, the six equally likely index pairs produce totals $(0,4,4,4,4,8)$, giving probabilities $(1/6,4/6,1/6)$ at 0, 4 and 8. Both estimates have expectation four; their variances are 16 and $16/3$ respectively. The green bars accumulate one sixth of the final probability per enumerated pair, so before the sixth pair they need not sum to one. The dashed line is the full-data total (the estimator expectation), not a running estimate. This is exact enumeration of a constructed fixed-statistic example of the minibatch scaling in Hoffman et al. (2013), not a training trajectory or a claim that every SVI gradient estimator is unbiased. Tab and Enter operate Play/Pause; focus the scroll region and use arrow keys or swipe on narrow screens. [Static final preview](../../../../assets/concept-animations/svi-batch-estimator-distribution-still.svg).

### Animated walkthrough: step-size memory

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="SVI step-size comparison">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/svi-step-size-memory-still.svg" data-motion-src="../../../../assets/concept-animations/svi-step-size-memory-motion.svg" data-still-src="../../../../assets/concept-animations/svi-step-size-memory-still.svg" alt="The same alternating estimates zero and two drive two global coordinates; constant steps oscillate while harmonic steps approach the reference mean." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0.* Isolate one scalar coordinate of the conjugate global update described by Hoffman et al. (2013). Starting at one, feed both recursions the same constructed sequence of estimates, zero and two alternately. Index updates by $t=1,2,\ldots$:

$$
\lambda_t=(1-\rho_t)\lambda_{t-1}
+\rho_t\widehat\lambda_t.
$$

With constant step size $1/2$, earlier estimates receive exponentially decaying weights; in this alternating example the odd and even iterates approach $2/3$ and $4/3$. With $\rho_t=1/t$, the iterate is the arithmetic mean of the first $t$ estimates, approaching one. The red dashed horizontal reference is the mean of the two alternating inputs, not a measured optimum. At update six the two iterates are 1.328125 and 1. The faint lines show the reference trajectories; the markers interpolate between discrete updates. This deterministic sequence illustrates memory, not a stochastic experiment or a general SVI convergence proof. The Robbins–Monro step-size conditions also require suitable assumptions on the stochastic estimates and objective (see References). Tab and Enter operate Play/Pause; focus the scroll region and use arrow keys or swipe on narrow screens. [Static final preview](../../../../assets/concept-animations/svi-step-size-memory-still.svg).

### Animated walkthrough: allocation of history weights

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="SVI history weight allocation">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/svi-history-weight-allocation-still.svg" data-motion-src="../../../../assets/concept-animations/svi-history-weight-allocation-motion.svg" data-still-src="../../../../assets/concept-animations/svi-history-weight-allocation-still.svg" alt="Two sets of seven bars compare how the initial parameter and six estimates are weighted; constant steps favour recent estimates while harmonic steps redistribute weight equally." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0.* Unrolling the scalar global update gives the coefficient of the initial parameter and of estimate $i$ at time $t$, respectively:

$$
\begin{aligned}
w_{t,0}&=\prod_{j=1}^{t}(1-\rho_j),\\
w_{t,i}&=\rho_i\prod_{j=i+1}^{t}(1-\rho_j).
\end{aligned}
$$

Here $1\le i\le t$, an empty product is one, and the coefficients sum to one. The grey bar is the initial value's coefficient. Starting with weight one on that value, the animation compares six updates with constant step $1/2$ and harmonic step $1/t$. At update six the constant-step weights for the initial value and six estimates are $(1,1,2,4,8,16,32)/64$; harmonic steps give zero to the initial value and $1/6$ to each estimate. The bar transitions interpolate coefficients between exact discrete updates, not additional estimates. This demonstrates the algebra of the global update in Hoffman et al. (2013), independent of the input values; it does not assert independence of real SVI estimates or guarantee convergence. Tab and Enter operate Play/Pause; focus the scroll region and use arrow keys or swipe on narrow screens. [Static final preview](../../../../assets/concept-animations/svi-history-weight-allocation-still.svg).

## Key methods

- [Mean-field variational inference](mean-field.md): the full-batch method whose updates SVI approximates with minibatches.
- [Variational autoencoder](../../unsupervised/density-and-generative-models/vae/index.md): a related scalable method that uses stochastic gradients with an encoder network, the amortised form of VI.

## Connections

- [Variational inference](index.md) explains the ELBO that SVI maximises.
- [Probability and statistics](../../../math/probability-statistics/index.md) gives the exponential-family background used by the natural gradient.
- The Robbins–Monro idea is shared with [stochastic gradient descent](../../../math/calculus/index.md) in training neural networks.

## Applications

- **Topic models on large corpora**: SVI fits latent Dirichlet allocation to very large document collections, which the paper reports as the main target (Hoffman et al., 2013).
- **Large-scale Bayesian models**: scalable posterior approximation whenever a full pass over the data is too costly.

## Open questions

- Minibatch noise and step-size choice strongly affect convergence speed, and tuning them for new models is still largely empirical.
- The method is most natural for conjugate exponential-family models. Extending it to deep, non-conjugate models is the main line of current work.

## References

### Seminal papers

- Hoffman, M. D., Blei, D. M., Wang, C. & Paisley, J. (2013). Stochastic variational inference. *Journal of Machine Learning Research* 14. https://www.jmlr.org/papers/v14/hoffman13a.html — Introduces SVI with natural-gradient minibatch updates for large conjugate models.
- Robbins, H. & Monro, S. (1951). A stochastic approximation method. *Annals of Mathematical Statistics* 22(3), 400–407. https://doi.org/10.1214/aoms/1177729586 — Introduces stochastic approximation and convergence under suitable conditions.
- Ranganath, R., Gerrish, S. & Blei, D. M. (2014). Black box variational inference. *AISTATS*. https://proceedings.mlr.press/v33/ranganath14.html — Gives stochastic gradient estimators for VI that apply to models without conjugacy.

### Surveys and textbooks

- Blei, D. M., Kucukelbir, A. & McAuliffe, J. D. (2017). Variational inference: a review for statisticians. *Journal of the American Statistical Association* 112(518), 859–877. https://doi.org/10.1080/01621459.2017.1285773 — Reviews stochastic and black-box VI, with the trade-offs between them.
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Free textbook; covers scalable variational methods for large datasets.
- Kingma, D. P. & Welling, M. (2014). Auto-encoding variational Bayes. *ICLR*. arXiv:1312.6114. https://arxiv.org/abs/1312.6114 — Uses minibatch stochastic gradients for the amortised form of VI.
