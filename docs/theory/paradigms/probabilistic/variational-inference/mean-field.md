---
status: complete
last_reviewed: 2026-11-13
related:
  - theory/math/probability-statistics
tags:
  - probabilistic models
  - approximate inference
aliases:
  - 平均場變分推論
  - Mean-field variational inference
  - Mean-field approximation
---

# Mean-Field Variational Inference

Mean-field variational inference approximates a joint posterior with a product of distributions over latent variables or blocks. When each factor can be optimised exactly, updating one factor at a time gives coordinate ascent on the evidence lower bound (ELBO).[^blei]

## Overview

For observations $x$ and latent variables $z$, a mean-field approximation has the form $q(z)=\prod_j q_j(z_j)$. Variables in different factors are independent under $q$. Variables within the same block can still be dependent. This simplifies expectations in the ELBO and restricts the kinds of posterior dependence that the approximation can represent. [Variational inference](index.md).[^blei][^jordan]

## Key concepts

- **Variational factor** is a normalised distribution over one variable or block. Its parameters can depend on the current values of other factors' parameters.
- **Coordinate ascent variational inference (CAVI)** optimises a factor while holding the other factors fixed.
- **Conditional conjugacy** can give updates in a known distribution family. Other models may require numerical or stochastic optimisation.[^blei]

## How it works

Hold the other factors $q_{-j}$ fixed and average the log joint density over their variables. Exponentiating that function of $z_j$ and dividing by its normalising constant $Z_j$ gives the optimal factor, when the expectations exist and $Z_j$ is finite and positive.[^blei]

$$
q_j^\star(z_j)=\frac{\exp\!\left(\mathbb{E}_{q_{-j}}[\log p(x,z)]\right)}{Z_j},
\qquad
q_{-j}(z_{-j})=\prod_{k\ne j}q_k(z_k).
$$

To see why the update improves the objective, write the ELBO as $\mathcal{L}(q)=\mathbb{E}_q[\log p(x,z)-\log q(z)]$. For fixed $q_{-j}$, its dependence on $q_j$ is an expected log joint term plus the entropy of $q_j$. Substituting the normalised factor above gives the following identity, where $C$ is constant with respect to $q_j$.[^blei]

$$
\mathcal{L}(q_jq_{-j})=C-\mathrm{KL}(q_j\|q_j^\star).
$$

Thus the ELBO increases by $\mathrm{KL}(q_j^{\mathrm{old}}\|q_j^\star)$ after an exact replacement. Each update uses the latest values of the other factors. A sweep updates every factor once. In a graphical model, terms of the log joint that do not contain $z_j$ contribute only to the normaliser. The objective can have multiple local optima, so the final approximation can depend on initialisation.[^blei][^jordan]

## Animated walkthrough

![Four mean-field coordinate-ascent updates refit q1 and q2 alternately while a correlated target remains fixed](../../../../assets/concept-animations/mean-field-coordinate-ascent-motion.svg)

The tilted contours represent the target posterior. The axis-aligned ellipse represents the product of independent factors. Each step replaces an entire factor distribution. The dashed ellipse marks the preceding approximation. Use Tab and Enter to operate the MkDocs play/pause control. [Static final-update preview](../../../../assets/concept-animations/mean-field-coordinate-ascent-still.svg).

The animation uses a zero-mean two-dimensional Gaussian with precision $\Lambda$ and covariance $\Lambda^{-1}$.

$$
\Lambda=\begin{pmatrix}2&-1.2\\-1.2&1\end{pmatrix},
\qquad
\Lambda^{-1}=\frac{1}{0.56}\begin{pmatrix}1&1.2\\1.2&2\end{pmatrix}.
$$

With factor means $\mu_1,\mu_2$, the expected log joint for the first coordinate has terms $-z_1^2+1.2\mu_2z_1$. Completing the square gives $q_1^\star=\mathcal{N}(0.6\mu_2,0.5)$, with the second argument denoting variance. The second update gives $q_2^\star=\mathcal{N}(1.2\mu_1,1)$. Starting at $(-1.2,1.4)$, the first four updates give $(0.84,1.4)$, $(0.84,1.008)$, $(0.6048,1.008)$ and $(0.6048,0.72576)$, as shown in the animation.[^blei]

