---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - regression
---

# Root Mean Squared Error

Root mean squared error (RMSE) is the square root of the average squared difference between predictions and true values. It is in the same units as the target, like [MAE](mae.md), but it penalises large errors more heavily.

## Definition

$$\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (\hat{y}_i - y_i)^2}$$

A perfect model scores 0. Taking the square root returns the value to the units of the target.

## Animated explanation: why RMSE reacts strongly to outliers

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="RMSE versus MAE animation; focus this image and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/outlier-mae-rmse-still.svg" data-motion-src="../../../../assets/concept-animations/outlier-mae-rmse-motion.svg" data-still-src="../../../../assets/concept-animations/outlier-mae-rmse-still.svg" alt="Four residuals remain at one; a fifth increases to six and returns, making RMSE grow more sharply than MAE.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows the static high-error state; MkDocs provides Play/Pause. The figure scrolls horizontally with keyboard focus on small screens.* [Full SVG animation](../../../../assets/concept-animations/outlier-mae-rmse-motion.svg).

With five **illustrative** absolute errors $(1,1,1,1,d)$, varying $d$ from 1 to 6 changes $\mathrm{MAE}=(4+d)/5$ but $\mathrm{RMSE}=\sqrt{(4+d^2)/5}$. At $d=6$, MAE is $2$ while RMSE is $\sqrt 8\approx2.83$. The right-hand numbers in the animation are peak values, not live readouts; no regression model was trained.

### Interactive lab: outlier sensitivity

<div data-regression-lab="outlier" data-lang="en"></div>

Move the fifth absolute residual $d$ between 1 and 6, or use **Previous / Next**, **Play / Pause**, **Reset**, and the speed selector. The plotted MAE and RMSE are recomputed at every position; the gap opens because the squared contribution of $d$ grows faster than its linear contribution. The sliders and buttons are keyboard-operable; the 680 px diagram can scroll inside its frame on narrow screens. Automatic playback is disabled when reduced motion is preferred. **The values are synthetic illustrations, not model measurements.** The earlier static SVG remains readable in GitHub Markdown, where this interactive experiment does not execute.

The live **Σe²** strip reveals the RMSE numerator before dividing by five and taking the square root: blue represents the four fixed squared residuals (total 4), and orange represents the changing $d^2$. Its shared zero-to-40 scale grows from a total of 5 at $d=1$ to 40 at $d=6$; this is a sum of squares, **not** the RMSE value.

## Animated explanation: pooling errors across folds

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Teaching animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/rmse-fold-pooling-still.svg" data-motion-src="../../../../assets/concept-animations/rmse-fold-pooling-motion.svg" data-still-src="../../../../assets/concept-animations/rmse-fold-pooling-still.svg" alt="Two folds contain two and eight observations. Fold A squared errors grow, fold B stays fixed, and pooled RMSE differs from the arithmetic mean of fold RMSEs.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows the static end state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full animation](../../../../assets/concept-animations/rmse-fold-pooling-motion.svg) · [Static preview](../../../../assets/concept-animations/rmse-fold-pooling-still.svg).

Consider two disjoint folds with 2 and 8 observations, using **schematic** absolute residuals of $d$ in the first fold and 1 in the second. The animation moves $d$ from 1 to 4 and back. The top bars show sums of squared errors (SSE), not RMSE. To obtain one RMSE over all ten held-out predictions, add the SSEs, divide by the total number of observations, and then take the square root: $\mathrm{RMSE}_{\mathrm{pool}}=\sqrt{(2d^2+8)/10}$. The equal-fold mean is $(d+1)/2$ instead. At $d=4$ these are 2 and 2.5 respectively; the size-weighted arithmetic mean of fold RMSEs is 1.6, also different. In general $\mathrm{RMSE}_{\mathrm{pool}}=\sqrt{\sum_j n_j\mathrm{RMSE}_j^2/\sum_j n_j}$ for disjoint nonempty folds with unweighted observations. A fold average is a valid separate estimand when each fold is the unit of interest; do not label it pooled per-observation RMSE. The numbers are constructed, not measured model results.

