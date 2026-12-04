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

[^lwf]: Li, Z. & Hoiem, D. (2016). Learning without Forgetting. https://arxiv.org/abs/1606.09282 — Expanded preprint, Sections 3–4 describe training, softened probabilities and domain differences.
