---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/paradigms/continual/regularisation-based
  - theory/paradigms/continual/replay-and-memory
  - theory/paradigms/transfer/fine-tuning-and-adaptation
tags:
  - continual learning
  - catastrophic forgetting
  - Fisher information
aliases:
  - 彈性權重鞏固
  - EWC
  - Elastic weight consolidation
---

# EWC: Elastic Weight Consolidation

EWC is a regularisation method for continual learning. When a network learns a new task, it adds a penalty that pulls each weight back toward its value after the old task. The stiffness of each penalty is set by how much that weight mattered for the old task. The family-level picture is on the [Regularisation-based Continual Learning](index.md) page.

## Overview

Kirkpatrick et al. (2017) start from catastrophic forgetting: a network trained on tasks one after another loses its performance on the earlier ones. Their remedy is to slow down learning on the weights that matter for the old tasks, and let the other weights move freely. The name follows the idea of synaptic consolidation in neuroscience. The paper tests the method on sequences of permuted MNIST tasks and on sequential learning of several Atari 2600 games. It claims that a single network can keep expertise on tasks it has not seen for a long time. The arXiv preprint dates from December 2016. The published version appeared in PNAS in 2017.

## Key concepts

- **Catastrophic forgetting**: gradient descent on a new task overwrites the weights that encoded an old one.
- **Anchor** \(\theta^*_{A}\): the parameter values learned on the old task A.
- **Fisher information** \(F_i\): for each parameter \(i\), a value that measures how sensitive the old task's likelihood is to changes in that weight. The paper uses only the diagonal. It notes that this equals the second derivative of the loss near a minimum, can be computed from first-order derivatives alone, and is positive semi-definite.
- **Strength** \(\lambda\): sets how strongly the old task is protected relative to the new one.
- **Laplace-style approximation**: the paper treats the posterior over old-task parameters as a Gaussian centred on \(\theta^*_A\), with precision given by the diagonal Fisher. The authors list the point estimate as a limitation (see below).

## How it works

Learning task B starts from the parameters found on task A. The loss for task B is augmented with a quadratic penalty:

\[
L(\theta) = L_B(\theta) + \sum_i \frac{\lambda}{2}\,F_i\,(\theta_i - \theta^*_{A,i})^2
\]

Each weight behaves like a spring attached to its old value, with stiffness \(\lambda F_i\). Weights with a small Fisher value are free to move, and weights with a large value stay close to where task A left them. After task A, the diagonal Fisher is computed and stored together with the anchor values. For a third task, a penalty for each earlier task is added and the penalties are summed.

For the Atari experiments, the paper recomputes the Fisher diagonal at each task switch, using 100 mini-batches from the replay buffer. The main text does not say whether the Fisher is estimated from sampled model predictions or from empirical gradients.


## Animated walkthrough: constrained adaptation

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-springs-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-springs-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-springs-still.svg" alt="Two Fisher-weighted EWC coordinates move from an old-task anchor to different regularised task-B optima" />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-fisher-springs-still.svg). On MkDocs, the accessible **Play/Pause** control (Tab, then Enter or Space) switches between the looping motion and a complete still.

This **constructed, separable quadratic** example makes the regularisation effect calculable. Let the old-task anchor be \(\theta_A^*=0\), the new-task loss for each coordinate be 

\[
L_B(\theta)=\tfrac12(\theta-1)^2
\]

, and the EWC penalty be \(\tfrac{\lambda F}{2}\theta^2\). Then the optimum is \(\theta^*=1/(1+\lambda F)\): a high-importance coordinate with \(\lambda F=4\) stops at **0.20**, while a lower-importance coordinate with \(\lambda F=0.25\) reaches **0.80**. The dots interpolate between anchor and optimum **for teaching only**; they are not gradient-descent iterates, measured Fisher values, or reported experiments. A diagonal Fisher approximation does not capture cross-parameter interactions. The quadratic construction illustrates the penalty introduced by Kirkpatrick et al. (2017), already cited below.

*Original instructional animation and static fallback, CC BY-SA 4.0.*

### Reproducible update steps (constructed quadratic)

The animation above interpolates to the exact stationary points; it **does not** run an optimiser. To see the actual discrete dynamics, take \(\eta=0.024\), start both coordinates at \(\theta_0=0\), and use the gradient of the stated quadratic:

\[
\theta_{k+1}=\theta_k-\eta\bigl[(\theta_k-1)+(\lambda F)\theta_k\bigr].
\]

For stiffness \(s=\lambda F\), the closed-form iterate is 

