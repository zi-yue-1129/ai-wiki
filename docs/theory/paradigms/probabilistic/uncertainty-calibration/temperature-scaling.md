---
status: complete
last_reviewed: 2026-11-04
related:
  - theory/paradigms/probabilistic/uncertainty-calibration
tags:
  - calibration
  - neural networks
  - post-hoc calibration
aliases:
  - 溫度縮放
  - Temperature scaling
  - Platt scaling
---

# Temperature Scaling

Temperature scaling is a post-hoc calibration method that divides a neural network's logits by one learned scalar, the temperature, before the softmax. It leaves the predicted label unchanged and adjusts only how confident the probabilities are. Part of [Uncertainty quantification and calibration](index.md).

## Overview

Modern neural networks trained with cross-entropy loss are often overconfident on test data, even when they are accurate. Guo et al. (2017) found that the miscalibration grew with model size and depth, and that a single scalar fitted on held-out data corrected much of it. Temperature scaling is the simplest such fix, and it is hard to beat for its cost.

## Key concepts

- **Logits**: the unnormalised scores \(z\) that a network produces before the softmax.
- **Temperature**: a positive scalar \(T\). Values above one soften the distribution, and values below one sharpen it.
- **Negative log-likelihood (NLL)**: the loss minimised on the held-out set to fit \(T\).
- **Post-hoc**: applied after training, so the network's weights are not changed.

## How it works

The calibrated probabilities are

\[
\hat p_k = \frac{\exp(z_k/T)}{\sum_j \exp(z_j/T)}.
\]

The parameter \(T\) is chosen to minimise the NLL of the labels on a held-out validation set. Because dividing all logits by the same positive number leaves their order unchanged, the predicted class, and hence accuracy, does not change. Only the confidence changes. Guo et al. (2017) fit \(T\) by a simple one-dimensional optimisation and report that it reduces the expected calibration error of deep networks substantially on image benchmarks.


<div class="reviewed-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="Temperature scaling animation">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/temperature-softmax-still.svg" data-motion-src="../../../../assets/concept-animations/temperature-softmax-motion.svg" alt="Three illustrative logits A=3, B=1, C=0; the softmax bars change as temperature rises from 0.5 to 2 and falls again, while A remains the predicted class." width="640" height="360">
</div>
</div>

*Original animated teaching visual (CC BY-SA 4.0).* Fixed schematic logits (3, 1, 0) are converted to softmax probabilities as the temperature varies from 0.5 to 2 and back. The animation computes 41 exact softmax samples and interpolates between them for visual continuity; intermediate interpolated frames are not independent model calculations. The argmax remains A for all positive temperatures. **These are illustrative logits, not fitted calibration parameters or measured model outputs.** On the MkDocs site use Play/Pause; the [static GitHub preview](../../../../assets/concept-animations/temperature-softmax-still.svg) shows T=1. On narrow screens, scroll the figure horizontally. See Guo et al. (2017) in References.

### Fitting the temperature: a convex objective in inverse temperature

The validation objective is convex in the inverse temperature $\beta=1/T>0$, not necessarily in $T$ itself. For fixed logits, each example contributes a log-sum-exp of $\beta z$ minus a linear term for the observed class. Its second derivative is the variance of the logits under the scaled softmax, which is nonnegative.

For a schematic binary validation set of four cases, let the winning logit margin be $\log 3$ for every case, with three correct predictions and one incorrect prediction. The confidence is $p(\beta)=1/(1+3^{-\beta})$. The mean NLL in nats is

$$
L(\beta)=\log(1+3^{-\beta})+\frac{\beta\log3}{4}.
$$

The derivative is $(p(\beta)-3/4)\log3$, so the minimum occurs at $\beta=1$ (equivalently $T=1$), where $p=0.75$ and $L\approx0.562335$. At $\beta=0$ the curve shows the limiting uniform distribution, not a finite temperature. This is an illustrative sweep of the objective, not a trace of gradient descent or a measured calibration result.

<div class="reviewed-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="Inverse temperature validation objective">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/temperature-inverse-nll-still.svg" data-motion-src="../../../../assets/concept-animations/temperature-inverse-nll-motion.svg" data-still-src="../../../../assets/concept-animations/temperature-inverse-nll-still.svg" alt="The NLL cursor sweeps along a convex curve and returns to beta 1, while the confidence bar changes and the observed accuracy stays at 0.75." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/temperature-inverse-nll-still.svg).

*Original animated teaching visual (CC BY-SA 4.0).* The cursor and predicted-confidence bar move together; the fixed observed-accuracy bar and dashed minimum provide reference points. Sampled values are computed analytically and intermediate frames are interpolated. Use Play/Pause on the MkDocs site; scroll horizontally on narrow screens. See Guo et al. (2017) in References for the held-out NLL fitting method.

### Within-example argmax versus between-example confidence ranking

