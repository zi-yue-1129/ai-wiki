---
status: complete
last_reviewed: 2026-11-04
related:
  - theory/paradigms/probabilistic/uncertainty-calibration
tags:
  - calibration
  - evaluation metric
  - uncertainty quantification
aliases:
  - 期望校準誤差
  - ECE
  - Expected calibration error
  - Calibration metric
---

# Expected Calibration Error

Expected calibration error (ECE) is a summary of miscalibration. It groups predictions into bins by confidence and averages the gap between each bin's confidence and its accuracy, weighted by the number of predictions in each bin. Part of [Uncertainty quantification and calibration](index.md).

## Overview

To check calibration, one needs a number. A reliability diagram shows the confidence and accuracy per bin, and ECE condenses that diagram into a single value. It is widely used in calibration studies of classifiers, and it was used by Guo et al. (2017) to compare calibration methods. The metric is simple, but its value depends on how the bins are chosen.

## Key concepts

- **Confidence**: the highest predicted probability for a prediction, which is the model's stated confidence in its predicted label.
- **Accuracy**: the fraction of predictions in a bin whose predicted label is correct.
- **Bin**: a range of confidence values, usually of equal width, into which predictions are grouped.
- **Reliability diagram**: a plot of accuracy against confidence per bin. A calibrated model lies on the diagonal.

## How it works

Let there be \(n\) predictions, split into \(B\) bins \(B_b\), each containing \(n_b\) predictions. Then

\[
\mathrm{ECE}=\sum_{b=1}^{B}\frac{n_b}{n}\,\big|\mathrm{acc}(B_b)-\mathrm{conf}(B_b)\big|,
\]

where \(\mathrm{acc}(B_b)\) is the accuracy in the bin and \(\mathrm{conf}(B_b)\) the average confidence. A value of zero means every bin's accuracy equals its average confidence. Guo et al. (2017) use 15 equal-width bins in their experiments.


<div style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="ECE bin aggregation animation">
<div style="width:720px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-binned-calibration-still.svg" data-motion-src="../../../../assets/concept-animations/ece-binned-calibration-motion.svg" data-still-src="../../../../assets/concept-animations/ece-binned-calibration-still.svg" alt="Three confidence bins show average confidence versus observed accuracy. Their highlighted gaps contribute 0.0125, 0.0750 and 0.0625 to an expected calibration error of 0.1500." width="720" height="400">
</div>
</div>

*Original teaching animation (CC BY-SA 4.0).* This **schematic, not model-measured**, example has 40 predictions: the three bins contain 10, 20 and 10 predictions, with respectively 2, 8 and 6 correct labels. Mean confidences are 0.25, 0.55 and 0.85; accuracies are 0.20, 0.40 and 0.60. The red brackets show absolute gaps (0.05, 0.15 and 0.25), while the animation highlights their **count-weighted** terms: 0.0125 + 0.0750 + 0.0625 = **ECE 0.1500**. Bin summaries, not individual prediction trajectories, are visualised. On the MkDocs site use Play/Pause; [GitHub's static preview](../../../../assets/concept-animations/ece-binned-calibration-still.svg) shows the complete calculation. Scroll horizontally on a narrow display. See Guo et al. (2017) in References.

This is a multiclass top-label example: 0.25 is not a valid binary top-label confidence. The moving guide connects a bin gap to its weighted term, not new observations or calibration training. Focus the figure and use the arrow keys to scroll.

### Conditioning on the predicted class

Even at a single confidence value, pooling predicted labels can hide miscalibration. Consider twenty constructed binary predictions, all with top-label confidence 0.8. Ten predict A and all are correct; ten predict B and six are correct. The pooled accuracy is 16/20 = 0.8, giving empirical top-label ECE zero. Conditioning on the predicted class instead gives signed accuracy-minus-confidence gaps of +0.2 and −0.2. Taking absolute values before averaging the two equally sized groups gives 0.2.

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Predicted-class conditional calibration">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-predicted-class-cancellation-still.svg" data-motion-src="../../../../assets/concept-animations/ece-predicted-class-cancellation-motion.svg" data-still-src="../../../../assets/concept-animations/ece-predicted-class-cancellation-still.svg" alt="Twenty predictions at confidence 0.80: ten correct predictions of A and six correct predictions of B. The class-conditioned gaps are plus and minus 0.20; pooling gives zero." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/ece-predicted-class-cancellation-still.svg).