\[
\theta_k=\tfrac{1}{1+s}[1-(1-\eta(1+s))^k]
\]

. The same **fixed** learning rate yields distinct paths:

| Update \(k\) | High stiffness \(s=4\) | Low stiffness \(s=0.25\) |
| ---: | ---: | ---: |
| 0 | 0.000 | 0.000 |
| 1 | 0.024 | 0.024 |
| 4 | 0.080 | 0.092 |
| 8 | 0.128 | 0.173 |
| 18 | 0.180 | 0.338 |
| Limit \(k\to\infty\) | 0.200 | 0.800 |

The limit depends on Fisher stiffness, while **convergence speed also depends on the chosen learning rate**. None of these numbers is a trained-network result. This table is a numerical computation separate from the interpolated SVG.



### Interactive experiment: gradient steps versus Fisher stiffness

Adjust the learning rate and two stiffness values, then use **Previous / Next**, **Play / Pause**, the step slider, speed selector or **Reset**. The plot runs the actual discrete quadratic update; dashed reference lines mark stationary points. Use Tab and the arrow keys for sliders. On narrow screens, focus the plot and scroll horizontally. The values are **constructed examples**, not measured weights or Fisher estimates; with JavaScript disabled, the static diagram and numerical table above remain readable.

<div data-ewc-neat-lab="ewc" data-locale="en"><p>JavaScript-free fallback: the preceding table shows computed updates at steps 0, 1, 4, 8, 18 and the analytical limits.</p></div>


The interactive controls identify coordinates 1 and 2 rather than assuming a fixed stiffness ranking: their allowed ranges can overlap. The default coordinate 1 is stiffer. All slider settings satisfy 0 < η(1+s) < 2, so the toy iterates converge; values above 1 produce alternating errors rather than monotone movement. The original SVG remains an interpolation, holds its endpoint, and resets at the next loop.


### Animated walkthrough: several stored anchors

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-multiple-anchors-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-multiple-anchors-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-multiple-anchors-still.svg" alt="Two old anchors of unequal stiffness combine into one weighted center; the new-task optimum pulls the combined stationary point toward minus one" />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-multiple-anchors-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space).

For a single coordinate, let two stored old-task penalties have anchors $-2$ and $2$ and stiffnesses $1$ and $3$ (stiffness includes $\lambda$). Introduce a constructed new-task loss $\tfrac{s}{2}(\theta+1)^2$. Then

$$
L_s(\theta)=\tfrac12(\theta+2)^2+\tfrac32(\theta-2)^2+\tfrac{s}{2}(\theta+1)^2,
\qquad \theta^*(s)=\frac{4-s}{4+s}.
$$

The old penalties alone have total stiffness 4 and weighted center 1: their sum equals $2(\theta-1)^2+6$. As the new-task stiffness $s$ increases through 0, 1, 2 and 4, the blue marker displays the exact stationary points 1, 0.6, 1/3 and 0. The sum of fixed quadratic penalties can be represented by a weighted center and summed stiffness up to an additive constant; this algebra is not a prescription for estimating the Fisher or a claim that every sequential EWC variant uses that center. The sweep shows distinct objectives, not training iterates.

*Original instructional animation and static fallback, CC BY-SA 4.0.*

### Animated walkthrough: what a diagonal approximation loses

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-correlated-curvature-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-correlated-curvature-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-correlated-curvature-still.svg" alt="Two equal-length displacements along opposite diagonal directions receive different full-curvature penalties but equal diagonal penalties" />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-correlated-curvature-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space).

For a **constructed** two-coordinate positive-definite curvature matrix, take $\lambda=1$ and

$$
F=\begin{bmatrix}2&1.5\\1.5&2\end{bmatrix},
\quad F_{\mathrm{diag}}=\begin{bmatrix}2&0\\0&2\end{bmatrix},
\quad P(\delta)=\tfrac12\delta^\top F\delta.
$$

For the displacements $(a,a)$ and $(a,-a)$, the full penalties are $3.5a^2$ and $0.5a^2$, while the diagonal approximation assigns both $2a^2$. The animation grows both displacements together at scales 0, 0.5 and 1; the solid ellipse and dashed circle are the full and diagonal contours at penalty 2. At scale 1 the vectors have identical Euclidean length but the full penalties differ by a factor of seven. The diagonal approximation loses that directional information even when its individual diagonal entries are exact. This is illustrative curvature, not a measured Fisher matrix or an assertion about the empirical Fisher being an exact Hessian.

