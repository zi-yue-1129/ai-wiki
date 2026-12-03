---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - regression
---

# R² (Coefficient of Determination)

$R^2$ compares a model's squared error with the error of a baseline that always predicts the mean of the true values. It reads as the share of variance the model explains, and it is unitless, so it can be compared across targets with different scales.

## Definition

$$R^2 = 1 - \frac{\sum_{i}(y_i - \hat{y}_i)^2}{\sum_{i}(y_i - \bar{y})^2}$$

where $\bar{y}$ is the mean of the true values. A perfect model scores 1.0. A model that always predicts $\bar{y}$ scores 0.0, and a model worse than that scores below zero. scikit-learn's documentation gives the example of predictions that are the reverse of the truth, which score −3.0 (see References).

## Animated explanation: beating the mean baseline

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="R squared prediction and mean-baseline animation; focus and scroll horizontally if needed">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/r2-mean-baseline-still.svg" data-motion-src="../../../../assets/concept-animations/r2-mean-baseline-motion.svg" data-still-src="../../../../assets/concept-animations/r2-mean-baseline-still.svg" alt="Four fixed targets and moving predictions; residual sum of squares crosses the mean-baseline sum of squares, driving R squared below zero.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0. GitHub displays the static worse-than-baseline case. MkDocs provides Play/Pause and keyboard-focusable horizontal scrolling.* [Full SVG animation](../../../../assets/concept-animations/r2-mean-baseline-motion.svg).

For **schematic** targets $y=(1,2,3,4)$, the fixed mean is $\bar y=2.5$ and $\mathrm{TSS}=5$. Predictions $\hat y_i=y_i+k(\bar y-y_i)$ move from mean-only ($k=1$, $R^2=0$) to perfect ($k=0$, $R^2=1$), then to worse-than-mean ($k=1.5$, $\mathrm{RSS}=11.25$ and $R^2=-1.25$), before returning. Thus $\mathrm{RSS}=5k^2$ and $R^2=1-k^2$. The horizontal score indicator follows that equation. The demonstration is not a training trajectory or a measured benchmark.

### Interactive lab: crossing the mean baseline

<div data-regression-lab="r2" data-lang="en"></div>

Adjust $k$ between 0 and 1.5 to recompute all four predictions, the residual sum of squares, and $R^2=1-k^2$. At $k=0$ the predictions match the targets; at $k=1$ they match the mean-only baseline ($R^2=0$); at $k=1.5$ the score reaches $-1.25$. The blue circles represent fixed targets, orange circles represent changing predictions, and the dashed line is the target mean. Playback, stepping, resetting, speed selection, native keyboard input and reduced-motion fallback are supported. **This is a deterministic teaching example, not a model-training trajectory.** The static figure above remains available in GitHub.

Below the changing predictions, **TSS** and **RSS** bars use the same fixed scale, and the vertical dashed reference marks TSS = 5. At $k=1$, the bars are equal ($\mathrm{RSS}=\mathrm{TSS}$, so $R^2=0$); for $k>1$, RSS extends past TSS and $R^2$ becomes negative. These bars represent sums of squares, not an empirical score trace.

## Perfect correlation does not guarantee a good R²

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Keyboard-scrollable coefficient of determination animation">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-correlation-offset-still.svg" data-still-src="../../../../assets/concept-animations/r2-correlation-offset-still.svg" data-motion-src="../../../../assets/concept-animations/r2-correlation-offset-motion.svg" alt="Four fixed targets from zero to three; all predictions move up by a common offset of 1.5. Pearson correlation stays one, RSS rises from zero to nine and R squared drops from one to minus 0.8." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. MkDocs provides Play/Pause and a reduced-motion still; on narrow screens focus the figure to scroll horizontally with the arrow keys.* [GitHub static preview](../../../../assets/concept-animations/r2-correlation-offset-still.svg) · [Full SVG animation](../../../../assets/concept-animations/r2-correlation-offset-motion.svg).

In this constructed example, targets are (0, 1, 2, 3), and each prediction equals its target plus the same offset c. The blue points lie on the identity line; the orange points initially coincide with them, then move vertically. Their connecting segments show residuals. For 0 ≤ c ≤ 1.5, TSS = 5, RSS = 4c², and R² = 1 − 4c²/5. Pearson correlation between targets and predictions remains 1 because adding a constant does not change correlation. At c = 1.5, RSS = 9 and R² = −0.8. The horizontal gauge moves while correlation stays fixed.

