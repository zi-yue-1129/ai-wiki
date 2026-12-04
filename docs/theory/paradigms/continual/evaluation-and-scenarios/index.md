---
related:
- theory/paradigms/supervised/evaluation-and-validation/index.md
tags:
  - continual learning
  - benchmarks
  - evaluation
---

# Evaluation and Scenarios

Continual learning results depend heavily on the setting. A method can look strong in one scenario and fail in another, so the scenario and the metrics must be stated clearly. This subtopic covers the main scenarios, the metrics used to measure forgetting and intransigence, and the common benchmark practices.

## Overview

Three scenarios are common. In task-incremental learning, the task identity is known at test time. In domain-incremental learning, the task changes the input distribution but not the label set. In class-incremental learning, new classes arrive and the model must choose among all classes seen so far, which is the hardest setting.

## Metrics

- **Forgetting**: the drop in accuracy on an earlier task after later training.
- **Intransigence**: the inability to learn a new task well because of constraints from earlier ones.
- **Forward and backward transfer**: how learning one task affects performance on future and past tasks.
- **Average accuracy**: the mean accuracy over all tasks after the whole sequence, a single summary that hides the trade-off above.

### Forward transfer requires pre-task evaluation

Let $R_{i,j}$ denote task $j$ test accuracy after training task $i$, and $b_j$ its test accuracy at random initialization. GEM defines forward transfer as the mean of the entries immediately above the diagonal, after subtracting the corresponding initial scores:[^fwt]

$
\mathrm{FWT}=\frac{1}{T-1}\sum_{j=2}^{T}(R_{j-1,j}-b_j),\qquad T>1.
$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-forward-transfer-still.svg" data-motion-src="../../../../assets/concept-animations/continual-forward-transfer-motion.svg" data-still-src="../../../../assets/concept-animations/continual-forward-transfer-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Task B scores 40% at initialization and 55% after A, before B training. Task C scores 50% at initialization and 45% after B, before C training. Forward transfer is plus 5 percentage points.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-forward-transfer-still.svg).*

In a three-task example, the evaluator records the initial scores for B and C. After A, it measures B before any B training (55% versus 40%); after B, it measures C before any C training (45% versus 50%). The differences are +15 and −5 percentage points, so FWT is +5 percentage points. The bars reveal discrete evaluations, then their differences; they do not interpolate training accuracy. Task A has no prior training task and is excluded. A positive average does not imply improvement for every future task. This definition requires an evaluable output space (and task descriptors where required) before training each task; future test labels must not be used for training or tuning. A lower-triangular matrix that omits future-task scores, such as the example on the [parent page](../index.md), cannot estimate this metric.

### Historical peak forgetting differs from backward transfer

GEM compares the final score with the score just after learning a task. RWalk instead compares it with the best recorded earlier score.[^fwt][^peak] For an old task $j<T$, the signed contribution to BWT is $R_{T,j}-R_{j,j}$; historical-peak forgetting is

$
f_j^T=\max_{1\le i<T} R_{i,j}-R_{T,j},\qquad F_T=\frac{1}{T-1}\sum_{j=1}^{T-1}f_j^T.
$

The maximum uses earlier measured checkpoints (here every displayed checkpoint is available for task A). In the RWalk convention it excludes the current checkpoint and is not clipped to zero, so forgetting can be negative if the current score exceeds all earlier scores.

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-peak-forgetting-still.svg" data-motion-src="../../../../assets/concept-animations/continual-peak-forgetting-motion.svg" data-still-src="../../../../assets/concept-animations/continual-peak-forgetting-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Task A accuracy after A, B, C and D is 70%, 90%, 80% and 75%. Final minus immediate post-A accuracy is plus 5 percentage points, but previous peak minus final is 15 percentage points.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-peak-forgetting-still.svg).*

For task A, the scores after A, B, C and D are 70%, 90%, 80% and 75%. Its BWT contribution is +5 percentage points, yet it has lost 15 percentage points from its earlier peak. These are per-task quantities, not averages across the three old tasks. The animation connects measured checkpoints for readability; intervening accuracies are unknown. Use comparable evaluation protocols and state the checkpoint frequency: more evaluations may reveal a higher peak.

## Practical issues

Benchmarks often use permuted or split versions of standard datasets, and small differences in the protocol can change the ranking of methods. Good practice reports the scenario, the memory budget and the number of tasks, and it compares against simple baselines such as fine-tuning with a replay buffer.

## Connections

The metrics follow the standards of [supervised evaluation](../../supervised/evaluation-and-validation/index.md), extended to sequences of tasks. Scenarios that change the input distribution are the continual version of [domain adaptation](../../transfer/domain-adaptation/index.md).

## Applications

Comparing continual learning methods before deployment, choosing a memory budget for a production system, and designing a benchmark for a new domain such as medical imaging or robotics.

## Open questions

Standard benchmarks may not reflect the streams of data found in practice, where tasks are unlabelled and their boundaries are unknown. Metrics for plasticity, the ability to keep learning, are less developed than those for forgetting.

## References

### Seminal papers

- Van de Ven & Tolias (2019), "Three scenarios for continual learning", [arXiv:1904.07734](https://arxiv.org/abs/1904.07734) — Defines the task-, domain- and class-incremental scenarios and compares methods within each.
- Kemker, McClure, Abitino, Hayes & Kanan (2018), "Measuring catastrophic forgetting in neural networks", AAAI, [arXiv:1708.02072](https://arxiv.org/abs/1708.02072) — Proposes systematic measurements of forgetting across architectures and methods.
- Chaudhry, Dokania, Ajanthan & Torr (2018), "Riemannian walk for incremental learning: understanding forgetting and intransigence", ECCV, [arXiv:1801.10112](https://arxiv.org/abs/1801.10112) — Defines forgetting and intransigence as separate measures and studies their trade-off.
- Lopez-Paz & Ranzato (2017), "Gradient episodic memory for continual learning", NeurIPS, [arXiv:1706.08840](https://arxiv.org/abs/1706.08840) — Introduces backward and forward transfer metrics for sequences of tasks.

### Surveys and textbooks

- De Lange et al. (2021), "A continual learning survey: defying forgetting in classification tasks", IEEE TPAMI, [arXiv:1909.08383](https://arxiv.org/abs/1909.08383) — Survey that proposes a common evaluation protocol for continual classification.

### Lectures and videos

No further entries for this page.

### Articles and documentation

No further entries for this page.

## Further reading

- Hsu, Liu, Ramasamy & Kira (2018), "Re-evaluating continual learning scenarios: a categorization and case for strong baselines", NeurIPS continual learning workshop. https://arxiv.org/abs/1810.12488 — Categorises continual learning scenarios and argues for simple baselines that are hard to beat.

[^fwt]: Lopez-Paz & Ranzato (2017), [Gradient Episodic Memory for Continual Learning](https://arxiv.org/abs/1706.08840), equations 2–4. — Defines transfer using the accuracy matrix and random initialization baseline.
[^peak]: Chaudhry et al. (2018), [Riemannian Walk for Incremental Learning](https://arxiv.org/abs/1801.10112), equation 3. — Defines historical peak forgetting separately from diagonal based backward transfer.
