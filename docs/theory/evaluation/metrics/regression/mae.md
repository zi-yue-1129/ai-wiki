---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - regression
---

# Mean Absolute Error

Mean absolute error (MAE) is the average of the absolute differences between predictions and true values. It is in the same units as the target and treats every unit of error the same, whatever its size.

## Definition

$$\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |\hat{y}_i - y_i|$$

A perfect model scores 0. The value is a typical size of error, so an MAE of 2 means predictions are off by 2 units on average.

## Animated explanation: linear versus squared error response

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="MAE versus RMSE animation; focus this image and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/outlier-mae-rmse-still.svg" data-motion-src="../../../../assets/concept-animations/outlier-mae-rmse-motion.svg" data-still-src="../../../../assets/concept-animations/outlier-mae-rmse-still.svg" alt="Five residual bars: four stay at one, while the fifth rises from one to six. The MAE score grows more slowly than RMSE.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows the informative static end state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full SVG animation](../../../../assets/concept-animations/outlier-mae-rmse-motion.svg).

In this **schematic** five-case example, four absolute residuals remain at 1 while the fifth changes continuously from 1 to 6 and back. MAE rises linearly, from $1$ to $(4+6)/5=2$, whereas RMSE rises from $1$ to $\sqrt{(4+6^2)/5}=\sqrt 8\approx2.83$. The labels at the right of the bars show **peak** scores, not continuously measured values. This is calculated from artificial residuals, not fitted-model performance.

### Interactive lab: outlier sensitivity

<div data-regression-lab="outlier" data-lang="en"></div>

Move the fifth absolute residual $d$ between 1 and 6, or use **Previous / Next**, **Play / Pause**, **Reset**, and the speed selector. The plotted MAE and RMSE are recomputed at every position; the gap opens because the squared contribution of $d$ grows faster than its linear contribution. The sliders and buttons are keyboard-operable; the 680 px diagram can scroll inside its frame on narrow screens. Automatic playback is disabled when reduced motion is preferred. **The values are synthetic illustrations, not model measurements.** The earlier static SVG remains readable in GitHub Markdown, where this interactive experiment does not execute.

The live **Σe²** strip reveals the RMSE numerator before dividing by five and taking the square root: blue represents the four fixed squared residuals (total 4), and orange represents the changing $d^2$. Its shared zero-to-40 scale grows from a total of 5 at $d=1$ to 40 at $d=6$; this is a sum of squares, **not** the RMSE value.

## Animated explanation: median versus mean

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Teaching animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mae-median-mean-still.svg" data-motion-src="../../../../assets/concept-animations/mae-median-mean-motion.svg" data-still-src="../../../../assets/concept-animations/mae-median-mean-still.svg" alt="Five targets 1, 2, 3, 4, 15; a constant forecast moves from 3 to 5, increasing MAE and decreasing RMSE.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows the static end state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full animation](../../../../assets/concept-animations/mae-median-mean-motion.svg) · [Static preview](../../../../assets/concept-animations/mae-median-mean-still.svg).

For five **schematic** targets (1, 2, 3, 4, 15), the median is 3 and the mean is 5. Move one common prediction from 3 to 5 and back. The MAE rises from 16/5 = 3.2 to 20/5 = 4, while the squared-error sum falls from 150 to 130, so RMSE falls from sqrt(30) to sqrt(26). Both metric bars share a 0–6 scale; the printed numbers are endpoint comparisons, not live readouts. The median minimises absolute loss because moving the prediction changes its absolute distance to the observations on either side; the mean minimises squared loss by the zero-sum signed residual condition. These are constant predictors on constructed targets, not a training trajectory or measured model performance. For conditional point prediction, the corresponding population optima are a conditional median and conditional mean when the relevant expectations exist.

## Animated explanation: same absolute error, different relative error

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Teaching animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mae-mape-denominator-still.svg" data-motion-src="../../../../assets/concept-animations/mae-mape-denominator-motion.svg" data-still-src="../../../../assets/concept-animations/mae-mape-denominator-still.svg" alt="Two forecasts exceed their positive targets by one; the second target shrinks from eight to two, keeping MAE fixed while increasing MAPE.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows the static end state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full animation](../../../../assets/concept-animations/mae-mape-denominator-motion.svg) · [Static preview](../../../../assets/concept-animations/mae-mape-denominator-still.svg).

Take two **schematic** positive targets $(8,s)$ and predictions $(9,s+1)$, with $s$ decreasing from 8 to 2 and back. Both signed residuals are +1, so MAE stays at 1. Mean absolute percentage error (MAPE) is $50(1/8+1/s)\%$, increasing from 12.5% to 31.25%. In the stacked bar, each segment is its contribution to the average in percentage points: case 1 remains at 6.25, case 2 grows from 6.25 to 25. The printed numbers are endpoint comparisons, not live readings. Dividing by the absolute target is equivalent to weighting absolute errors by inverse target magnitude before averaging; small targets receive more influence. At a zero target the mathematical expression is undefined, so the animation stops short of zero. This is a comparison of constructed datasets, not measured model performance.