Squaring the correlation is not generally equivalent to the coefficient of determination for arbitrary predictions. The equality for an ordinary least-squares fit with an intercept on its training data does not extend to every predictor or held-out sample. These numbers are illustrative, not measured model performance. The nonlinear tracks use sampled analytic values with linear interpolation.

## Equal RMSE with different target spread

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Keyboard-scrollable coefficient of determination animation">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-target-spread-still.svg" data-still-src="../../../../assets/concept-animations/r2-target-spread-still.svg" data-motion-src="../../../../assets/concept-animations/r2-target-spread-motion.svg" alt="Two targets move from minus one and plus one to minus two and plus two; their predictions stay one unit above them. RSS stays two, TSS grows from two to eight, and R squared rises from zero to 0.75 while RMSE stays one." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. MkDocs provides Play/Pause and a reduced-motion still; on narrow screens focus the figure to scroll horizontally with the arrow keys.* [GitHub static preview](../../../../assets/concept-animations/r2-target-spread-still.svg) · [Full SVG animation](../../../../assets/concept-animations/r2-target-spread-motion.svg).

Compare constructed evaluation sets with targets (−s, s) and predictions (−s + 1, s + 1), where s moves from 1 to 2. Each residual has magnitude 1, so MAE = RMSE = 1 and RSS = 2 at every position. The mean stays zero and TSS = 2s². Therefore R² = 1 − 1/s²: it moves from 0 to 0.75 as the targets spread apart. The dashed ticks mark the starting target values; the blue TSS bar grows while the orange RSS bar stays fixed on the same scale.

The score improves only in relation to a changing mean baseline, not because absolute errors shrink. This is a comparison across constructed target sets, not a model-training trajectory or a guarantee under real distribution shift. The nonlinear tracks interpolate analytic samples.

## Multioutput R²: uniform and variance-weighted aggregation

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Keyboard-scrollable coefficient of determination animation">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-multioutput-weighting-still.svg" data-still-src="../../../../assets/concept-animations/r2-multioutput-weighting-still.svg" data-motion-src="../../../../assets/concept-animations/r2-multioutput-weighting-motion.svg" alt="Output A has R squared zero; output B has R squared 0.75. Rescaling output B increases its TSS and RSS while its own score remains fixed. The variance-weighted aggregate moves from 0.375 to 0.675; the uniform aggregate remains 0.375." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. MkDocs provides Play/Pause and a reduced-motion still; on narrow screens focus the figure to scroll horizontally with the arrow keys.* [GitHub static preview](../../../../assets/concept-animations/r2-multioutput-weighting-still.svg) · [Full SVG animation](../../../../assets/concept-animations/r2-multioutput-weighting-motion.svg).

Consider two outputs measured on the same two observations. Both initially have targets (−1, 1); predictions for A are (0, 0) and for B are (−0.5, 0.5). The individual scores are 0 and 0.75. Multiply both targets and predictions of B by the same positive factor s, moving from 1 to 3. A retains TSS = RSS = 2; B has TSS = 2s² and RSS = 0.5s². Each output's own R² is invariant. The three left bars use the same sum-of-squares scale.

The uniform average remains 0.375. With equal sample counts and no sample weights, weighting scores by target variance is equivalent to weighting by TSS. The variance-weighted score is 0.75s²/(1+s²), increasing from 0.375 to 0.675. This is why scikit-learn exposes raw per-output scores, uniform averaging and variance-weighted averaging as different options (see the existing r2_score reference). Changing the units of one output can change the weighted aggregate even though none of the per-output scores changes. Report the aggregation convention and check individual outputs; different physical units may make variance weighting inappropriate.