*Original instructional animation and static fallback, CC BY-SA 4.0.*

### Animated walkthrough: model Fisher versus empirical Fisher

For a fixed input and a scalar Bernoulli logit $a$, write $p=\sigma(a)$ and the score $g(y)=\partial_a\log p(y\mid a)=y-p$. The model Fisher averages squared scores over labels drawn from the model itself; the empirical Fisher uses observed labels instead.[^fisher-estimator] With a mean-over-examples normalization, these are different estimators, not generally interchangeable.

$$
F=p(1-p)^2+(1-p)p^2=p(1-p),\qquad \widetilde F=(y_{\rm obs}-p)^2
$$

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-label-source-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-label-source-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-label-source-still.svg" width="640" height="360" alt="At p=0.8, label 1 contributes 0.032 and label 0 contributes 0.128 to the model Fisher, totaling 0.16. An observed label 1 gives empirical Fisher 0.04." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-fisher-label-source-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original teaching animation, CC BY-SA 4.0; constructed values, not model measurements.

At $p=0.8$, the score is $+0.2$ for label 1 and $-0.8$ for label 0. The animated bar accumulates their probability-weighted squared scores, $0.8(0.2)^2=0.032$ and $0.2(0.8)^2=0.128$, totaling 0.16. If the only observed label is 1, its empirical Fisher contribution is 0.04; if it were 0, it would instead be 0.64. The animation shows accumulation of fixed terms, not changes in the model. With identical parameter displacement and EWC strength, using the former estimate rather than 0.04 gives four times the penalty in this constructed example. For general network parameters, the logit Jacobian also enters the score. This comparison does not identify which estimator a particular EWC implementation uses.

### Animated walkthrough: square per-example scores before averaging

The empirical Fisher diagonal requires averaging the square of each example's score, not squaring an averaged mini-batch gradient. For scores $g_j$ of a single coordinate and a batch of size $B$,

$$
\frac1B\sum_j g_j^2-\left(\frac1B\sum_j g_j\right)^2
=\frac1B\sum_j(g_j-\bar g)^2\ge 0.
$$

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-batch-cancellation-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-batch-cancellation-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-batch-cancellation-still.svg" width="640" height="360" alt="Two sample scores plus and minus 0.5 yield two squared scores of 0.25; averaging these gives 0.25. Averaging scores first cancels them, then squaring gives zero." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-fisher-batch-cancellation-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original teaching animation, CC BY-SA 4.0; constructed values, not model measurements.

Take two labels 1 and 0 at the same logit $a=0$ ($p=0.5$). The left branch squares each score, then adds two contributions of $0.125$ to the mean; the right branch moves the two signed scores toward their midpoint, then squares that zero mean. The moving markers illustrate averaging, not parameter updates. Squaring the batch-mean loss gradient gives the same zero because changing the sign of all scores does not affect a square. The incorrect aggregation could eliminate protection for this coordinate despite nonzero individual score magnitudes. This is a statement about a particular aggregation, not a claim that all batched Fisher estimators are invalid: vectorized per-example gradients or other correctly normalized estimators can be used. Specify label source, reduction and normalization when reporting an EWC implementation.

### Animated walkthrough: Monte Carlo model Fisher

The model-label expectation above can also be estimated by drawing independent labels from the fixed model distribution, rather than enumerating every label. For a fixed Bernoulli logit with $p=0.75$, let $Y_j\sim\operatorname{Bernoulli}(p)$ independently. The estimator

$$
\widehat F_n=\frac{1}{n}\sum_{j=1}^n(Y_j-p)^2
$$

has expectation $p(1-p)=0.1875$ and variance $\operatorname{Var}[(Y-p)^2]/n=0.046875/n$. It is unbiased at fixed model parameters and input, but individual finite draws fluctuate; neither monotonic convergence nor exact equality at a given sample count is guaranteed. This is distinct from using observed training labels.[^fisher-estimator]

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-monte-carlo-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-monte-carlo-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-monte-carlo-still.svg" width="640" height="360" alt="Four model-label draws 1, 1, 0, 1 reveal running squared-score means 0.0625, 0.0625, 0.2292, 0.1875 against the exact Fisher reference 0.1875." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-fisher-monte-carlo-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

The bars reveal each successive sample mean (rounded to four decimals), not gradient updates. The illustrative draw sequence $1,1,0,1$ gives squared scores $1/16,1/16,9/16,1/16$. The running mean crosses above the exact expectation after the third draw and equals it after the fourth only because this chosen sequence happens to have the model's label proportions. In a general classifier the score includes the parameter Jacobian, and an expectation over inputs also needs an explicit input sampling or weighting rule.

