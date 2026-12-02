---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - calibration
---

# Log-Loss

Log-loss, also called cross-entropy loss, is the negative average log-likelihood that the model assigns to the true labels. It rewards predicted probabilities that put high weight on the correct outcome, and it penalises confident mistakes heavily.

## Definition

For a binary label $y \in \{0, 1\}$ and predicted probability $p = \Pr(y = 1)$, the loss for one sample is

$$L_{\log}(y, p) = -\big(y \log p + (1 - y) \log(1 - p)\big)$$

The reported value is the mean over all samples. It is the same quantity that logistic regression and neural classifiers minimise during training.

## Animated explanation: a confident mistake

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Log loss comparison animation: focus here and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-tail-penalty-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-tail-penalty-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-tail-penalty-still.svg" alt="For a true positive, log loss and Brier penalty appear on one vertical scale. As the predicted positive probability approaches zero, the moving red log-loss marker rises sharply while the Brier marker stays below one.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. The MkDocs player supports Play/Pause; keyboard-focus the illustration to scroll on mobile. GitHub shows the complete static curves.* [Full SVG animation](../../../../assets/concept-animations/log-loss-tail-penalty-motion.svg).

For one **illustrative** positive observation ($y=1$), the chart compares $-\ln p$ with $(1-p)^2$ on the **same vertical scale** as the predicted positive probability $p$ falls from 0.95 to 0.01. At $p=0.10$, log loss is $2.303$ while Brier is $0.81$; at $p=0.01$, they are $4.605$ and $0.9801$ respectively. Neither score is rescaled to make the curves look different. The plot stops at $p=0.01$ because $-\ln p\to\infty$ as $p\to0^+$, whereas Brier remains at most 1. These are analytical calculations, **not measured model outcomes**.

## Animated explanation: entropy and excess log loss

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Instructional animation: focus here and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-entropy-kl-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-entropy-kl-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-entropy-kl-still.svg" alt="A forecast bar moves from 0.25 to the true rate 0.75; the entropy part of expected NLL remains fixed while the KL excess vanishes. Dashed ticks show the initial values.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. Use Play/Pause in MkDocs; keyboard-focus the illustration to scroll on mobile.* [Static preview](../../../../assets/concept-animations/log-loss-entropy-kl-still.svg) · [Full SVG animation](../../../../assets/concept-animations/log-loss-entropy-kl-motion.svg).

For a Bernoulli outcome with true event probability $q$ and forecast $p$, the expected negative log-likelihood splits into entropy and excess risk:

$$
\begin{aligned}
R(p)&=-q\ln p-(1-q)\ln(1-p)\\
&=H(q)+D_{\mathrm{KL}}(\mathrm{Bern}(q)\Vert\mathrm{Bern}(p)).
\end{aligned}
$$

In the illustrative example $q=0.75$, the forecast moves from $0.25$ to $0.75$. The expected loss falls from $1.112$ to $0.562$ nats, and the KL excess falls from $0.549$ to zero. The entropy floor is fixed by the outcome distribution, not the forecast. Since KL divergence is nonnegative and vanishes at equality, the unique optimum is $p=q$ for this example. This is a population expectation, not a guarantee about the loss of any particular finite sample. The dashed ticks mark the initial values. These are analytical values, **not measured model outcomes**.

## Animated explanation: from probabilities to logit gradients

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Instructional animation: focus here and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-logit-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-logit-gradient-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-logit-gradient-still.svg" alt="With target A, the probability of A increases from 0.20 to 0.80 while the probabilities of B and C fall. The signed logit gradients shrink toward zero and sum to zero at every step; dashed ticks mark the initial values.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. Use Play/Pause in MkDocs; keyboard-focus the illustration to scroll on mobile.* [Static preview](../../../../assets/concept-animations/log-loss-logit-gradient-still.svg) · [Full SVG animation](../../../../assets/concept-animations/log-loss-logit-gradient-motion.svg).

For a single hard-label observation, let $p_k=\operatorname{softmax}(z)_k$ and $y_k$ be the one-hot target. Differentiating $L=-\sum_k y_k\ln p_k$ gives

$$
\frac{\partial L}{\partial z_k}=p_k-y_k.
$$

In the schematic three-class example, the target is A and probabilities move from $(0.20,0.50,0.30)$ to $(0.80,0.125,0.075)$. The corresponding logit gradients move from $(-0.80,0.50,0.30)$ to $(-0.20,0.125,0.075)$. Negative gradients favour increasing the target logit under gradient descent, while positive gradients favour decreasing the other logits. Their sum is zero because both the prediction and target sum to one. Unlike the probability-space derivative $-1/p_y$, the individual logit derivatives are bounded between minus one and one. This is an illustrative path through probability space, **not a measured training trajectory** or a bound on parameter gradients deeper in a network. Dashed ticks show initial values.

