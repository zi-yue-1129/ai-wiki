---
status: draft
tags:
  - continual learning
  - catastrophic forgetting
  - knowledge distillation
---

# LwF: Learning without Forgetting

Learning without Forgetting (LwF) preserves predictions of an earlier model while training on labelled examples of a new task. Unlike replay, it uses new-task inputs rather than stored old-task training examples.[^lwf] See [regularisation-based continual learning](index.md).

## How it works

In the original multi-head setting, before adaptation, run the old model on the new dataset and record its old-task output probabilities. Add a new head, warm up its parameters with the shared and old-head parameters fixed, then jointly optimize the student shared and task-specific parameters using new-task labels and recorded old responses.[^lwf] The teacher targets are fixed during adaptation; the student's old head is not necessarily frozen.

A simplified objective with one old and one new head is

$$
\mathcal L(\theta)=\mathbb E_{(x,y)\sim D_{\rm new}}
  [\operatorname{CE}(y,p_{\theta,\rm new}(x))+
  \lambda\operatorname{CE}(q_{\rm old}(x),p_{\theta,\rm old}(x))].
$$

The teacher distribution $q_{\rm old}$ is detached and $\lambda$ controls the old-task loss weight. The original paper softens old-task responses; the following binary example uses temperature one. Cross-entropy with a fixed teacher equals its entropy plus KL, so both give the same student gradient. Later variants need not use separate heads or this temperature convention.

## Two supervision signals on the same input

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-dual-supervision-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-dual-supervision-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-dual-supervision-still.svg" width="640" height="360" alt="The frozen old teacher target 0.8 and student old probability 0.50 give logit gradient minus 0.30; the true new label 1 and new probability 0.25 give minus 0.75." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-dual-supervision-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

For a Bernoulli student probability $p=\sigma(a)$ and fixed target $q$, $\partial_a\operatorname{CE}(q,p)=p-q$. At a constructed new input, the old teacher predicts 0.8 while the student old head predicts 0.50, giving gradient −0.30. The new head receives true label 1 and predicts 0.25, giving −0.75. The animation shows target comparison and gradient calculation, not optimizer iterations. With $\lambda=1$, these are unweighted logit gradients; a shared parameter receives their Jacobian-weighted sum, not necessarily the scalar sum. No ground-truth old-task label for this input is required.

## Why input support matters

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-input-support-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-input-support-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-input-support-still.svg" width="640" height="360" alt="Teacher and student agree at new input zero with probabilities 0.5; at the old-only probe one they predict 0.9 and 0.1, giving KL about 1.758 nats." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-input-support-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Consider two fixed Bernoulli predictors on $x\in[0,1]$, $q(x)=\sigma(x\log 9)$ and $p(x)=\sigma(-x\log 9)$. Suppose all new inputs are $x=0$, but the old domain contains $x=1$. At zero both distributions equal Bernoulli(0.5), so old-head distillation KL is zero on the new distribution. At the old-only probe,

$$
D_{\rm KL}(\operatorname{Bern}(0.9)\Vert\operatorname{Bern}(0.1))
=0.8\log 9\approx1.758\ {\rm nats}.
$$

The curves and markers sweep fixed functions across 11 sampled inputs, with linear interpolation between points. The old probe is an evaluation counterexample, not an available training example or a simulated SGD trajectory. Zero excess distillation cross-entropy on observed inputs does not imply old-domain agreement; cross-entropy itself is not zero at a perfect match. The original authors discuss the risk when new-task images poorly cover old-task inputs.[^lwf]

## Conflict in the shared gradient

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-shared-gradient-conflict-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-shared-gradient-conflict-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-shared-gradient-conflict-still.svg" width="640" height="360" alt="For one shared coordinate, the new gradient is minus 0.9 and the old gradient is plus 0.6; increasing the old loss weight from zero to two moves the sum through zero at 1.5." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-shared-gradient-conflict-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

At a fixed model and input, let the new-task and old-task loss gradients with respect to one shared parameter be $g_{\rm new}=-0.9$ and $g_{\rm old}=0.6$ after applying their respective head Jacobians. The total gradient is

$$
g(\lambda)=g_{\rm new}+\lambda g_{\rm old}=-0.9+0.6\lambda.
$$