### Animated walkthrough: unequal mini-batch weighting

Even after computing per-example squared scores correctly, averaging mini-batch means without their sample counts can change the estimate. If batch $b$ contains $n_b$ samples and $M_b$ is its mean squared score for one parameter, the equally weighted **sample** estimate is

$$
\widehat F=\frac{\sum_b n_b M_b}{\sum_b n_b}.
$$

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-batch-weighting-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-batch-weighting-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-batch-weighting-still.svg" width="640" height="360" alt="Three squared scores 0.04 in batch one and one score 0.64 in batch two give sample-weighted mean 0.19 versus equal-batch mean 0.34." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-fisher-batch-weighting-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

In the constructed example, $n_1=3$, $M_1=0.04$, $n_2=1$, and $M_2=0.64$. The upper bar accumulates $0.03+0.16=0.19$ using sample counts; the lower bar accumulates $0.02+0.32=0.34$ with equal batch weights. Both bars use a common linear scale. The latter gives the small batch more weight per sample. In code, accumulate squared-score sums and the number of valid examples, then divide once, including a short final batch or uneven distributed shards. Different weights may be intentional when the target is not an equal-sample average. This example assumes no additional sample weights and no changes to the model between batches.

### Animated walkthrough: Fisher under coordinate scaling

For a Bernoulli model with logit $a=w=2u$, the two parameterizations describe exactly the same distributions. At the old-task anchor $w^*=u^*=0$, the model Fisher with respect to $w$ is $F_w=1/4$. By the score chain rule, $\partial_u\log p=2\partial_w\log p$, so $F_u=4F_w=1$. For corresponding displacements $\Delta w=2\Delta u$, the fixed quadratic EWC penalty with $\lambda=1$ satisfies

$$
P_w=\tfrac12F_w(\Delta w)^2=\tfrac12F_u(\Delta u)^2=P_u.
$$

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-coordinate-scale-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-coordinate-scale-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-coordinate-scale-still.svg" width="640" height="360" alt="Equivalent linear coordinates w and u have Fisher values 0.25 and 1; displacements 1 and 0.5 give equal penalties 0.125." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-fisher-coordinate-scale-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Both bars use a common displacement scale from 0 to 2 and grow in the ratio 2:1; the two final penalties equal 0.125. The displayed displacement labels specify the endpoints, not the instantaneous intermediate values. These are corresponding displacements of a fixed quadratic, not optimizer iterates. A larger diagonal Fisher value alone therefore need not imply greater functional protection: the parameter units matter. This exact equality applies to a scalar linear rescaling with corresponding anchors, and does not establish invariance of diagonal EWC under general coordinate mixing or nonlinear reparameterization.

### Animated walkthrough: Fisher depends on input weighting

The model Fisher averages over model-generated labels and a chosen input distribution (see Kunstner et al., 2019, Section 3.2).[^fisher-estimator] For a scalar logistic model with logit $a=wx$, the score with respect to $w$ is $x(y-p)$, so the conditional model Fisher is $F(w\mid x)=x^2p(1-p)$. At $w=0$, all inputs have $p=0.5$ but their conditional Fisher values need not agree.

$$
F_q(w)=\mathbb E_{x\sim q}[x^2p(1-p)].
$$

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-fisher-input-mixture-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-fisher-input-mixture-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-fisher-input-mixture-still.svg" width="640" height="360" alt="Conditional Fisher at x=1 and x=3 is 0.25 and 2.25. Two input mixtures yield weighted sums 0.75 and 1.75." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-fisher-input-mixture-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

The blue and orange contributions share one linear scale. With input probabilities $(0.75,0.25)$ on $(1,3)$, the sum is $0.1875+0.5625=0.75$; with probabilities $(0.25,0.75)$, it is $0.0625+1.6875=1.75$. The model and anchor never change. These are two different normalized input expectations, not two estimators of an identical target. Input selection, replay composition and explicit weighting can therefore change the EWC penalty even if model parameters and label sampling policy are fixed. State the input distribution and normalization when reporting the estimate.

### Animated walkthrough: a local Fisher quadratic is not exact KL

For a fixed input, consider the old Bernoulli model with logit zero and the new logit displacement $\delta$. In natural logarithm units the exact old-to-new divergence and the fixed-anchor Fisher penalty with $\lambda=1$ are

