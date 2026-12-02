---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - calibration
---

# Brier Score

The Brier score is the mean squared difference between each predicted probability and the observed outcome. It is the probabilistic counterpart of mean squared error, and it is bounded, so one bad prediction cannot dominate the way it can with [log-loss](log-loss.md).

## Definition

For a binary outcome $y \in \{0, 1\}$ and predicted probability $p$, averaged over $n$ samples:

$$\text{Brier} = \frac{1}{n} \sum_{i=1}^{n} (p_i - y_i)^2$$

Lower is better. Predicting $p = 0.5$ everywhere gives 0.25, a simple baseline. The score is 0 only when every prediction is correct and fully confident.

## Animated explanation: expected Brier risk

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Brier score animation: focus here and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-expected-risk-still.svg" data-motion-src="../../../../assets/concept-animations/brier-expected-risk-motion.svg" data-still-src="../../../../assets/concept-animations/brier-expected-risk-still.svg" alt="Three Brier-loss curves for a binary event: observed positive, observed negative, and expected loss. A forecast cursor sweeps toward the expected-risk minimum at probability 0.70.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. On the MkDocs site, use Play/Pause; the image can be scrolled horizontally with keyboard focus on narrow screens. GitHub displays the complete static plot.* [Full SVG animation](../../../../assets/concept-animations/brier-expected-risk-motion.svg).

For a **schematic** Bernoulli event with true event rate $q=0.70$, the two observed-outcome squared losses are $(1-p)^2$ and $p^2$. The purple curve averages them using the **outcome probabilities**, not an observed dataset:

$$
\begin{aligned}
\mathbb E[L(p,Y)]
  &= 0.7(1-p)^2+0.3p^2 \\
  &= (p-0.7)^2+0.21.
\end{aligned}
$$

The moving forecast $p$ changes both possible losses at once. The minimum at $p=q=0.70$ is **0.21**, not zero: the residual $q(1-q)$ is the irreducible variability of the binary outcome. No model was trained or evaluated to produce these numbers.

## Animated explanation: reliability, resolution and uncertainty

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Brier decomposition animation; focus and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-murphy-decomposition-still.svg" data-motion-src="../../../../assets/concept-animations/brier-murphy-decomposition-motion.svg" data-still-src="../../../../assets/concept-animations/brier-murphy-decomposition-still.svg" alt="Brier score decomposition: uncertainty 0.25 plus reliability penalty 0.04 minus resolution 0.01 gives 0.28; a moving cursor highlights each term.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. Play/Pause is available on MkDocs; keyboard-focus the image to pan on narrow screens. GitHub displays a complete static fallback.* [Open full SVG animation](../../../../assets/concept-animations/brier-murphy-decomposition-motion.svg).

For a **constructed sample** of ten binary outcomes, five have forecast $p=0.2$ and an observed event rate of $0.4$; the other five have $p=0.8$ and an observed rate of $0.6$. There are five positives in total. Because all predictions within a group are identical, the **exact finite-sample** Murphy decomposition applies:

$$
\mathrm{BS}=\mathrm{UNC}+\mathrm{REL}-\mathrm{RES}
$$

$$
=0.25+0.04-0.01=0.28.
$$

The diagram first identifies the base-rate uncertainty $\bar y(1-\bar y)=0.25$, then adds the squared forecast-versus-bin-frequency penalty $0.04$, and subtracts $0.01$ for the bin frequencies' separation from the overall rate. Directly averaging the ten casewise squared errors also gives $0.28$. **Lower reliability error and higher resolution improve the Brier score**; the negative sign on resolution is intentional. These are illustrative counts, not observed model performance. The exact identity here depends on grouping *identical* forecasts; arbitrary coarse bins can introduce a within-bin approximation.

## Animated explanation: coarse grouping can change the score

The exact Murphy decomposition above assumes identical forecasts within each group. If a coarse bin contains different forecasts, replacing each forecast by the bin mean evaluates a **different predictor**. The resulting score need not be either an upper or a lower bound for the original score.

Take two illustrative forecasts (0.1, 0.9). With observed outcomes (0, 1), their raw Brier score is 0.01; with reversed outcomes (1, 0), it is 0.81. Replacing both forecasts by 0.5 yields 0.25 in both cases. The coarse summary retains the same mean forecast and event frequency, but loses the association between the original forecasts and outcomes.

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Coarse grouping changes the Brier score">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-coarse-grouping-still.svg" data-motion-src="../../../../assets/concept-animations/brier-coarse-grouping-motion.svg" data-still-src="../../../../assets/concept-animations/brier-coarse-grouping-still.svg" alt="Two forecasts move from 0.1 and 0.9 to their shared mean 0.5. The aligned-outcome score rises from 0.01 to 0.25, while the reversed-outcome score falls from 0.81 to 0.25." width="640" height="360">
</div>
</div>