The blue segment grows as $\lambda$ increases; the green sum changes from $-0.9$ through zero at $\lambda=1.5$ to $+0.3$ at $\lambda=2$. Plain gradient descent moves in the opposite direction. This is a fixed-gradient weight sweep, not a training trajectory or a recommended weight. Cancellation on one coordinate need not cancel the whole gradient, and a zero gradient does not imply both losses are minimized. This illustrates a possible stability-plasticity conflict under the LwF objective, not an extra step of the original algorithm.[^lwf]

## Old-class normalization versus global competition

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-old-class-mass-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-old-class-mass-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-old-class-mass-still.svg" width="640" height="360" alt="Conditional old-class probabilities stay at 75 and 25 percent while global probabilities shift from 60, 20, 20 to 15, 5, 80 percent; the winning class changes from A to C." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-old-class-mass-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

In a hypothetical class-incremental adaptation with a joint softmax over old classes A and B and new class C, an old-only normalized distillation target constrains the ratio of A to B but not their total probability mass. Write $m=p_A+p_B>0$ and $q=(0.75,0.25)$. Every distribution

$$
p=(0.75m,0.25m,1-m)
$$

has the same old-class conditional distribution $p(A,B\mid\{A,B\})=q$ and hence zero old-only KL. As the animation moves $m$ from $0.8$ to $0.2$, global probabilities change from $(0.6,0.2,0.2)$ to $(0.15,0.05,0.8)$. A is the initial winner, C the final winner; their scores tie at $m=4/7$. This is a counterexample about normalization, not an empirical result, and the initial joint distribution already includes C. It does not describe the original multi-head LwF as a joint-softmax algorithm, nor apply unchanged to independent sigmoid targets or distillation of full joint probabilities. Class-incremental inference without task identity needs cross-class competition; task-incremental inference can instead use the known task head.[^scenarios]

## Temperature and gradient scaling

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-temperature-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-temperature-gradient-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-temperature-gradient-still.svg" width="640" height="360" alt="At fixed teacher and student logits 2 and 0, temperature from one to four reduces the target probability gap and raw gradient magnitude; multiplying the loss by temperature squared keeps the gradient magnitude near one half." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-temperature-gradient-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

For a fixed teacher logit $b$ and student logit $a$, use the same temperature $T>0$ in both probabilities, $q_T=\sigma(b/T)$ and $p_T=\sigma(a/T)$. With the teacher detached,

$$
g_T=\partial_a\operatorname{CE}(q_T,p_T)=\frac{p_T-q_T}{T},
\qquad
\partial_a[T^2\operatorname{CE}(q_T,p_T)]=T(p_T-q_T).
$$

In this binary example $b=2$, $a=0$, so $p_T=0.5$. At $T=1$ the probability gap and both gradient magnitudes are about 0.381; at $T=4$ the gap is 0.122, the unscaled magnitude is 0.031, and the scaled magnitude is 0.490. The three curves use 13 fixed-logit temperature samples with piecewise-linear interpolation. For fixed logits and large $T$, the sigmoid expansion gives $g_T\approx(a-b)/(4T^2)$, which motivates the $T^2$ convention in general knowledge distillation.[^lwf-temperature] It does not exactly preserve the gradient at finite temperatures, nor is it required by original LwF. Choose the weighting convention explicitly; a change of temperature alone also changes the targets. This is not a training trajectory.

## Frozen versus freshly copied targets

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-frozen-target-drift-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-frozen-target-drift-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-frozen-target-drift-still.svg" width="640" height="360" alt="On the same prescribed probability path 0.8 to 0.2, the frozen target remains 0.8 and the old loss gradient falls to minus 0.6; an immediately copied detached target yields zero at every probe." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-frozen-target-drift-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Original LwF records the old responses before adapting the student.[^lwf] To see why this matters, consider a prescribed sequence of student probabilities $(0.8,0.65,0.5,0.35,0.2)$ on one fixed input, with temperature one. With a frozen teacher $q=0.8$, the old-loss logit gradient is $p-q$, taking values $(0,-0.15,-0.30,-0.45,-0.60)$. In contrast, if a target is copied from the current student on the same input immediately before every gradient calculation and detached, $q=p$, so its old-loss logit gradient is identically zero. The blue gradient can oppose a new-task change that lowers the old probability; the copied target supplies no such restoring signal.

The graph probes the same externally prescribed probabilities in both cases; it does not simulate two optimization trajectories. The degeneracy requires an exact same-input, same-state copy. Delayed teachers, exponential moving averages, different augmentations and stochastic forward passes need not give zero gradients; they are not the original frozen LwF teacher. Cross-entropy itself need not vanish at equality.