The squares encode correct and incorrect predictions; the accuracy bars grow toward the observed rates, compared with the dashed confidence reference. Pooling the same cases hides the opposite signed gaps. The class-conditioned score here groups by the **predicted** class, not the true label, and is not the general all-class-probability ECE estimator. See Nixon et al. (2019) in References for calibration variants. This differs from [merging confidence bins](../../../evaluation/metrics/probabilistic/calibration-error.md): here the confidence is unchanged and the grouping variable is the predicted class.

### Finite-sample error under perfect population calibration

For a binary predictor reporting equal probabilities, fix a deterministic tie-breaking rule and assume independent correctness indicators with probability one half. With four observations in one occupied confidence bin, the correct count $K$ has a binomial distribution. The empirical ECE is $|K/4-1/2|$, although the population gap is zero.

$$
\begin{aligned}
\mathbb E[\widehat{\mathrm{ECE}}]
&=\sum_{k=0}^4\frac{\binom{4}{k}}{16}
  \left|\frac{k}{4}-\frac12\right|\\
&=\frac{3}{16}=0.1875.
\end{aligned}
$$

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Finite-sample calibration error">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-finite-sample-bias-still.svg" data-motion-src="../../../../assets/concept-animations/ece-finite-sample-bias-motion.svg" data-still-src="../../../../assets/concept-animations/ece-finite-sample-bias-still.svg" alt="Five possible counts of correct predictions from zero to four, with binomial probabilities 1, 4, 6, 4, 1 over 16. Weighted absolute gaps sum to 0.1875 even though the population gap is zero." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/ece-finite-sample-bias-still.svg).

The blue bars give the exact binomial probability mass; the orange bars grow to the probability times the absolute gap. A zero empirical gap occurs with probability 6/16, but the expected empirical error is positive. These bars enumerate possible samples rather than showing a training process or measured model results. This illustrates the upward sampling bias at perfect calibration for this fixed bin; it is not a universal bias correction for arbitrary binning.

*Both original animations and still previews: CC BY-SA 4.0.* All values are schematic analytic examples, not model measurements. On MkDocs use Play/Pause (Tab, then Enter); focus the figure and use arrow keys to scroll on narrow screens.

### Non-top classes can be miscalibrated

Ten constructed three-class forecasts all output (0.6, 0.3, 0.1) for A, B and C. The observed counts are (6, 1, 3). Every top-label prediction is A, so the pooled and predicted-class-conditioned top-label gaps are both zero. But the one-versus-rest event frequencies for B and C differ from their forecast probabilities by 0.2 each. If classwise ECE gives each class equal weight and bins all probabilities for that class, each class has only one occupied bin here: the mean of the three absolute gaps is (0 + 0.2 + 0.2)/3 = 2/15.

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Non-top class calibration">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-non-top-classwise-still.svg" data-motion-src="../../../../assets/concept-animations/ece-non-top-classwise-motion.svg" data-still-src="../../../../assets/concept-animations/ece-non-top-classwise-still.svg" alt="Three forecast bars 0.6, 0.3, 0.1 are compared with frequencies 0.6, 0.1, 0.3. Top-label ECE is zero but equally weighted classwise ECE is about 0.133." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/ece-non-top-classwise-still.svg).

The frequency bars grow on the same scale as the forecasts before the absolute gaps appear. This extends the predicted-class conditioning example: even conditioning on A cannot detect errors in the other two probabilities. See Nixon et al. (2019) in References for classwise metrics; different class weighting or probability thresholds define different estimators.

### Calibration is not discrimination

Consider the same eight constructed binary outcomes: five positive and three negative. A constant predictor gives every case positive-class probability 5/8 = 0.625. A second predictor assigns 0.75 to four cases (three positives) and 0.50 to the other four (two positives). Both have zero empirical top-label ECE, with fixed positive-class tie-breaking at 0.5, whether the two confidence groups are kept separate or combined. Their ranking ability is different. Among the 5 × 3 = 15 positive-negative pairs, the constant predictor ties all pairs; the second predictor ranks six pairs correctly, ties seven and reverses two. With half credit for ties, ROC-AUC is 0.5 versus (6 + 7/2)/15 = 19/30.