## Animated explanation: same RMSE, different residual structure

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Teaching animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/rmse-mean-error-decomposition-still.svg" data-motion-src="../../../../assets/concept-animations/rmse-mean-error-decomposition-motion.svg" data-still-src="../../../../assets/concept-animations/rmse-mean-error-decomposition-still.svg" alt="Two signed residuals change from minus two and plus two to both plus two. Centered variance decreases and squared mean error increases, keeping RMSE two.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows the static end state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full animation](../../../../assets/concept-animations/rmse-mean-error-decomposition-motion.svg) · [Static preview](../../../../assets/concept-animations/rmse-mean-error-decomposition-still.svg).

For signed residuals $e_i=\hat y_i-y_i$, write their empirical mean as $\bar e$ and their centered variance with denominator $n$ as $v_e$. Expanding the square gives $\mathrm{MSE}=v_e+\bar e^2$ (not the sample variance with denominator $n-1$). In the **schematic** animation the residuals follow $(b-a,b+a)$ with $b=4t/(1+t^2)$ and $a=2(1-t^2)/(1+t^2)$ for $0\le t\le1$ and then return. The orange dashed markers show the mean residual $b$. Since $a^2+b^2=4$, MSE stays 4 and RMSE stays 2: the blue centered variance falls from 4 to 0, while orange squared mean error rises from 0 to 4. The endpoints are $(-2,2)$ and $(2,2)$: the former has no mean error, the latter has only a systematic offset. The non-linear tracks are interpolated between analytic samples. RMSE alone cannot distinguish the two; report signed mean error and inspect the residual distribution as well. This is a finite-dataset identity, not the bias–variance decomposition over repeated model training and not a model measurement.

## Animated explanation: shared RMSE denominator couples residual gradients

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Teaching animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/rmse-gradient-coupling-still.svg" data-motion-src="../../../../assets/concept-animations/rmse-gradient-coupling-motion.svg" data-still-src="../../../../assets/concept-animations/rmse-gradient-coupling-still.svg" alt="The first positive residual stays at one while the second grows to four; the first RMSE derivative shrinks and the second grows.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows the static end state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full animation](../../../../assets/concept-animations/rmse-gradient-coupling-motion.svg) · [Static preview](../../../../assets/concept-animations/rmse-gradient-coupling-still.svg).

Let R denote the RMSE of n scalar residuals e_i (prediction minus target). For R > 0, the derivative with respect to a prediction is e_i/(nR), whereas the MSE derivative is 2e_i/n. In this **schematic** two-case example the residuals are (1,d), and d moves from 1 to 4 and back. R = sqrt((1+d²)/2); the first RMSE derivative falls from 0.5 to 1/sqrt(34) ≈ 0.1715 even though its own residual is fixed, while the second rises from 0.5 to 4/sqrt(34) ≈ 0.6860. Both gradient bars use the same fixed scale. The corresponding first MSE derivative is always 1. The common denominator therefore couples the per-prediction derivatives within the batch; changing batch composition can change their magnitudes. At an all-zero residual vector the RMSE norm is not differentiable; implementations may use an explicit convention or smoothing. The animation uses analytic samples with linear interpolation, not a training trajectory or measured model performance.

## Animated explanation: smoothing the RMSE gradient near zero

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Teaching animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/rmse-smoothed-cusp-still.svg" data-motion-src="../../../../assets/concept-animations/rmse-smoothed-cusp-motion.svg" data-still-src="../../../../assets/concept-animations/rmse-smoothed-cusp-still.svg" alt="A dashed sign derivative has open endpoints at zero while a smooth gradient marker sweeps continuously across zero for epsilon 0.5 and one residual.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows a representative static state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full animation](../../../../assets/concept-animations/rmse-smoothed-cusp-motion.svg) · [Static preview](../../../../assets/concept-animations/rmse-smoothed-cusp-still.svg).