## Pooled R² versus within-group prediction

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Keyboard-scrollable coefficient of determination animation">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-pooled-group-separation-still.svg" data-still-src="../../../../assets/concept-animations/r2-pooled-group-separation-still.svg" data-motion-src="../../../../assets/concept-animations/r2-pooled-group-separation-motion.svg" alt="Two groups of two targets move apart around their group means. Each prediction is its group mean, keeping absolute residuals at one. Within-group R squared stays zero; pooled R squared rises to 0.8 as between-group TSS grows." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. MkDocs provides Play/Pause and a reduced-motion still; on narrow screens focus the figure to scroll horizontally with the arrow keys.* [GitHub static preview](../../../../assets/concept-animations/r2-pooled-group-separation-still.svg) · [Full SVG animation](../../../../assets/concept-animations/r2-pooled-group-separation-motion.svg).

In a constructed data set, group A has targets (−d−1, −d+1) and group B has targets (d−1, d+1). The predictions are the group constants −d and d, respectively. As d moves from 0 to 2, every absolute residual remains 1, hence RSS = 4. Within each group, TSS = 2 and R² = 0. The pooled target mean is zero.

Pooled TSS decomposes into the sum of within-group TSS (4) and between-group TSS (4d²). The stacked bar shows these two terms; the orange RSS bar stays fixed on the same scale. Pooled R² = 1 − 1/(1+d²), increasing from 0 to 0.8 even though there is no ability to distinguish the two observations within either group. The global score reflects useful between-group separation but can conceal weak within-group predictions. A group-level prediction used in practice must be available independently of held-out labels; the constants here are specified in advance as part of the toy data-generating construction, not estimated from test data.

Both examples are schematic analytic calculations, not measured model performance. The nonlinear animation tracks interpolate sampled analytic values.

## Adjusted R²: when does an added predictor help?

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Keyboard-scrollable coefficient of determination animation">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-adjusted-complexity-still.svg" data-still-src="../../../../assets/concept-animations/r2-adjusted-complexity-still.svg" data-motion-src="../../../../assets/concept-animations/r2-adjusted-complexity-motion.svg" alt="On twelve training observations the one-predictor RSS is 40; the two-predictor RSS falls from 40 to 32, crossing the equal adjusted R squared threshold at RSS 36." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. MkDocs provides Play/Pause and a reduced-motion still; on narrow screens focus the figure to scroll horizontally with the arrow keys.* [GitHub static preview](../../../../assets/concept-animations/r2-adjusted-complexity-still.svg) · [Full SVG animation](../../../../assets/concept-animations/r2-adjusted-complexity-motion.svg).

For full-rank ordinary least squares with an intercept, nonconstant targets and n > p + 1, the adjusted score is

R²_adj = 1 − (RSS/TSS) × (n − 1)/(n − p − 1),

where p excludes the intercept. This is the ratio of residual to total mean squares subtracted from one.[^adjusted-r2-df] Adding a column to a nested design cannot increase the optimal training RSS, but it also reduces the residual degrees of freedom.

The diagram compares a constructed sequence of candidate second predictors on the same n = 12 observations with TSS = 100. The one-predictor model has RSS = 40, R² = 0.60 and adjusted R² = 0.56. The two-predictor model has RSS moving from 40 to 32; its ordinary R² rises from 0.60 to 0.68, but its adjusted R² initially equals 0.5111, crosses 0.56 at RSS = 36 (ordinary R² = 0.64), and ends at 0.6089. The dotted line marks equality of adjusted scores. Each candidate design has two predictors; the number of predictors is not being interpolated. These are schematic fit summaries, not measured training trajectories. Adjusted R² is not a held-out generalization estimate.

[^adjusted-r2-df]: statsmodels contributors. *OLSResults.rsquared_adj*. https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLSResults.rsquared_adj.html — Defines adjusted R² using residual degrees of freedom and distinguishes intercept and no-intercept cases.

## Constant targets: denominator collapse

<div class="concept-motion-scroll" style="width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Keyboard-scrollable coefficient of determination animation">
<div style="width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" src="../../../../assets/concept-animations/r2-constant-target-boundary-still.svg" data-still-src="../../../../assets/concept-animations/r2-constant-target-boundary-still.svg" data-motion-src="../../../../assets/concept-animations/r2-constant-target-boundary-motion.svg" alt="Two targets converge to the same mean while predictions remain 0.5 above their respective targets. TSS falls from two to zero, RSS remains 0.5, and the finite score becomes undefined at zero." width="640" height="360">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. MkDocs provides Play/Pause and a reduced-motion still; on narrow screens focus the figure to scroll horizontally with the arrow keys.* [GitHub static preview](../../../../assets/concept-animations/r2-constant-target-boundary-still.svg) · [Full SVG animation](../../../../assets/concept-animations/r2-constant-target-boundary-motion.svg).