*Original instructional animation (CC BY-SA 4.0).* Use Play/Pause on MkDocs; focus the image region to scroll horizontally on narrow screens. [Static GitHub preview](../../../../assets/concept-animations/brier-coarse-grouping-still.svg).

The moving forecast markers show a continuous illustrative shrinkage toward the group mean, while the two score bars use a common zero-to-one scale. The dashed line marks the grouped score, and the raw scores remain labelled for comparison. Intermediate frames interpolate between exact arithmetic samples, rather than showing a fitted calibration algorithm. These are constructed outcomes, not model measurements. Do not substitute the grouped score for the raw casewise Brier score without stating the grouping approximation.

## Animated explanation: probability pooling and disagreement

For multiple probability forecasts of the **same** binary outcome, squared loss has an exact averaging identity. With equally weighted forecasts $p_m$ and mean $\bar p$, expand each squared error around $\bar p$:

$$
\frac{1}{M}\sum_m(p_m-y)^2
=(\bar p-y)^2+\frac{1}{M}\sum_m(p_m-\bar p)^2.
$$

The cross term vanishes because the deviations sum to zero. The mean member loss therefore equals the pooled loss plus the population variance across member forecasts (denominator $M$, not $M-1$). This identity holds case by case, so averaging over evaluation cases preserves it.

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Brier pooling and member disagreement">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-pooling-gap-still.svg" data-motion-src="../../../../assets/concept-animations/brier-pooling-gap-motion.svg" data-still-src="../../../../assets/concept-animations/brier-pooling-gap-still.svg" alt="Two member forecasts separate from their common mean 0.5 to 0.1 and 0.9; the pooled loss stays 0.25 and the mean member loss grows by the disagreement variance to 0.41." width="640" height="360">
</div>
</div>

*Original instructional animation (CC BY-SA 4.0).* Use Play/Pause on MkDocs; focus the image region to scroll horizontally on narrow screens. [Static GitHub preview](../../../../assets/concept-animations/brier-pooling-gap-still.svg).

For the illustrative outcome 1, the animation separates two forecasts symmetrically around 0.5. The teal segment is the pooled Brier loss (0.25 throughout); the orange segment is the member variance, which grows to 0.16. The mean member loss reaches 0.41, not the pooled loss of 0.25. Bars share a zero-to-one scale; values between exact samples are visually interpolated. This is an arithmetic example, not measured model performance. Pooling cannot be worse than the mean member Brier loss for the same cases, but it can be worse than the best member and does not guarantee calibration.

## Animated explanation: skill depends on the reference

A low raw score can be misleading for rare events. Compare a model against a specified reference forecast on the same cases:

$$
\mathrm{BSS}=1-\frac{\mathrm{BS}}{\mathrm{BS}_{\mathrm{ref}}}.
$$

For a constant forecast equal to the empirical event fraction $q$ on the evaluated cases, the reference score is exactly $q(1-q)$. In the illustration the model score is fixed at 0.04, while the event fraction varies from 0.05 to 0.50.

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Event rate rises from 0.05 to 0.50; the reference score increases from 0.0475 to 0.25 while the model stays at 0.04. Skill rises from 0.158 to 0.840.">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-skill-prevalence-still.svg" data-motion-src="../../../../assets/concept-animations/brier-skill-prevalence-motion.svg" data-still-src="../../../../assets/concept-animations/brier-skill-prevalence-still.svg" alt="Event rate rises from 0.05 to 0.50; the reference score increases from 0.0475 to 0.25 while the model stays at 0.04. Skill rises from 0.158 to 0.840." width="640" height="360">
</div>
</div>

*Original instructional animation (CC BY-SA 4.0).* Use Play/Pause on MkDocs; focus the image region to scroll horizontally on narrow screens. [Static GitHub preview](../../../../assets/concept-animations/brier-skill-prevalence-still.svg).

Follow the event-rate marker, the changing reference bar, and the resulting skill bar. The dashed markers retain the starting values. At $q=0.05$ the skill is $3/19$ (about 0.158); at $q=0.50$ it is 0.84. These are schematic comparisons with a stipulated model loss, not measurements of one model under distribution shift. Intermediate frames interpolate between arithmetic samples. A skill score of zero matches the reference, a negative score is worse, and the score is undefined for a zero-loss reference. The plotted range is only the positive range used in this example. A deployed baseline should be fitted without test-label leakage; if its forecast differs from the evaluated event fraction, compute its actual casewise score instead of substituting $q(1-q)$. Skill values across different references are not directly interchangeable.

## Animated explanation: multiclass probability redistribution

For one observed class $y$ among $K$ classes, use the summed (unscaled) multiclass convention

$$
\mathrm{BS}_{K}=\sum_{k=1}^{K}(p_k-\mathbf{1}[y=k])^2.
$$

