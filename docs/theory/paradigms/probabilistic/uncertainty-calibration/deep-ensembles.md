---
status: complete
last_reviewed: 2026-11-04
related:
  - theory/paradigms/probabilistic/uncertainty-calibration
tags:
  - uncertainty quantification
  - ensembles
  - neural networks
aliases:
  - 深度集成
  - Deep ensembles
  - Neural network ensembles
---

# Deep Ensembles

A deep ensemble trains several neural networks independently, each from a different random initialisation and data order, and averages their predictive distributions. The spread of the members' predictions gives an estimate of uncertainty. Part of [Uncertainty quantification and calibration](index.md).

## Overview

Averaging several models often improves accuracy, a fact known from the early neural-network ensemble work (Hansen & Salamon, 1990). Lakshminarayanan et al. (2017) showed that ensembles of networks, each trained with a proper scoring rule, also give well-calibrated uncertainty, including on inputs far from the training data. The method needs no change to the architecture and is simple to implement.

## Key concepts

- **Ensemble member**: a network with its own random initialisation and training order.
- **Mixture prediction**: the average of the members' predictive distributions, \(p(y\mid x)=\frac{1}{M}\sum_m p_m(y\mid x)\).
- **Disagreement**: the variation between members, which is larger where the data are unfamiliar.
- **Proper scoring rule**: the negative log-likelihood, which trains each member to report calibrated probabilities.

## How it works

Train \(M\) networks on the same data, each with different random seeds. For a new input, average the predicted distributions. The average is the ensemble's prediction, and its entropy or the disagreement between members serves as an uncertainty measure. Lakshminarayanan et al. (2017) also add adversarial training to encourage smoothness, and they train each member to output both a mean and a variance for regression.

Fort, Hu and Lakshminarayanan (2019) argue that the diversity of ensemble members comes from their different basins in the loss landscape, which explains why independently trained networks disagree more than networks from a single run.


<div style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Deep ensemble probability aggregation animation">
<div style="width:720px">
<img data-source-asset-urls src="../../../../assets/concept-animations/deep-ensemble-spread-still.svg" data-motion-src="../../../../assets/concept-animations/deep-ensemble-spread-motion.svg" data-still-src="../../../../assets/concept-animations/deep-ensemble-spread-still.svg" alt="Three illustrative classifiers send probabilities to a shared axis. Close predictions of 0.72, 0.76, 0.80 average to 0.76, while dispersed predictions of 0.20, 0.50, 0.80 average to 0.50." width="720" height="400">
</div>
</div>

*Original teaching animation (CC BY-SA 4.0).* The coloured points represent **independent members' predictions, not training trajectories**. For one hypothetical input, (0.72, 0.76, 0.80) averages to 0.76 with little disagreement; for another, (0.20, 0.50, 0.80) averages to 0.50 with more disagreement. Each point travels to its reported class probability, then the spread and mixture mean are highlighted. **All values are invented schematic outputs, not empirical model measurements.** Larger member spread is a useful heuristic for uncertainty, not a calibrated epistemic posterior or a guarantee of out-of-distribution detection. On MkDocs use Play/Pause; [GitHub's static preview](../../../../assets/concept-animations/deep-ensemble-spread-still.svg) shows both completed aggregations. Scroll horizontally on narrow screens. See Lakshminarayanan et al. (2017) in References.

Positions before arrival are a source-to-chart reading guide, not intermediate prediction probabilities. The mean and shaded min–max range appear only after arrival; that range is not a confidence interval. The rows are different inputs, not a controlled experiment changing only disagreement. Focus the figure and use the arrow keys to scroll.

### Regression: predictive variance decomposition

For equally weighted predictive distributions with means $\mu_m$ and variances $\sigma_m^2$, the law of total variance gives the exact mixture variance:

$$
\begin{aligned}
\bar\mu &= \frac{1}{M}\sum_m\mu_m,\\
\operatorname{Var}(Y\mid x)&=\frac{1}{M}\sum_m\sigma_m^2\\
&\quad+\frac{1}{M}\sum_m(\mu_m-\bar\mu)^2.
\end{aligned}
$$

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Ensemble predictive variance decomposition">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ensemble-regression-variance-still.svg" data-motion-src="../../../../assets/concept-animations/ensemble-regression-variance-motion.svg" data-still-src="../../../../assets/concept-animations/ensemble-regression-variance-still.svg" alt="Two equal-weight Gaussian ensembles have mean zero and variance two. The first has coincident means and member variances two; the second has means minus one and one and member variances one. Within-member variance grows before between-member variance." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/ensemble-regression-variance-still.svg).