$$
D_{\mathrm{KL}}(p_0\|p_\delta)=\log\cosh(\delta/2),\qquad
P(\delta)=\tfrac12 F_0\delta^2=\delta^2/8.
$$

The Fisher metric describes the second-order local expansion of KL, not a globally exact distance.[^fisher-local]
<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-local-kl-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-local-kl-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-local-kl-still.svg" width="640" height="360" alt="The exact KL curve and the fixed Fisher quadratic initially coincide; at logit displacement four their values are approximately 1.325 and 2 respectively." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-local-kl-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not model measurements.

The markers sweep the same displacement from zero to four along sampled curves (17 points with linear interpolation). At $\delta=4$, exact KL is about 1.325 nats while the quadratic is 2. This gap arises even in a single coordinate with an exact model Fisher at the anchor, independently of diagonalization or sampling error. The quadratic overestimates KL in this specific symmetric Bernoulli example; no general overestimation guarantee is implied. The sweep is not an optimization trajectory or an assertion that the EWC objective equals predictive KL for arbitrary models.

### Animated walkthrough: separate sequential anchors versus recursive Laplace

The algebra of combining fixed quadratics above is exact, but their centers matter. Huszár (2018) argued that using a separate penalty centered at each sequential optimum can count older evidence more than once under a recursive Laplace interpretation.[^ewc-recursive] Kirkpatrick et al. (2018) acknowledged the different multi-task objectives while defending the empirical usefulness of the original penalty.[^ewc-reply]

Take the constructed losses $L_A(\theta)=\theta^2$ and $L_B(\theta)=(\theta-6)^2$ with unit EWC strength and exact per-task curvature 2. After A, the optimum is 0; minimizing B with A's penalty gives the joint optimum 3. Before C, compare

$$
P_{\mathrm{separate}}(\theta)=\theta^2+(\theta-3)^2,\qquad
P_{\mathrm{recursive}}(\theta)=2(\theta-3)^2.
$$

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ewc-recursive-anchor-still.svg" data-motion-src="../../../../assets/concept-animations/ewc-recursive-anchor-motion.svg" data-still-src="../../../../assets/concept-animations/ewc-recursive-anchor-still.svg" width="640" height="360" alt="Task A optimum zero and B-only optimum six give joint optimum three. The separate sequential anchors create center 1.5 with gradient +6 at three; the recursive anchor stays at three with gradient zero." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/ewc-recursive-anchor-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not model measurements.

The separate penalty has center 1.5 and gradient $+6$ at $\theta=3$, pulling back toward A even before a new-task gradient is applied. The recursive penalty has center 3 and gradient zero there; it matches $L_A+L_B$ up to a constant. Both have curvature 4. The moving markers interpolate between calculated centers, not optimizer steps; the orange arrow denotes the negative-gradient direction at the joint optimum. This example assumes exact quadratic losses, no Fisher decay and no additional prior; practical Fisher estimates and online variants may differ. It does not imply recursive EWC always performs better empirically.

## Key methods

### Overcoming catastrophic forgetting in neural networks (Kirkpatrick et al., 2017)

- **Problem:** gradient-based training on a sequence of tasks overwrites the weights that earlier tasks depended on, so the network forgets. The paper frames learning tasks in sequence as crucial for artificial intelligence, and treats forgetting as the obstacle.
- **Core idea:** penalise changes to each weight in proportion to its estimated importance for the old task, using the Fisher information as the importance measure. Important weights stay close to their old values, and unimportant weights adapt to the new task.
- **Equation or algorithm:** the penalised loss above, with a diagonal Fisher computed after each task. One penalty term per old task extends the method to several tasks.
- **Results:** on the MNIST permutation tasks, the results appear only as figures, and the text gives no accuracy values. On sequential Atari 2600 games, the paper plots total human-normalised scores, capped at 10. The per-game scores appear only as plots, so this page does not quote them. The paper's settings include ten games per sequence, drawn at random from those that DQN plays at human level or above, and an EWC penalty scaling factor of 400 in the appendix. The paper reports that EWC does not reach the score of ten separate DQNs.
- **Limitations:** the paper's diagonal, point-estimate treatment of the weights is an approximation. It reports that EWC lets "a large number of tasks to be learned in sequence, with only modest growth in the error rates", but its figures show only a few task sequences, so the scaling claim is qualitative.

## Connections