For constructed targets (−s, s), forecasts (−s + 0.5, s + 0.5), and s decreasing from 1 to 0, the mean remains zero, TSS = 2s², RSS = 0.5 and RMSE = 0.5. For s > 0, R² = 1 − 0.25/s²; it tends to negative infinity as s approaches zero. At s = 0 the targets coincide (as do the two forecasts separately), and division by zero does not define a finite coefficient. The animation moves the target and prediction markers and shrinks the denominator bar; its nonlinear bar interpolates sampled analytic values.

In scikit-learn's r2_score (see the existing API reference), constant targets give NaN for perfect predictions and negative infinity for imperfect predictions when force_finite=False. The default force_finite=True instead substitutes 1 and 0, respectively.[^r2-constant-policy] Those numbers are software conventions, not evidence that the baseline ratio was mathematically defined. Report the convention and check for constant target folds; use absolute error metrics when appropriate. All values are illustrative.

[^r2-constant-policy]: scikit-learn contributors. *r2_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html — Documents the constant-target cases and force_finite behavior.

## Interpretation

$R^2$ answers a different question from MAE or RMSE. Those tell how large the errors are; $R^2$ tells whether the model does better than the mean. A low $R^2$ with a small RMSE can happen when the target has little variance, so both should be read together.

## When to use it

Use $R^2$ to summarise how much of the target's variation a model explains, and to compare models on the same data. It is less useful for judging forecast accuracy in the units that matter to a user.

## Worked example

For true values $(3, -0.5, 2, 7)$ and predictions $(2.5, 0, 2, 8)$, the mean of the true values is $2.875$. The total sum of squares is $29.19$ and the residual sum of squares is $1.5$, so $R^2 = 1 - 1.5 / 29.19 \approx 0.949$. The model explains about 95% of the variance here, but the number does not say whether errors of 0.5 units are acceptable.

## Properties and variants

- **Decomposition.** $R^2 = 1 - \mathrm{SS}_{\mathrm{res}} / \mathrm{SS}_{\mathrm{tot}}$. For a least-squares fit with an intercept, evaluated on the training data, $R^2$ lies between 0 and 1 and equals the squared correlation between predictions and targets. In simple linear regression it equals the squared Pearson correlation between $x$ and $y$.
- **Out of sample.** On held-out data $R^2$ can be negative, because predictions can be worse than the test-set mean. The training value is not an out-of-sample score.
- **Adjusted and predictive variants.** Adjusted $R^2$ penalises the number of predictors. Predictive $R^2$ (often written $Q^2$) uses held-out predictions and is the one to report for prediction.
- **Limit.** A high $R^2$ does not reveal bias, and it does not show that the relationship is linear or that the model is correct.

## Pitfalls

- **Test-set variance.** $R^2$ depends on the variance of the test targets. A model can score well on one dataset and poorly on another with the same errors.
- **Non-linear and out-of-sample use.** On held-out data, $R^2$ can be negative. It is not bounded below by zero.
- **Not a fit guarantee.** A high $R^2$ does not show that the model is correct, only that its errors are small relative to the spread of the target.

## Related metrics

[MAE](mae.md) and [RMSE](rmse.md) give the error in the units of the target. The family overview is [Regression Metrics](index.md).

## References

### Articles and documentation

- scikit-learn contributors. *r2_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html — API reference that gives the definition, the best value of 1.0, the meaning of negative values, and a worked example.
- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — Overview of regression scorers and how they are used.

- statsmodels contributors. *OLSResults.rsquared_adj*. https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLSResults.rsquared_adj.html — Definition of adjusted R² in ordinary least squares, including residual degrees of freedom and intercept conventions.

### Additional sources

- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — Textbook with a free online draft on probabilistic machine learning.
- scikit-learn contributors. *mean_squared_error*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_squared_error.html — API reference for mean squared error, the squared form of RMSE, with a worked example.
- *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*, 2nd edition. https://hastie.su.domains/ElemStatLearn/ — Standard textbook on statistical learning and its evaluation.
