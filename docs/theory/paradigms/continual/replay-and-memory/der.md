---
status: draft
tags:
  - continual learning
  - experience replay
---

# Dark Experience Replay (DER)

Dark Experience Replay stores earlier inputs and their historical network logits, then regularizes the current model against these saved outputs. It does not require explicit task boundaries to select a separate teacher for each task.[^der]

## Historical targets

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/der-historical-targets-still.svg" data-motion-src="../../../../assets/concept-animations/der-historical-targets-motion.svg" data-still-src="../../../../assets/concept-animations/der-historical-targets-still.svg" width="640" height="360" alt="Sample A records logits (1,0) at t1 and B records (0,2) at t2. At replay time t3, current logits move to (3,1) and (1,4) while stored targets stay fixed." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/der-historical-targets-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Let $h_\theta(x)$ denote the current logit vector and $M$ the replay memory. Each saved pair contains an input and the logits produced when that input was observed. DER combines new-data classification with squared Euclidean logit matching:[^der]

$$
L_{\mathrm{DER}}=L_{\mathrm{new}}+\alpha\,\mathbb E_{(x,z)\sim M}\|h_\theta(x)-z\|_2^2.
$$

The animation records A at time 1 and B at time 2, then reveals the replay comparison at time 3. Blue dots retain their recorded values; green dots show a constructed change of current logits to A=(3,1) and B=(1,4). Large and small dots encode the first and second logit on identical 0–4 scales. The endpoint squared distances are both 5. This is output-space interpolation, not an optimizer trajectory or a claim that current logits must equal the saved targets at replay start. Unlike [LwF](../regularisation-based/lwf.md), DER can use targets collected at different parameter states on stored inputs, rather than a single fixed previous-task teacher evaluated on new inputs.

## Common logit shift

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/der-common-logit-shift-still.svg" data-motion-src="../../../../assets/concept-animations/der-common-logit-shift-motion.svg" data-still-src="../../../../assets/concept-animations/der-common-logit-shift-still.svg" width="640" height="360" alt="Stored logits (1,3) and current logits shifting to (3,5). Softmax remains (0.119,0.881), while squared logit distance grows from zero to eight." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/der-common-logit-shift-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Raw logit matching is not equivalent to matching a probability distribution. In the two-class example $z=(1,3)$, add the same scalar $c$ to both coordinates:

$$
\operatorname{softmax}(z+c\mathbf 1)=\operatorname{softmax}(z),\qquad \|(z+c\mathbf 1)-z\|_2^2=2c^2.
$$

At offset 2, the current logits are (3,5), the squared distance is 8 (coordinate-mean MSE is 4), and both probability vectors are approximately (0.119,0.881). The loss bar uses piecewise-linear interpolation between exact sampled quadratic values. The final return is a loop reset, not optimization. This illustrates an additional constraint imposed by raw-logit matching, not a measured accuracy penalty.

## DER++

Historical predictions may be inaccurate, especially near distribution changes. DER++ adds supervised replay of stored true labels:[^der]

$$
L_{\mathrm{DER++}}=L_{\mathrm{DER}}+\beta\,\mathbb E_{(x,y,z)\sim M}\operatorname{CE}(y,\operatorname{softmax}(h_\theta(x))).
$$

The logit and label terms can be estimated from separate replay minibatches. Setting the additional weight to zero recovers DER. The added loss can correct old prediction errors, but neither objective guarantees zero forgetting.


### When historical logits and labels disagree

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/der-label-gradient-balance-still.svg" data-motion-src="../../../../assets/concept-animations/der-label-gradient-balance-motion.svg" data-still-src="../../../../assets/concept-animations/der-label-gradient-balance-still.svg" width="640" height="360" alt="At fixed student logit zero, the weighted historical logit gradient stays +0.5 while the positive-label gradient moves from zero to -1 as beta increases from zero to two. The combined replay gradient crosses zero at beta one." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/der-label-gradient-balance-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Consider a binary classifier with logits $(a,0)$, a stored logit vector $(z,0)$ and true label for the first class. Use the squared Euclidean loss (not a coordinate-mean MSE), and examine only the two replay terms for this one example, ignoring the new-data gradient. With the student logit fixed at zero, the historical logit at minus one, and logit weight one quarter, the derivative with respect to $a$ is:

$$
g_{\mathrm{replay}}=2\alpha(a-z)+\beta(\sigma(a)-1)=\tfrac12-\tfrac{\beta}{2},\quad a=0,\ z=-1,\ \alpha=\tfrac14.
$$

The blue bar remains +0.5, the orange label term changes from 0 to -1, and the green sum changes from +0.5 to -0.5. At weight one the two replay gradients cancel; above one, ordinary gradient descent increases the first-class logit instead of decreasing it. This is a sweep of the loss weights at a fixed model state, not a training trajectory. The cancellation value depends on the example and reduction convention; it does not imply an optimum of the full DER++ objective or a universally preferred weight.

## Class-coordinate alignment

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/der-coordinate-alignment-still.svg" data-motion-src="../../../../assets/concept-animations/der-coordinate-alignment-motion.svg" data-still-src="../../../../assets/concept-animations/der-coordinate-alignment-still.svg" width="640" height="360" alt="The stored vector has A=2 and B=-1. The current vector changes storage order from A,B to B,A without changing either class score. Position-wise squared distance becomes 18, but matching by class ID yields zero." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/der-coordinate-alignment-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Historical logit vectors are indexed by class identity. In a system that changes the output-coordinate order, the stored and current vectors must be aligned to the same class IDs before computing the logit loss. For instance, stored A=2, B=-1 and current B=-1, A=2 contain the same class scores. Comparing them in raw storage order creates a spurious penalty:

$$
L_{\mathrm{position}}=(2-(-1))^2+(-1-2)^2=18,\qquad L_{\mathrm{class\ ID}}=(2-2)^2+(-1-(-1))^2=0.
$$

The animation swaps the two current storage slots without changing the underlying class scores. Loss values appear only when the ordering is settled; the return is a visual reset. The example is an implementation counterexample, not a claim that original DER reorders its classifier. With a fixed global class mapping, this specific permutation problem does not arise. If the head expands, a separate explicit policy is needed for coordinates absent from historical targets; zero-padding is not equivalent to observing a zero historical logit.

## Results and limitations

The original study compares DER and DER++ on task-based benchmarks and MNIST-360, a setting without sharp task boundaries; the authors report strong results against their comparison baselines.[^der] Results depend on memory budget, data stream, network and evaluation protocol. Storing inputs still has memory and privacy costs; storing logits requires compatible class coordinates and may preserve biased historical predictions. See [replay and memory](index.md) for reservoir sampling and class coverage.

## References

- Buzzega, P. et al. (2020). *Dark Experience for General Continual Learning: a Strong, Simple Baseline*. NeurIPS. https://arxiv.org/abs/2004.07211 — Introduces historical logit replay and its supervised extension.
- Chaudhry, A. et al. (2019). *On Tiny Episodic Memories in Continual Learning*. https://arxiv.org/abs/1902.10486 — Studies joint training with small episodic memories.
- Li, Z. & Hoiem, D. (2016). *Learning without Forgetting*. ECCV. https://arxiv.org/abs/1606.09282 — Preserves earlier capabilities using new task inputs.
- Hinton, G., Vinyals, O. & Dean, J. (2015). *Distilling the Knowledge in a Neural Network*. https://arxiv.org/abs/1503.02531 — Develops knowledge distillation using softened teacher predictions.
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — Compares continual classification methods and memory trade-offs.

[^der]: Buzzega, P. et al. (2020). *Dark Experience for General Continual Learning: a Strong, Simple Baseline*. NeurIPS. https://arxiv.org/abs/2004.07211 — Section 3, equations 5 and 6, defines both training objectives.