## Warm-up versus joint adaptation

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-warmup-joint-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-warmup-joint-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-warmup-joint-still.svg" width="640" height="360" alt="Warm-up sends the new loss gradient only to the new head; joint adaptation sends both losses through their respective student heads to shared parameters." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-warmup-joint-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic process and constructed values, not measured model statistics.

Original LwF first initializes and warms up the new head while keeping the shared and old-head parameters fixed, then jointly adapts the student.[^lwf] The moving markers represent active backpropagation paths in each phase. In the warm-up, only the new-head parameters receive updates; the dashed paths are inactive for parameter updates. In joint adaptation, both heads are trainable, and the shared parameters receive $\nabla_{\theta_s}L_{\rm new}+\lambda\nabla_{\theta_s}L_{\rm old}$, with any separate regularizer omitted from this schematic. The teacher responses stay fixed in both phases. Freezing parameters prevents their updates, not necessarily all computation of intermediate derivatives; stateful layers such as batch normalization may also require explicit control of running statistics if unchanged outputs are intended. The animation illustrates the original training schedule rather than a requirement for every LwF variant.

## Keep cached targets aligned with the input

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-cache-alignment-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-cache-alignment-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-cache-alignment-still.svg" width="640" height="360" alt="Cached teacher targets A 0.8, B 0.5 and C 0.2 are matched by sample identity to shuffled inputs C A B; row-index lookup instead mismatches all three targets." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-cache-alignment-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic process and constructed values, not measured model statistics.

Because the recorded old responses in original LwF correspond to particular new inputs,[^lwf] shuffling must preserve each input–target pair. This implementation example fixes teacher probabilities for samples A, B, C to 0.8, 0.5, 0.2. After shuffling to C, A, B, identity-based lookup gives $(0.2,0.8,0.5)$; indexing an unchanged cache by the new row positions instead gives $(0.8,0.5,0.2)$.

For a Bernoulli student that predicts 0.5 on all three samples at temperature one, the correct old-loss logit gradients are $(+0.3,-0.3,0)$ in shuffled order. The mismatched targets produce $(-0.3,0,+0.3)$. Even when a batch contains the same multiset of targets and the scalar mean loss happens to coincide, per-example gradients need not agree. Shared parameter gradients also depend on each input's logit Jacobian. Store the cached response with the example or retrieve it using stable sample identifiers, not batch positions. If augmentation changes the input, specify whether the cached original-view response is intentionally a cross-view target or recompute the fixed teacher response for the same augmented view; those objectives need not coincide. This is a constructed data-alignment failure, not a reported experimental result.

## Frozen weights versus frozen normalization state

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-bn-state-drift-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-bn-state-drift-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-bn-state-drift-still.svg" width="640" height="360" alt="Three batches move the training-mode running mean from zero to 0.875, reducing a fixed evaluation probe from one to 0.125; evaluation-mode statistics and probe stay unchanged." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-bn-state-drift-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

For a BatchNorm layer with running statistics enabled, disabling parameter gradients does not disable training-mode updates to the running buffers.[^lwf-bn] This matters when using a frozen teacher or warming up only a new head in an architecture with stateful normalization; it is an implementation example, not a claim that the original LwF experiments used BatchNorm.

With initial running mean $\mu_0=0$, batch means of one, momentum $m=0.5$ (PyTorch convention), fixed affine scale one and bias zero, and each batch having unbiased variance one with initial running variance one, the running mean evolves as

$
\mu_{k+1}=(1-m)\mu_k+m,
\qquad
\mu_k=1-2^{-k}.
$

At the fixed probe $x=1$, temporarily using evaluation mode after each batch, the normalized output is $(1-\mu_k)/\sqrt{1+\epsilon}$, illustrated with $\epsilon=0$ for arithmetic clarity. In the blue path, three training-mode forwards shift the running mean to 0.875 and the probe to 0.125. In the dashed green path, the same batches are processed with the normalization layer in evaluation mode, so its running mean remains zero and the probe stays one. The moving markers interpolate between integer batch states for readability; the buffer updates themselves are discrete. Both paths keep affine parameters fixed, and probe evaluation does not update buffers. Freeze teacher parameters and explicitly manage its module mode (including dropout and BatchNorm); a separate teacher snapshot or previously recorded outputs also avoids inadvertent student state changes. Evaluation mode alone does not turn off parameter gradients.