## Animated explanation: common logit shifts and stable evaluation

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Instructional animation: focus here and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-shift-invariance-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-shift-invariance-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-shift-invariance-still.svg" alt="Three coloured logits translate together from (0, -1, -2) to (8, 7, 6); subtracting their maximum leaves the centred logits and probability bar unchanged.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. Use Play/Pause in MkDocs; keyboard-focus the illustration to scroll on mobile.* [Static preview](../../../../assets/concept-animations/log-loss-shift-invariance-still.svg) · [Full SVG animation](../../../../assets/concept-animations/log-loss-shift-invariance-motion.svg).

A common additive shift of all logits leaves softmax and cross-entropy unchanged. Subtracting the maximum before exponentiation gives the equivalent expression

$$
L(z,y)=\log\sum_k e^{z_k-m}-(z_y-m),\quad m=\max_k z_k.
$$

In the analytical example, logits (0, −1, −2) shift together to (8, 7, 6). The centred logits remain (0, −1, −2), the probabilities remain approximately (0.665, 0.245, 0.090), and the target-A loss remains 0.408 nats. Dashed circles mark the starting logits. This is why subtracting the maximum is useful for stable log-sum-exp: all exponent arguments are nonpositive, avoiding overflow from exponentiating large positive logits. In finite precision very small terms may still underflow; the example illustrates exact arithmetic, **not measured floating-point behaviour**. Prefer a fused log-softmax or cross-entropy implementation over taking the logarithm of rounded probabilities.

## Animated explanation: class weights shift the optimal forecast

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Instructional animation: focus here and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-class-weighting-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-class-weighting-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-class-weighting-still.svg" alt="The true positive rate stays at 0.20 while the positive weighted mass grows from 0.20 to 0.80 against constant negative mass 0.80; the optimal probability rises to 0.50.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. Use Play/Pause in MkDocs; keyboard-focus the illustration to scroll on mobile.* [Static preview](../../../../assets/concept-animations/log-loss-class-weighting-still.svg) · [Full SVG animation](../../../../assets/concept-animations/log-loss-class-weighting-motion.svg).

For true conditional event probability $q$ and fixed positive class weights $w_+,w_-$, the conditional expected weighted binary loss is $-w_+q\ln p-w_-(1-q)\ln(1-p)$. Differentiating with respect to the reported probability gives the unique interior minimiser for a nondegenerate event rate:

$$
p^*=\frac{w_+q}{w_+q+w_-(1-q)}.
$$

In the illustrative example, the true rate is 0.20. Increasing the positive weight from 1 to 4 while keeping the negative weight at 1 raises the weighted positive mass from 0.20 to 0.80; negative mass remains 0.80. The middle row uses a mass scale from 0 to 1.60, not a probability scale. Normalising the two masses gives the optimal reported probability, rising from 0.20 to 0.50. Class weighting can be useful for cost-sensitive decisions, but unequal class weights generally change the population optimum away from the original posterior. This is an analytical conditional-risk example, **not measured model calibration or a training trajectory**; recovering calibrated probabilities requires separate assumptions or calibration.

## Animated explanation: label smoothing can reverse a gradient

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Instructional animation: focus here and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-smoothed-target-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-smoothed-target-gradient-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-smoothed-target-gradient-still.svg" alt="At fixed prediction (0.8, 0.1, 0.1), target A shrinks from 1 to 0.7 while targets B and C grow to 0.15. Signed logit gradients cross zero at smoothing weight 0.30.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. Use Play/Pause in MkDocs; keyboard-focus the illustration to scroll on narrow screens.* [Static preview](../../../../assets/concept-animations/log-loss-smoothed-target-gradient-still.svg) · [Full SVG animation](../../../../assets/concept-animations/log-loss-smoothed-target-gradient-motion.svg).

Uniform label smoothing mixes a one-hot target with the uniform distribution over K classes, using the convention of Szegedy et al. (2016).[^label-smoothing] For soft target probabilities q and model probabilities p, the cross-entropy gradient becomes

$$
q_k=(1-\epsilon)y_k+\epsilon/K,\qquad \frac{\partial L}{\partial z_k}=p_k-q_k.
$$

In this analytical example the fixed prediction is (0.8, 0.1, 0.1). As the smoothing weight rises from 0 to 0.45, the target moves from (1, 0, 0) to (0.7, 0.15, 0.15). All three gradients vanish at 0.30, then reverse: the target-A gradient changes from −0.20 to +0.10, and each other gradient changes from +0.10 to −0.05. The dashed ticks mark the original hard target, and the solid vertical line is the zero-gradient axis. A positive logit gradient favours decreasing that logit in a direct gradient-descent update. These are illustrative derivatives at fixed predictions, **not a measured training trajectory**, and do not guarantee improved calibration.