<div class="reviewed-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="group" aria-label="Calibration versus discrimination">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/ece-calibration-discrimination-still.svg" data-motion-src="../../../../assets/concept-animations/ece-calibration-discrimination-motion.svg" data-still-src="../../../../assets/concept-animations/ece-calibration-discrimination-still.svg" alt="The same five positive and three negative outcomes are scored by a constant predictor or two calibrated groups. ROC-AUC is 0.500 and 0.633 while both empirical ECE values are zero." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/ece-calibration-discrimination-still.svg).

The signs encode the true binary outcomes, not predictions. The right panel reveals the same outcomes in two forecast groups; the AUC bars then accumulate strict wins (teal) and half-weighted ties (blue), divided by all 15 pairs. This is a constructed evaluation, not a procedure for fitting predictions from test labels. See the existing calibration and refinement discussion in References (DeGroot and Fienberg, 1983). A low ECE alone does not establish discrimination; report ranking and proper scoring metrics as appropriate.

*Both additional original animations and still previews: CC BY-SA 4.0.* All numbers are schematic, not model measurements. On MkDocs use Play/Pause (Tab, then Enter); focus the figure and use arrow keys to scroll on narrow screens.

## Variants

- **Maximum calibration error** takes the largest bin gap instead of the weighted average, which emphasises the worst bin.
- **Adaptive binning** chooses bins with equal numbers of predictions, which reduces the variance in sparse bins (Nixon et al., 2019).
- **Class-wise ECE** computes the gap for each class separately, which catches miscalibration on rare classes (Nixon et al., 2019).

## Results and limits

- ECE is easy to compute and to explain, and it directly measures the gap that calibration aims to remove.
- Its value depends on the number and placement of bins, so comparisons across papers need the same binning. Naeini et al. (2015) address the same binning problem with a Bayesian treatment of the bins.
- It is biased in small samples, and bins with few predictions are noisy.
- It does not measure sharpness or discrimination. A model that always predicts the base rate can have low ECE and be useless. The Brier score, which combines calibration and refinement, avoids this (Brier, 1950; DeGroot & Fienberg, 1983).

## Applications

- **Comparing calibration methods**: ECE before and after [temperature scaling](temperature-scaling.md) on image classifiers (Guo et al., 2017).
- **Monitoring deployed models**: tracking calibration over time, as the input distribution changes.
- **Reporting**: a single number for model cards and papers, to be read with the reliability diagram.

## Open questions

- A binning-free measure of calibration that is stable and unbiased in small samples remains a research question.
- ECE is defined for classification. Extending a comparable measure to structured prediction and generative models is unsettled.

## References

### Seminal papers

- Guo, C., Pleiss, G., Sun, Y. & Weinberger, K. Q. (2017). On calibration of modern neural networks. In *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70. https://proceedings.mlr.press/v70/guo17a.html — Uses ECE with reliability diagrams to show miscalibration of modern networks.
- DeGroot, M. H. & Fienberg, S. E. (1983). The comparison and evaluation of forecasters. *The Statistician* 32(1/2), 12–22. https://doi.org/10.2307/2987588 — Defines calibration and the decomposition of forecast scores into calibration and refinement.
- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review* 78(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2 — Introduces the Brier score, an alternative measure that does not rely on binning.
- Naeini, M. P., Cooper, G. F. & Hauskrecht, M. (2015). Obtaining well calibrated probabilities using Bayesian binning. In *Proceedings of the 29th AAAI Conference on Artificial Intelligence*. https://doi.org/10.1609/aaai.v29i1.9602 — Introduces Bayesian binning for calibrated probability estimates and discusses binning error.
- Niculescu-Mizil, A. & Caruana, R. (2005). Predicting good probabilities with supervised learning. In *Proceedings of the 22nd International Conference on Machine Learning*, 625–632. https://doi.org/10.1145/1102351.1102430 — Evaluates classifiers' probabilities using calibration measures.

### Surveys and textbooks

- Nixon, J., Dusenberry, M. W., Jerfel, G. & Nguyen, T. (2019). Measuring calibration in deep learning. arXiv:1904.01685. https://arxiv.org/abs/1904.01685 — Proposes adaptive binning and class-wise calibration error variants of ECE.
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Repository for Murphy's textbook series; covers calibration and proper scoring rules.
- Angelopoulos, A. N. & Bates, S. (2023). Conformal prediction: a gentle introduction. *Foundations and Trends in Machine Learning* 16(4), 494–591. https://doi.org/10.1561/2200000101 — Places calibration measures alongside coverage-based uncertainty methods.