The blue intervals are member means ± one standard deviation, with the dashed centre at zero. The upper case has means (0,0) and variances (2,2), giving 2+0=2; the lower case has means (-1,1) and variances (1,1), giving 1+1=2. The two mixtures have the same first two moments, not necessarily the same distribution. The teal bar accumulates mean member variance before the orange between-mean variance; intermediate bar lengths are a reading guide, not partial inference results. This is the variance formula used in Lakshminarayanan et al. (2017), with synthetic inputs.

A moment-matched Gaussian need not equal the mixture. In these examples the fourth raw moment is 12 for the upper mixture and 10 for the lower mixture: for a Gaussian with mean $\mu$ and variance $v$, it is $\mu^4+6\mu^2v+3v^2$. The mixture density and tail probabilities can therefore differ despite identical means and variances; the displayed member intervals are not mixture credible intervals.

### Classification: predictive entropy versus disagreement

Let $q_m$ be each member's categorical distribution and $\bar q=M^{-1}\sum_m q_m$. With base-two logarithms,

$$
\begin{aligned}
H(\bar q)&=\frac{1}{M}\sum_m H(q_m)\\
&\quad+\frac{1}{M}\sum_m D_{\mathrm{KL}}(q_m\Vert\bar q).
\end{aligned}
$$

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Ensemble predictive entropy decomposition">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ensemble-predictive-entropy-still.svg" data-motion-src="../../../../assets/concept-animations/ensemble-predictive-entropy-motion.svg" data-still-src="../../../../assets/concept-animations/ensemble-predictive-entropy-still.svg" alt="Both binary ensembles average to class-one probability one half. Members predict one half each in the first case and 0.1 and 0.9 in the second. Mean member entropy and Jensen-Shannon disagreement sum to one bit." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/ensemble-predictive-entropy-still.svg).

Dark blue denotes class-one probability, light blue its complement. Upper probabilities (0.5,0.5) give 1+0=1 bit; lower probabilities (0.1,0.9) give approximately 0.469+0.531=1 bit. Both have the same mixture entropy, yet different disagreement. The second term is the equally weighted Jensen–Shannon divergence, or mutual information between the uniformly selected member index and a label drawn from that member, not generally mutual information under a Bayesian parameter posterior. The bars grow in sequence; the values are fixed analytic examples, not measured network outputs. Neither decomposition guarantees calibrated aleatoric or epistemic estimates without additional assumptions.

The distinction also matters when scoring an observed label. For class one, both mixtures have negative log-likelihood $-\ln(0.5)\approx0.693$ nats. The mean member negative log-likelihood in the lower case is $-[\ln(0.1)+\ln(0.9)]/2\approx1.204$ nats, not the mixture loss. Averaging probabilities before taking the logarithm is required for the mixture score; Jensen's inequality gives a mixture loss no greater than the mean member loss when the probabilities are positive. This comparison concerns one fixed observed label, not a calibration guarantee.

### Correlated errors and the benefit of averaging

Suppose the scalar prediction errors across a specified distribution of inputs and targets have equal variance $v$ and common pairwise correlation $\rho$. The variance of their arithmetic mean is

$$
\operatorname{Var}(\bar e)=v\left[\frac1M+\rho\left(1-\frac1M\right)\right].
$$

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Correlated ensemble error variance">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ensemble-correlated-errors-still.svg" data-motion-src="../../../../assets/concept-animations/ensemble-correlated-errors-motion.svg" data-still-src="../../../../assets/concept-animations/ensemble-correlated-errors-still.svg" alt="For one, two, four and eight members with unit error variance, the independent baseline shrinks from one to one eighth. At correlation one half, a growing covariance contribution leaves total variances one, 0.75, 0.625 and approximately 0.563." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/ensemble-correlated-errors-still.svg).

The teal bar is the variance under independent errors, and the orange extension is the extra covariance contribution at $\rho=0.5$. The rows accumulate those terms for $M=1,2,4,8$ with $v=1$; the final variance for eight members is exactly 0.5625. With fixed nonnegative correlation the variance tends to $v\rho$ as the number of members grows. This is a constructed second-moment calculation, not measured model errors, not predictive mixture variance, and not a claim that all networks share the same correlation. Bias is not removed by this identity: mean squared error also contains squared bias.

### Probability averaging versus logit averaging

A deep ensemble as a mixture averages probabilities, not logits. For two binary predictors with class-one probabilities 0.9 and 0.5, the probability mean is 0.70, while the mean of their log odds is $(\ln9+0)/2=\ln3$. Applying the sigmoid to that mean produces $3/(1+3)=0.75$.

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Probability versus logit pooling">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ensemble-probability-logit-pooling-still.svg" data-motion-src="../../../../assets/concept-animations/ensemble-probability-logit-pooling-motion.svg" data-still-src="../../../../assets/concept-animations/ensemble-probability-logit-pooling-still.svg" alt="The upper probability axis moves member probabilities 0.9 and 0.5 toward their mean 0.70. The lower log-odds axis moves ln 9 and zero toward ln 3, then the sigmoid produces class-one probability 0.75." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/ensemble-probability-logit-pooling-still.svg).