Positive temperature scaling preserves the ordering of logits **within** each example. It need not preserve the ordering of maximum softmax probabilities **between** different multiclass examples. For example, take fixed illustrative logits A = (0, −1, −1) and B = (0, −0.5, −4). Both always predict the first class. At T = 0.25, A has higher confidence; at T = 4, B has higher confidence. The nonwinning logits all contribute to the softmax denominator. Consequently, multiclass selective prediction based on maximum confidence may change its ranking even though ordinary argmax accuracy does not. This differs from binary maximum confidence, which is a monotone function of the absolute logit margin at fixed positive temperature.

<div class="reviewed-motion-scroll" tabindex="0" style="max-width:100%;overflow-x:auto" role="region" aria-label="Multiclass confidence ranking reversal">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/temperature-confidence-order-still.svg" data-motion-src="../../../../assets/concept-animations/temperature-confidence-order-motion.svg" data-still-src="../../../../assets/concept-animations/temperature-confidence-order-still.svg" alt="Two top-probability curves cross as temperature increases; synchronized bars change order while both examples retain the first class as argmax." width="640" height="360">
</div>
</div>

[Static GitHub preview](../../../../assets/concept-animations/temperature-confidence-order-still.svg).

*Original animated teaching visual (CC BY-SA 4.0).* The two colored markers follow their corresponding softmax confidence curves, and a moving vertical cursor aligns them at the same temperature. The bars use the same probability scale. The fixed illustrative logits and 31 sampled temperatures from 0.25 to 4 are not model measurements; intervening frames are interpolated. Use Play/Pause and scroll horizontally when needed. The static fallback shows T = 4.


## Variants

- **Vector scaling** uses a separate scale and bias for each class, which is more flexible but needs more data.
- **Matrix scaling** uses a full linear map on the logits, which is the most expressive of the family and the most prone to overfitting.
- **Histogram binning** fits a piecewise-constant map from confidence to accuracy, a non-parametric alternative.
- **Platt scaling** fits a logistic map to the classifier scores, a parametric alternative that is common for binary tasks. Lin et al. (2007) give a numerically stable fitting algorithm for it.

## Results and limits

- It is cheap, has one parameter, and does not change the classifier's predictions, which makes it easy to deploy.
- It is a global fix. It cannot correct miscalibration that varies across classes or inputs.
- It needs a held-out set that resembles the test distribution, and it is less effective under distribution shift.
- Its benefit can be weaker when the test data differ from the calibration data, because the fitted temperature assumes the two look alike.

## Applications

- **Deploying classifiers**: correcting the confidence of an already trained network without retraining.
- **Benchmark comparisons**: a standard baseline in calibration studies of image classifiers.
- **Decision thresholds**: making thresholds on predicted probabilities meaningful after calibration.

## Open questions

- Calibration under distribution shift is only partly solved, and a single temperature fitted on one distribution may not transfer.
- Whether calibration methods help language models and other large generative models in the same way is an open empirical question.

## References

### Seminal papers

- Guo, C., Pleiss, G., Sun, Y. & Weinberger, K. Q. (2017). On calibration of modern neural networks. In *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70. https://proceedings.mlr.press/v70/guo17a.html — Introduces temperature scaling for neural networks and compares it with other calibration methods.
- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review* 78(1), 1–3. https://doi.org/10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2 — Introduces a proper scoring rule for probability forecasts, a companion measure to calibration.
- Zadrozny, B. & Elkan, C. (2002). Transforming classifier scores into accurate multiclass probability estimates. In *Proceedings of the 8th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 694–699. https://doi.org/10.1145/775047.775151 — Introduces isotonic-style and binning calibration of classifier scores for multiclass problems.
- Niculescu-Mizil, A. & Caruana, R. (2005). Predicting good probabilities with supervised learning. In *Proceedings of the 22nd International Conference on Machine Learning*, 625–632. https://doi.org/10.1145/1102351.1102430 — Compares calibration methods, including Platt scaling and isotonic regression, for classifiers.

### Surveys and textbooks

- Lin, H.-T., Lin, C.-J. & Weng, R. C. (2007). A note on Platt's probabilistic outputs for support vector machines. *Machine Learning* 68(3), 267–276. https://doi.org/10.1007/s10994-007-5018-6 — Gives a numerically stable algorithm for fitting Platt's sigmoid calibration.
- DeGroot, M. H. & Fienberg, S. E. (1983). The comparison and evaluation of forecasters. *The Statistician* 32(1/2), 12–22. https://doi.org/10.2307/2987588 — Defines calibration for probability forecasts and compares forecasters on it.
- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Repository for Murphy's textbook series; covers calibration and post-hoc methods.
- Gal, Y. & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. In *Proceedings of the 33rd International Conference on Machine Learning*, PMLR 48. https://proceedings.mlr.press/v48/gal16.html — Gives an alternative route to uncertainty for the same networks.