This lies in [0, 2]; for two classes it is twice the binary one-coordinate score defined above. Other conventions divide by two or by the number of classes, so report the normalization when comparing results.

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Class A is observed and its probability stays 0.6. Probability transfers from class B to C, from (0.6, 0.4, 0) to (0.6, 0.2, 0.2); summed Brier loss decreases from 0.32 to 0.24, while log loss is unchanged.">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/brier-multiclass-redistribution-still.svg" data-motion-src="../../../../assets/concept-animations/brier-multiclass-redistribution-motion.svg" data-still-src="../../../../assets/concept-animations/brier-multiclass-redistribution-still.svg" alt="Class A is observed and its probability stays 0.6. Probability transfers from class B to C, from (0.6, 0.4, 0) to (0.6, 0.2, 0.2); summed Brier loss decreases from 0.32 to 0.24, while log loss is unchanged." width="640" height="360">
</div>
</div>

*Original instructional animation (CC BY-SA 4.0).* Use Play/Pause on MkDocs; focus the image region to scroll horizontally on narrow screens. [Static GitHub preview](../../../../assets/concept-animations/brier-multiclass-redistribution-still.svg).

The two wrong-class probabilities move in opposite directions while the true-class probability remains fixed. The per-class squared errors and their sum change together. For the schematic forecasts $(0.6,0.4,0)$ and $(0.6,0.2,0.2)$ with observed class A, the summed loss decreases from 0.32 to 0.24; log loss remains $-\log(0.6)$. More generally, with true-class probability fixed, spreading the remaining mass equally among the other classes minimizes the sum of their squared probabilities. This is a casewise comparison, not a recommendation to flatten a trained model's wrong-class probabilities; both Brier and log loss are strictly proper in expectation under their usual conventions. Intermediate frames interpolate between arithmetic samples. No model was trained or evaluated.

## Interpretation

Because the squared error is bounded, a confident mistake costs at most 1 for that sample, while log-loss has no upper limit. The Brier score is a proper scoring rule, so it is minimised by reporting true probabilities.

## When to use it

Use the Brier score when the probabilities are used directly and a single bounded measure is wanted, or when outliers in the predictions should not dominate the result.

## Worked example

Using the same predictions, the squared errors are $0.01$, $0.64$, $0.09$ and $0.16$. The Brier score is their mean, $0.225$. Unlike log loss, the squared error is bounded, so one confident mistake adds at most 1 to a case's contribution.

## Properties and variants

- **Proper scoring rule.** The Brier score is the mean squared difference between the predicted probability and the 0/1 outcome. Its expected value is minimised by the true probability, so like log loss it rewards honest probabilities.
- **Bounded.** For binary outcomes each case contributes between 0 and 1, so one extreme mistake cannot dominate the total the way it can with log loss.
- **Skill score.** Comparing with a forecast that always outputs the prevalence $\pi$ gives the Brier skill score $1 - \mathrm{BS} / \mathrm{BS}_{\mathrm{ref}}$, where $\mathrm{BS}_{\mathrm{ref}} = \pi(1 - \pi)$. Positive values mean the model beats the constant baseline.
- **Limit.** The penalty is quadratic, so it reacts less to rare, confident mistakes, which may matter in safety-critical settings.

## Pitfalls

- **Rare events.** For a rare outcome, a model that predicts a small constant probability has a low Brier score without any skill. Compare it with the base rate, $p_{\text{base}}(1 - p_{\text{base}})$, as a baseline.
- **Ranking only.** The score measures probability quality. A model can rank cases well and still score poorly if its probabilities are miscalibrated.

## Related metrics

[Log-loss](log-loss.md) penalises confident errors more strongly. [Calibration error](calibration-error.md) isolates the calibration part. The family overview is [Probabilistic Metrics](index.md).

## References

### Seminal papers

- Murphy, A. H. (1973). *A New Vector Partition of the Probability Score*. *Journal of Applied Meteorology*, 12(4), 595–600. https://doi.org/10.1175/1520-0450(1973)012%3C0595:ANVPOT%3E2.0.CO;2 — Original reliability–resolution–uncertainty decomposition of probability scores.

### Articles and documentation

- scikit-learn contributors. *brier_score_loss*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html — API reference describing the score as the mean squared difference between predicted probability and actual outcome.
- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — Overview of scorers that use predicted probabilities.

### Additional sources

- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — Textbook with a free online draft on probabilistic machine learning.
- Niculescu-Mizil, A. & Caruana, R. (2005). Predicting good probabilities with supervised learning. ICML. https://doi.org/10.1145/1102351.1102430 — Compares probability calibration across common classifiers and the effect of calibration methods.
- *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*, 2nd edition. https://hastie.su.domains/ElemStatLearn/ — Standard textbook on statistical learning and its evaluation.