Each full sweep multiplies $\mu_2$ by $0.72$, so both means converge to zero. The limiting variances $0.5$ and $1$ equal the target's conditional variances. The target marginal variances are about $1.786$ and $3.571$, and its off-diagonal covariance is about $2.143$. The factorised approximation has zero off-diagonal covariance. These numbers describe the constructed example. The animation contours are schematic.

*Original instructional animation and GitHub fallback, CC BY-SA 4.0.*

### Animated walkthrough: correlation and marginal variance

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="Mean-field variance animation">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/mean-field-correlation-variance-still.svg" data-motion-src="../../../../assets/concept-animations/mean-field-correlation-variance-motion.svg" data-still-src="../../../../assets/concept-animations/mean-field-correlation-variance-still.svg" alt="As the target Gaussian correlation rises, its tilted contour elongates, while the optimal independent Gaussian contour and its marginal variance bar shrink." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0.* In a separate constructed Gaussian example, both target marginal variances are one and the correlation $r$ varies from zero to 0.8. The covariance and optimal reverse-KL product approximation are

$$
\begin{aligned}
\Sigma_r&=\begin{pmatrix}1&r\\r&1\end{pmatrix},\\
q^*&=\mathcal N(0,(1-r^2)I).
\end{aligned}
$$

For a Gaussian target, the optimal factor variance is the reciprocal diagonal precision, so each factor has variance $1-r^2$, not the target marginal variance of one.[^blei] The solid contour uses the target covariance and the dashed contour uses the optimal independent covariance, both at the same Mahalanobis radius. At $r=0.8$ the factor variance is 0.36 although both means are correct. Intermediate frames interpolate analytic contour radii sampled every 0.05 in correlation; this parameter sweep is not a CAVI iteration or an empirical model result. Tab and Enter operate Play/Pause; focus the scroll region and use arrow keys or swipe on narrow screens. [Static final preview](../../../../assets/concept-animations/mean-field-correlation-variance-still.svg).

### Animated walkthrough: correlation controls the CAVI convergence rate

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="CAVI convergence comparison">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/mean-field-cavi-rate-still.svg" data-motion-src="../../../../assets/concept-animations/mean-field-cavi-rate-motion.svg" data-still-src="../../../../assets/concept-animations/mean-field-cavi-rate-still.svg" alt="Two factor-mean trajectories start at one; the solid curve for correlation 0.5 falls faster than the dashed curve for correlation 0.75." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0.* For the unit-marginal Gaussian above, the conditional mean of either variable is the correlation $r$ times the other variable. Exact sequential CAVI updates therefore give[^blei]

$$
\begin{aligned}
\mu_1^{(k+1)}&=r\mu_2^{(k)},\\
\mu_2^{(k+1)}&=r\mu_1^{(k+1)},\\
\mu_2^{(k)}&=(r^2)^k\mu_2^{(0)}.
\end{aligned}
$$

Starting with the second factor mean equal to one, the animation compares $r=0.5$ and $r=0.75$. After four complete sweeps the means are about 0.00391 and 0.10011, respectively. Larger absolute correlation means slower contraction in this example, even though both optimal means are zero. This is a property of this Gaussian and this sequential update order, not a universal convergence bound. Faint lines show the exact reference trajectory; moving markers interpolate between discrete sweep endpoints, not additional CAVI steps. These are calculated values, not measurements. Tab and Enter operate Play/Pause; focus the scroll region and use arrow keys or swipe on narrow screens. [Static final preview](../../../../assets/concept-animations/mean-field-cavi-rate-still.svg).

### Animated walkthrough: sequential versus simultaneous factor updates

<div class="concept-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="Gaussian factor update order">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="display:block;width:640px;min-width:640px;max-width:none;height:auto" src="../../../../assets/concept-animations/mean-field-parallel-divergence-still.svg" data-motion-src="../../../../assets/concept-animations/mean-field-parallel-divergence-motion.svg" data-still-src="../../../../assets/concept-animations/mean-field-parallel-divergence-still.svg" alt="Three signed factor-mean bars update one at a time on the left, while simultaneous updates on the right alternate signs with increasing magnitude." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0.* Consider a separate zero-mean three-dimensional Gaussian with precision matrix defined by

$$
\begin{aligned}
\Lambda_{ii}&=1,\quad \Lambda_{ij}=3/4\ (i\ne j),\\
\mu_i^\star&=-\frac34\sum_{j\ne i}\mu_j.
\end{aligned}
$$