The hollow markers retain the member inputs and the filled markers converge to their arithmetic mean in each coordinate system; intermediate positions are a reading guide, not predictions. The output bars appear after averaging. For multiclass softmax, averaging logits and then applying softmax gives a normalized geometric mean of the member probabilities (assuming finite logits and a shared class ordering), not the arithmetic mixture. Neither operation is universally better calibrated; they represent different aggregation rules. All probabilities are synthetic analytic examples, not empirical outputs.

*The four original animations and still previews: CC BY-SA 4.0.* Use the site's Play/Pause control (Tab, then Enter); focus the figure and use arrow keys to scroll on narrow screens. Static previews show the completed calculation without motion.

## Variants

- **Snapshot ensembles** collect models from different points along one training run, which costs less but gives less diversity.
- **Randomised ensembles** change the data order, augmentations or architecture across members.
- **Parameter-efficient ensembles** such as BatchEnsemble share most weights across members, which reduces the memory and compute cost (Wen et al., 2020).
- **Bayesian-style ensembles** combine the averaging with a prior or with approximate posterior samples, linking the method to Bayesian inference (Gal & Ghahramani, 2016).

## Results and limits

- Ensembles improve both accuracy and calibration and are robust across tasks, which is why they are a strong baseline. Ovadia et al. (2019) report that ensembles remain among the most reliable methods under dataset shift.
- The cost grows linearly with the number of members, both at training and at inference time.
- Members can be too similar, so the diversity that gives the uncertainty estimate may be smaller than expected.
- An ensemble is not a true posterior over parameters. Its uncertainty is an empirical estimate and has no general guarantee.

## Applications

- **Image classification and regression**: strong baselines for accuracy and calibrated confidence (Lakshminarayanan et al., 2017).
- **Out-of-distribution detection**: flagging inputs on which members disagree.
- **Safety-critical prediction**: using disagreement to decide when to defer to a person.

## Open questions

- How many members, and how much diversity, are needed for good uncertainty at a fixed compute budget.
- Whether ensembles provide reliable uncertainty for very large models, where training each member is expensive.

## References

### Seminal papers

- Lakshminarayanan, B., Pritzel, A. & Blundell, C. (2017). Simple and scalable predictive uncertainty estimation using deep ensembles. In *Advances in Neural Information Processing Systems* 30. https://proceedings.neurips.cc/paper/2017/hash/9ef2ed4b7fd2c810847ffa5fa85bce38-Abstract.html — Introduces deep ensembles for predictive uncertainty.
- Hansen, L. K. & Salamon, P. (1990). Neural network ensembles. *IEEE Transactions on Pattern Analysis and Machine Intelligence* 12(10), 993–1001. https://doi.org/10.1109/34.58871 — Early analysis showing that averaging neural networks improves generalisation.
- Gal, Y. & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. In *Proceedings of the 33rd International Conference on Machine Learning*, PMLR 48. https://proceedings.mlr.press/v48/gal16.html — Relates ensembles of dropout-trained networks to approximate Bayesian inference.

### Surveys and textbooks

- Ovadia, Y., Fertig, E., Ren, J., Nado, Z. et al. (2019). Can you trust your model's uncertainty? Evaluating predictive uncertainty under dataset shift. In *Advances in Neural Information Processing Systems* 32. arXiv:1906.02530. https://arxiv.org/abs/1906.02530 — Benchmarks uncertainty methods, including ensembles, under dataset shift.
- Wen, Y., Tran, D. & Ba, J. (2020). BatchEnsemble: an alternative approach to efficient ensemble and lifelong learning. In *International Conference on Learning Representations*. arXiv:2002.06715. https://arxiv.org/abs/2002.06715 — Shares weights across ensemble members to cut the cost of ensembling.
- Fort, S., Hu, H. & Lakshminarayanan, B. (2019). Deep ensembles: a loss landscape perspective. arXiv:1912.02757. https://arxiv.org/abs/1912.02757 — Explains why independently trained members diverge and how that affects uncertainty.
- Guo, C., Pleiss, G., Sun, Y. & Weinberger, K. Q. (2017). On calibration of modern neural networks. In *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70. https://proceedings.mlr.press/v70/guo17a.html — Compares deep ensembles with post-hoc calibration methods for neural networks.
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Repository for Murphy's textbook series; covers ensembles and Bayesian model averaging.