[^label-smoothing]: Szegedy et al. (2016), section 7, [Rethinking the Inception Architecture for Computer Vision](https://openaccess.thecvf.com/content_cvpr_2016/html/Szegedy_Rethinking_the_Inception_CVPR_2016_paper.html).

## Animated explanation: conditional versus marginal log loss

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Instructional animation: focus here and scroll horizontally on narrow screens">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/log-loss-conditional-information-still.svg" data-motion-src="../../../../assets/concept-animations/log-loss-conditional-information-motion.svg" data-still-src="../../../../assets/concept-animations/log-loss-conditional-information-still.svg" alt="Two equally weighted groups have true event rates 0.1 and 0.9. Both forecasts start at 0.5 and approach their group rates. Expected NLL shrinks from 0.693 to 0.325 nats as excess loss disappears.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0. Use Play/Pause in MkDocs; keyboard-focus the illustration to scroll on narrow screens.* [Static preview](../../../../assets/concept-animations/log-loss-conditional-information-still.svg) · [Full SVG animation](../../../../assets/concept-animations/log-loss-conditional-information-motion.svg).

Let X identify two equally frequent groups A and B, with true positive rates 0.10 and 0.90. Ignoring X, the optimal constant forecast is 0.50, with population expected log loss of 0.693147 nats. Using the true conditional probabilities lowers this to 0.325083 nats. For population-optimal forecasts the reduction equals mutual information:

$$
H(Y)-H(Y\mid X)=I(X;Y).
$$

Here the reduction is 0.368064 nats. The blue bars move from the marginal forecast (dashed ticks) to the conditional rates (solid green ticks); the green loss segment is the conditional entropy and the orange segment is the mean conditional KL excess. The latter is sampled at 13 distinct forecast points and interpolated between them. This is an analytical population comparison, **not measured model outcomes** or a guarantee that an estimated model with more features will improve on held-out data.

## Interpretation

Predicting $p = 0.5$ for every sample gives a log-loss of $\log 2 \approx 0.693$, a useful baseline. A confident wrong prediction, such as $p = 0.01$ for a true positive, costs $-\log 0.01 \approx 4.6$ on its own, so a few such cases can dominate the average. Lower is better, and the value depends on the class balance as well as on the model.

## When to use it

Use log-loss to compare probabilistic models on the same data, or to monitor a model whose probabilities feed a later decision. Because it is a proper scoring rule, a model minimises its expected value by reporting its true probabilities.

## Worked example

Take four predicted probabilities $p = (0.9, 0.8, 0.3, 0.6)$ for true labels $y = (1, 0, 0, 1)$. The per-case losses are $0.105$, $1.609$, $0.357$ and $0.511$. Their mean, $0.646$, is the log loss. The second case is confidently wrong and dominates the total.

## Properties and variants

- **Proper scoring rule.** Log loss is the negative log-likelihood of a Bernoulli model. Its expected value $-\mathbb{E}[\,y \log q + (1 - y) \log(1 - q)\,]$ is minimised when $q$ equals the true probability, which is why it rewards honest probabilities.
- **Unbounded.** A predicted probability of exactly 0 for a true positive gives infinite loss, so implementations clip probabilities to $[\epsilon, 1 - \epsilon]$. The clipping constant is a convention and should be reported.
- **Multi-class.** With softmax outputs, the same quantity is the cross-entropy over classes.
- **Limit.** A few confident mistakes can dominate the mean, so a model can rank well and still have a poor log loss.

## Pitfalls

- **Outliers.** A single extreme wrong prediction can raise the average sharply. Clip probabilities away from 0 and 1 only with a stated bound.
- **Mixed goals.** Log-loss combines ranking and calibration. To see which one is failing, read it together with [calibration error](calibration-error.md).

## Related metrics

The [Brier score](brier-score.md) is the squared-error counterpart. The family overview is [Probabilistic Metrics](index.md).

## References

### Articles and documentation

- scikit-learn contributors. *log_loss*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.log_loss.html — API reference giving the binary and multiclass definition, with a worked example.
- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — Places log-loss among the scorers that use predicted probabilities.

### Additional sources

- Szegedy, C. et al. (2016). *Rethinking the Inception Architecture for Computer Vision*. CVPR. https://openaccess.thecvf.com/content_cvpr_2016/html/Szegedy_Rethinking_the_Inception_CVPR_2016_paper.html — Section 7 defines uniform label smoothing and its logit gradient.

- Murphy, K. P. *Probabilistic Machine Learning: An Introduction*. MIT Press, 2022. https://probml.github.io/pml-book/book1.html — Textbook with a free online draft on probabilistic machine learning.
- Guo, C. et al. (2017). On calibration of modern neural networks. ICML. https://arxiv.org/abs/1706.04599 — Shows that modern networks are overconfident and that temperature scaling corrects it.
- *The Elements of Statistical Learning: Data Mining, Inference, and Prediction*, 2nd edition. https://hastie.su.domains/ElemStatLearn/ — Standard textbook on statistical learning and its evaluation.