With one **schematic** signed residual $e=\hat y-y$, RMSE is $|e|$, differentiable for $e\ne0$ with derivative $\operatorname{sign}(e)$ but not differentiable at zero. The dashed blue branches and open circles represent the one-sided limits, not two derivatives at zero. For optimization, one possible smooth surrogate is $R_\epsilon(e)=\sqrt{e^2+\epsilon^2}-\epsilon$ with $\epsilon>0$; the subtraction gives zero loss at zero without changing its derivative $e/\sqrt{e^2+\epsilon^2}$. With $\epsilon=0.5$, the orange marker moves from $e=-2$ to $e=2$ and back along the green gradient, passing continuously through zero. For a batch, the analogous surrogate is $\sqrt{\mathrm{MSE}+\epsilon^2}-\epsilon$ and the derivative with respect to each prediction is $e_i/(n\sqrt{\mathrm{MSE}+\epsilon^2})$. The original RMSE is nondifferentiable only at the all-zero residual vector, not whenever an individual residual is zero. Smoothing changes the objective and suppresses small-residual gradients; it is not the standard reported RMSE. The figure plots gradients rather than loss values, with analytic samples interpolated between frames. No model was trained.

## Interpretation

Squaring makes a single error of size 10 count as much as a hundred errors of size 1. RMSE is therefore sensitive to outliers and rare large errors. It is the quantity that a least-squares fit minimises, which is why it is common in regression training and in forecasting. Willmott and Matsuura (2005) note that RMSE mixes the average error with its variability, so a large RMSE does not by itself indicate large average error.

## When to use it

Use RMSE when large errors are disproportionately costly, or when the target is assumed to have roughly Gaussian errors. Report it with MAE when the two disagree, because the gap between them shows how much a few large errors drive the score.

## Worked example

For true values $(3, -0.5, 2, 7)$ and predictions $(2.5, 0, 2, 8)$, the squared errors are $0.25, 0.25, 0, 1$. Their mean is $0.375$, and the square root gives RMSE $\approx 0.61$. RMSE is larger than the MAE of 0.5 because squaring gives the single error of 1 more weight.

## Properties and variants

- **Minimiser.** The constant that minimises RMSE, or equivalently MSE, is the mean of the targets.
- **Relation to MAE.** On the same errors, RMSE is never smaller than MAE, and the two are equal only when all absolute errors are the same.
- **Variants.** Normalised RMSE divides by the range or the mean of the targets so that results can be compared across datasets. MSE is the same quantity without the square root. It is smooth everywhere, which is why it is common as a training loss.
- **Limit.** A few large errors can dominate the value, so RMSE can look poor even when the typical error is small.

## Pitfalls

- **Outliers.** A few extreme errors can dominate RMSE. Check the error distribution, not only the summary.
- **Comparison with MAE.** RMSE is always at least as large as MAE on the same data, so the two cannot be compared as if they were the same quantity.

## Related metrics

[MAE](mae.md) is the linear counterpart. [R²](r-squared.md) rescales the error against a baseline. The family overview is [Regression Metrics](index.md).

## References

### Articles and documentation

- Willmott, C. J. & Matsuura, K. (2005). Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. *Climate Research* 30, 79–82. https://www.int-res.com/abstracts/cr/v30/n1/p79-82/ — Discusses how RMSE mixes average error with variability in the errors.
- scikit-learn contributors. *root_mean_squared_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.root_mean_squared_error.html — API reference for the root mean squared error, with its parameters and worked examples.

### Additional sources

- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — Overview of the scorers for classification, regression and ranking, and when each is appropriate.
- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — Textbook with a free online draft on probabilistic machine learning.
- scikit-learn contributors. *mean_squared_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_squared_error.html — API reference for mean squared error, the squared form of RMSE, with a worked example.