## Animated explanation: a whole interval of MAE minimizers

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Teaching animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mae-median-interval-still.svg" data-motion-src="../../../../assets/concept-animations/mae-median-interval-motion.svg" data-still-src="../../../../assets/concept-animations/mae-median-interval-still.svg" alt="Four targets 1, 3, 5, 9; the forecast sweeps from 2 to 6 and the MAE curve is flat between 3 and 5.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows the static end state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full animation](../../../../assets/concept-animations/mae-median-interval-motion.svg) · [Static preview](../../../../assets/concept-animations/mae-median-interval-still.svg).

For four **schematic** targets (1, 3, 5, 9), sweep a common forecast from 2 to 6 and back. For any forecast c in [3, 5], two targets lie on either side (allowing equality at the endpoints), so the sum of absolute distances is 10 and MAE is 2.5. Outside that interval the loss is larger: at c = 2 or 6 it is 3. The shaded band marks the entire minimizer interval, not an uncertainty interval. In general, with an even number of equally weighted observations, every point between the two middle order statistics minimizes absolute loss; their arithmetic average is only one choice. The curve shows the swept domain, not the entire real line. These are constructed targets, not measured model performance.

## Animated explanation: weights can move the absolute-loss optimum

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Teaching animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mae-weighted-median-still.svg" data-motion-src="../../../../assets/concept-animations/mae-weighted-median-motion.svg" data-still-src="../../../../assets/concept-animations/mae-weighted-median-still.svg" alt="The cumulative normalized weights at targets 1, 4, and 7 change as the final weight grows; the 50 percent crossing moves from 4 to 7.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub shows a representative static state; on MkDocs select Play/Pause. Focus the figure and scroll horizontally on narrow screens.* [Full animation](../../../../assets/concept-animations/mae-weighted-median-motion.svg) · [Static preview](../../../../assets/concept-animations/mae-weighted-median-still.svg).

Take the **schematic** targets $(1,4,7)$ with positive weights $(1,1,w)$, and minimize the weighted absolute loss:

$$L(c)=\frac{\sum_{i=1}^3 w_i|y_i-c|}{2+w}$$

The green staircase is the normalized cumulative weight (not the loss curve); the orange dashed line marks 50%. As $w$ moves from 1 to 4 and back, the cumulative levels immediately after 1 and 4 are $1/(2+w)$ and $2/(2+w)$. A minimizer has no more than half the total weight strictly below it or strictly above it: moving the forecast slightly left or right cannot decrease the weighted loss. For $1\le w<2$ the unique optimum is 4; at $w=2$ every value in $[4,7]$ is optimal; for $w>2$ the unique optimum is 7. The first location reaching 50% selects the lower weighted median, not necessarily the only minimizer. The footer gives endpoint comparisons; intermediate heights are interpolated between analytic samples. These constructed weights illustrate the objective rather than measured model performance.

## Interpretation

Because MAE grows linearly with each error, each error contributes in proportion to its magnitude, although sufficiently large errors can still dominate the score. The optimal constant forecast is a median of the targets, so a model trained to minimise MAE predicts something close to the conditional median rather than the mean. Willmott and Matsuura (2005) argue that this makes MAE the more natural measure of average model performance.

## When to use it

Use MAE when the error costs grow in proportion to the size of the error, and when results should be reported in the units of the target. It is also a sensible default when outliers in the target are real but should not dominate the score.

## Worked example

Take true values $(3, -0.5, 2, 7)$ and predictions $(2.5, 0, 2, 8)$. The absolute errors are $0.5, 0.5, 0, 1$, so MAE is their mean, $0.5$. The largest error, 1, contributes as much as the two 0.5 errors together.

## Properties and variants

- **Minimiser.** The constant that minimises mean absolute error is the median of the targets, while the constant that minimises squared error is the mean. MAE therefore summarises a typical error rather than the mean error.
- **Units and robustness.** MAE is in the units of the target and grows linearly with error size, so a single outlier has less influence than under squared loss, but its effect on MAE is not bounded.
- **Relative variant.** MAPE divides each error by the true value: $\frac{100\%}{n}\sum |y - \hat y| / |y|$. It is undefined when a target is zero, and it is asymmetric: an under-prediction can cost at most 100%, while an over-prediction has no upper limit.
- **Limit.** MAE depends on scale, so targets measured in different units can only be compared after normalisation.

## Pitfalls

- **Scale.** MAE cannot be compared across targets with different units. Normalise the target, or report a relative metric such as [R²](r-squared.md) for cross-task comparison.
- **Zero targets.** Relative errors built on MAE need care when true values are near zero; the absolute form avoids this but does not show proportional error.

## Related metrics

[RMSE](rmse.md) is the squared-error counterpart and penalises large errors more. The family overview is [Regression Metrics](index.md).

## References

### Articles and documentation

- Willmott, C. J. & Matsuura, K. (2005). Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. *Climate Research* 30, 79–82. https://www.int-res.com/abstracts/cr/v30/n1/p79-82/ — Argues for MAE as a measure of average model error.
- scikit-learn contributors. *mean_absolute_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_absolute_error.html — API reference for the regression loss, with a worked example.

### Additional sources

- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — Overview of the scorers for classification, regression and ranking, and when each is appropriate.
- scikit-learn contributors. *mean_squared_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_squared_error.html — API reference for mean squared error, the squared form of RMSE, with a worked example.
- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — Textbook with a free online draft on probabilistic machine learning.