## Summing versus averaging old-task losses

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/lwf-old-head-reduction-still.svg" data-motion-src="../../../../assets/concept-animations/lwf-old-head-reduction-motion.svg" data-still-src="../../../../assets/concept-animations/lwf-old-head-reduction-still.svg" width="640" height="360" alt="For one shared coordinate each old head contributes plus 0.4 and the new gradient is minus 0.6. The summed total rises from minus 0.2 to plus 0.6 while the mean total stays minus 0.2." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/lwf-old-head-reduction-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Original LwF sums the losses of multiple old tasks.[^lwf] In a variant that averages across old heads instead, the effective old-task weight changes with the number of heads. Let $K\geq1$ be the number of old heads, each with an already reduced per-task loss $L_i$, and keep the same $\lambda$:

$
L_{\rm sum}=L_{\rm new}+\lambda\sum_{i=1}^{K}L_i,
\qquad
L_{\rm mean}=L_{\rm new}+\frac{\lambda}{K}\sum_{i=1}^{K}L_i.
$

For one shared coordinate at a fixed model and input, take $\lambda=1$, $g_{\rm new}=-0.6$ and $g_i=+0.4$ for each old head. Adding heads changes the sum-based total gradient from $-0.2$ to $+0.2$ and $+0.6$; the mean-based total remains $-0.2$. The moving marker compares integer head counts (lines interpolate only for display), not optimizer iterations or a fractional head. For fixed $K$, these objectives can be made identical by setting the mean convention's weight to $K$ times the sum convention's weight. With changing $K$, one fixed weight cannot in general preserve that equivalence. This is a constructed coordinate example, not a claim that all old-task gradients align; the reduction across heads is distinct from reduction across samples or classes.

## Connections and limitations

- [EWC](ewc.md) constrains parameters with a Fisher-weighted quadratic; LwF constrains outputs on accessible inputs. Both can restrict plasticity.
- [Replay and memory](../replay-and-memory/index.md) can supply old-domain examples when storing them is allowed.
- The original visual-task experiments report reduced old-task degradation relative to ordinary fine-tuning, not universally unchanged accuracy. Separate heads do not by themselves solve class-incremental inference without task identity.

## References

- Li, Z. & Hoiem, D. (2016). Learning without Forgetting. ECCV. https://arxiv.org/abs/1606.09282 — Original method; the expanded preprint includes the algorithm, loss and domain coverage discussion.
- Hinton, G., Vinyals, O. & Dean, J. (2015). Distilling the Knowledge in a Neural Network. https://arxiv.org/abs/1503.02531 — Soft teacher targets and temperature-based distillation.
- Kirkpatrick, J. et al. (2017). Overcoming catastrophic forgetting in neural networks. PNAS. https://arxiv.org/abs/1612.00796 — Describes a parameter-importance penalty as an alternative to output distillation.
- De Lange, M. et al. (2021). A continual learning survey: Defying forgetting in classification tasks. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — Compares continual-learning methods and the stability-plasticity trade-off in task-incremental classification.
- Parisi, G. I. et al. (2019). Continual Lifelong Learning with Neural Networks: A Review. Neural Networks. https://arxiv.org/abs/1802.07569 — Review of forgetting, replay and continual-learning mechanisms.

- van de Ven, G. M., Tuytelaars, T. & Tolias, A. S. (2022). Three types of incremental learning. Nature Machine Intelligence. https://www.nature.com/articles/s42256-022-00568-3 — Defines task, domain and class incremental scenarios and their distinct inference requirements.

- PyTorch. BatchNorm1d documentation. https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm1d.html — Explains running mean and variance updates, momentum, and evaluation-mode normalization.

[^lwf]: Li, Z. & Hoiem, D. (2016). Learning without Forgetting. https://arxiv.org/abs/1606.09282 — Expanded preprint, Sections 3–4 describe training, softened probabilities and domain differences.

[^scenarios]: van de Ven et al. (2022). Three types of incremental learning. https://www.nature.com/articles/s42256-022-00568-3 — Distinguishes the prediction spaces and available context identity.

[^lwf-temperature]: Hinton, G., Vinyals, O. & Dean, J. (2015). Distilling the Knowledge in a Neural Network. https://arxiv.org/abs/1503.02531 — Sections 2 and 2.1 explain softened outputs, temperature scaling and the high-temperature gradient approximation.

[^lwf-bn]: PyTorch. BatchNorm1d documentation. https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm1d.html — Describes running statistics and training versus evaluation behavior.