- Other penalty and distillation methods in the same family, such as synaptic intelligence and learning without forgetting, are listed on the [Regularisation-based Continual Learning](index.md) page. They estimate importance online or distil old outputs instead of using the Fisher.
- The main alternative that keeps old data is [replay and memory](../replay-and-memory/index.md).
- Starting from a pre-trained model, as in [fine-tuning and adaptation](../../transfer/fine-tuning-and-adaptation/index.md), is a simpler way to reduce forgetting in many practical settings.
- A method that learns starting points for fast adaptation, rather than protecting old tasks, is [MAML](../../meta-learning/optimisation-based/maml.md).

## Open questions

- Would a fuller posterior, or a Bayesian treatment of the weights, fix the underestimated uncertainty at an acceptable cost? The paper suggests this but does not test it.
- How much does the choice of Fisher estimator, sampled or empirical, change the result?
- How well does a diagonal importance estimate hold up over many tasks?

## References

### Seminal papers

- Kirkpatrick, J. et al. (2017). Overcoming catastrophic forgetting in neural networks. *PNAS* 114(13), 3521–3526. https://pmc.ncbi.nlm.nih.gov/articles/PMC5380101 — Introduces EWC. The arXiv preprint is [arXiv:1612.00796](https://arxiv.org/abs/1612.00796).
- Zenke, F., Poole, B. & Ganguli, S. (2017). Continual Learning Through Synaptic Intelligence. arXiv:1703.04200. https://arxiv.org/abs/1703.04200 — Each connection tracks how useful it has been for earlier tasks during training, an alternative to a Fisher-based penalty.
- Li, Z. & Hoiem, D. (2016). Learning without Forgetting. arXiv:1606.09282. https://arxiv.org/abs/1606.09282 — Keeps earlier behaviour by distilling the old model's outputs on new data, so the old training data is not needed.

- Kunstner, F., Balles, L. & Hennig, P. (2019). Limitations of the empirical Fisher approximation for natural gradient descent. NeurIPS. https://papers.neurips.cc/paper_files/paper/2019/hash/46a558d97954d0692411c861cf78ef79-Abstract.html — Distinguishes the model Fisher from observed-label gradient outer products and analyses their limitations.

- Ollivier, Y., Arnold, L., Auger, A. & Hansen, N. (2017). Information-geometric optimization algorithms: A unifying picture via invariance principles. JMLR 18(18). https://jmlr.org/papers/v18/14-467.html — Section 2.1.2 derives the local KL/Fisher relation.
- Huszár, F. (2018). Note on the quadratic penalties in elastic weight consolidation. PNAS 115(11), E2496–E2497. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856534/ — Derives the recursive penalty for sequential tasks.
- Kirkpatrick, J. et al. (2018). Reply to Huszár: The elastic weight consolidation penalty is empirically valid. PNAS 115(11), E2498. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856563/ — Discusses differences between the penalties and empirical validity.

### Surveys and textbooks

- De Lange, M. et al. (2021). A continual learning survey: Defying forgetting in classification tasks. IEEE TPAMI. https://doi.org/10.1109/TPAMI.2021.3057446 (arXiv:1909.08383, https://arxiv.org/abs/1909.08383) — Compares regularisation, replay and architecture methods on common benchmarks.
- Parisi, G. I. et al. (2019). Continual Lifelong Learning with Neural Networks: A Review. arXiv:1802.07569. https://arxiv.org/abs/1802.07569 — Reviews continual learning methods for reducing catastrophic forgetting and their links to biological learning.

[^fisher-estimator]: Kunstner, F., Balles, L. & Hennig, P. (2019). Limitations of the empirical Fisher approximation for natural gradient descent. NeurIPS. https://papers.neurips.cc/paper_files/paper/2019/hash/46a558d97954d0692411c861cf78ef79-Abstract.html — Defines model and empirical Fisher using different label distributions.

[^fisher-local]: Ollivier, Y., Arnold, L., Auger, A. & Hansen, N. (2017). Information-geometric optimization algorithms: A unifying picture via invariance principles. JMLR 18(18). https://jmlr.org/papers/v18/14-467.html — Section 2.1.2 derives the local KL/Fisher relation.

[^ewc-recursive]: Huszár, F. (2018). Note on the quadratic penalties in elastic weight consolidation. PNAS 115(11), E2496–E2497. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856534/ — Derives the recursive penalty for sequential tasks.

[^ewc-reply]: Kirkpatrick, J. et al. (2018). Reply to Huszár: The elastic weight consolidation penalty is empirically valid. PNAS 115(11), E2498. https://pmc.ncbi.nlm.nih.gov/articles/PMC5856563/ — Discusses differences between the penalties and empirical validity.