The precision eigenvalues are 1/4, 1/4 and 5/2, so the target is proper. With unit factor variances, each exact single-factor mean update maximises the ELBO holding the other factors fixed.[^blei] Starting from $(1,1,1)$, sequential CAVI immediately reuses updated coordinates; the animation displays two sweeps, one coordinate at a time. Simultaneous updates instead use a frozen copy of all three means per sweep: the shared mean goes from 1 to −1.5 to 2.25, multiplying by −1.5 at each sweep. This synchronous iteration diverges in this example, although the precision is positive definite. The sequential ELBO gap attributable to the means decreases at every coordinate update. Parallel updates are not universally unstable; the example only shows why the sequential coordinate-ascent guarantee cannot be transferred to arbitrary synchronous updates. Bars jump at exact update events, and the progress line counts the six sequential coordinate updates. These are analytic values, not training measurements. Tab and Enter operate Play/Pause; focus the scroll region and use arrow keys or swipe on narrow screens. [Static final preview](../../../../assets/concept-animations/mean-field-parallel-divergence-still.svg).

## Key methods

- [Stochastic variational inference](stochastic-variational-inference.md) estimates natural-gradient updates for global factors using subsets of observations and local factors fitted to those observations.[^svi]
- [Variational autoencoders](../../unsupervised/density-and-generative-models/vae/index.md) use an encoder to produce variational parameters for each observation. This shares inference parameters across observations and is called amortised inference.[^vae]

## Connections

Conditional conjugacy and exponential families explain why some coordinate updates stay within familiar distribution families. [Probability and statistics](../../../math/probability-statistics/index.md).[^blei]

## Applications

Mean-field updates appear in variational inference for latent Dirichlet allocation and in approximations to inference in graphical models. [Original LDA paper](https://jmlr.org/papers/v3/blei03a.html).[^lda][^jordan]

## Limitations

- Independence across factors removes posterior dependence between blocks. In the Gaussian example this also reduces the marginal variances. The size and direction of errors in posterior summaries depend on the target and approximation family.[^blei]
- An ELBO plateau indicates little further gain from the current updates. It can occur even when the approximation family leaves a substantial gap to the exact posterior.[^blei]

[^blei]: Blei, Kucukelbir and McAuliffe, [*Variational Inference: A Review for Statisticians*](https://arxiv.org/html/1601.00670), §§2.2–2.5 and 4.
[^jordan]: Jordan et al., [*An Introduction to Variational Methods for Graphical Models*](https://people.eecs.berkeley.edu/~jordan/papers/variational-intro.pdf), the mean-field example for the Boltzmann machine.
[^svi]: Hoffman et al., [*Stochastic Variational Inference*](https://jmlr.org/papers/v14/hoffman13a.html).
[^vae]: Kingma and Welling, [*Auto-Encoding Variational Bayes*](https://arxiv.org/abs/1312.6114).
[^lda]: Blei, Ng and Jordan, [*Latent Dirichlet Allocation*](https://jmlr.org/papers/v3/blei03a.html).

## References

### Seminal papers

- Jordan, M. I., Ghahramani, Z., Jaakkola, T. S. & Saul, L. K. (1999). *An Introduction to Variational Methods for Graphical Models*. Machine Learning 37, 183–233. https://people.eecs.berkeley.edu/~jordan/papers/variational-intro.pdf — Derives mean-field equations using local terms in graphical models.
- Blei, D. M., Ng, A. Y. & Jordan, M. I. (2003). *Latent Dirichlet Allocation*. JMLR 3, 993–1022. https://jmlr.org/papers/v3/blei03a.html — Derives a factorised variational approximation for the topic model.
- Hoffman, M. D., Blei, D. M., Wang, C. & Paisley, J. (2013). *Stochastic Variational Inference*. JMLR 14, 1303–1347. https://jmlr.org/papers/v14/hoffman13a.html — Develops stochastic updates for global variables in conditionally conjugate models.
- Kingma, D. P. & Welling, M. (2014). *Auto-Encoding Variational Bayes*. ICLR. https://arxiv.org/abs/1312.6114 — Trains a recognition model to produce observation-specific variational distributions.

### Surveys and textbooks

- Blei, D. M., Kucukelbir, A. & McAuliffe, J. D. (2017). *Variational Inference: A Review for Statisticians*. JASA 112, 859–877. https://arxiv.org/abs/1601.00670 — Derives coordinate ascent and illustrates mean-field variance errors with a correlated Gaussian.
