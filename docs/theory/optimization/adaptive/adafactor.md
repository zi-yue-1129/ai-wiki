---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/math
  - theory/models/transformer
tags:
  - optimization
  - adaptive methods
  - memory efficiency
aliases:
  - Adafactor
  - 因式分解自適應學習率
---

# Adafactor

Adafactor is an adaptive optimiser that stores its second-moment estimates in factored form. For a weight matrix it keeps only row and column sums of the squared-gradient average, instead of one value per parameter. Shazeer and Stern (2018) introduced it to train large models when the optimiser state is too large to store in full. The parent overview is [Adaptive Methods](index.md).

## Overview

Adam keeps two state values per parameter, a first moment and a second moment. For a large model, that state can be as large as the model itself. Adafactor reduces the second-moment part from a full matrix to a row vector and a column vector, and can also drop the first moment.

## Problem

The memory used by per-parameter second moments equals the number of parameters. For very large models, this can exceed what the accelerator can hold alongside the weights and activations, forcing smaller models or batches.

## Core idea

For a matrix parameter \(W \in \mathbb{R}^{n \times m}\), the second-moment estimate of the gradient, \(V\), is approximated by a rank-one factorisation built from its row sums \(R\) and column sums \(C\):

\[
\hat V_{ij} = \frac{R_i\, C_j}{\sum_k R_k}.
\]

Only \(n + m\) values are stored instead of \(n m\). Vectors, such as biases, keep a full second moment, because the factorisation does not apply to them.

<div style="max-width:100%;overflow-x:auto" role="group" tabindex="0" aria-label="Concept animation; focus to scroll horizontally">
<img data-source-asset-urls src="../../../assets/concept-animations/adafactor-factored-moments-still.svg" data-motion-src="../../../assets/concept-animations/adafactor-factored-moments-motion.svg" data-still-src="../../../assets/concept-animations/adafactor-factored-moments-still.svg" alt="Adafactor progressively reveals row and column squared-gradient sums followed by a rank-one reconstructed moment matrix" style="width:640px;min-width:640px;max-width:none;height:auto">
</div>

*Original, continuously animated teaching graphic (CC BY-SA 4.0).* Read the panels from left to right: a **schematic** 3 × 4 squared-gradient matrix `S` is reduced to three row sums `R` and four column sums `C`, then a rank-one estimate `V̂ = R C / ΣR` is reconstructed. The colors represent magnitude, not measured gradients. For illustration, `S = [[1,2,1,0],[3,1,2,2],[0,2,4,2]]` gives `R=(4,8,8)`, `C=(4,5,7,4)` and `ΣR=20`; reconstructed entry `V̂₂₃ = 8×7/20 = 2.8` differs from the original `S₂₃ = 2`. This is deliberately an **approximation**, not lossless compression or a measured model result. Here the factorised example stores 7 rather than 12 values; the memory benefit increases for larger matrices. The graphic omits exponential averaging, update clipping and the learning-rate schedule. Use the MkDocs Play/Pause control, or view the [GitHub-readable static overview](../../../assets/concept-animations/adafactor-factored-moments-still.svg). See [Shazeer and Stern (2018)](https://proceedings.mlr.press/v80/shazeer18a.html).


### Interactive calculation lab

<div data-adaptive-lab="adafactor" data-lang="en"></div>

Use **Play/Pause, Previous/Next, the seek slider, and 0.5×/1×/2× playback speed**, all keyboard-operable. Reduced-motion preferences prevent automatic playback. All values are **constructed examples, not measured model trajectories**. GitHub displays the reviewed static SVG; MkDocs provides stepwise numerical exploration. [Open the continuous SVG animation](../../../assets/concept-animations/adafactor-factored-moments-motion.svg).

## Algorithm

At each step, update the row and column sums of the squared gradients with an exponential average, form the factored estimate \(\hat V\), and scale the gradient by \(1/\sqrt{\hat V}\). The update-clipping stage is detailed below; the relative step-size schedule is not reproduced in full.

### Update clipping acts after adaptive scaling

Let $G$ be a gradient tensor and $\hat V$ its positive second-moment estimate. First form the elementwise scaled direction $U=G/\sqrt{\hat V}$. Adafactor clips this direction separately for each parameter matrix or vector, before multiplying by the step size.[^clip]

For a tensor with $N$ entries, define

$$
\operatorname{RMS}(U)
=\sqrt{\frac{1}{N}\sum_{i=1}^{N}U_i^2}.
$$

With threshold $d>0$, use

$$
\widetilde U
=\frac{U}{\max(1,\operatorname{RMS}(U)/d)}.
$$

The resulting direction has RMS at most $d$. This is not a cap on every entry or on the whole model's gradient norm. Clipping raw gradients before adaptive scaling is a different operation, because the second-moment denominator can change their relative sizes.[^clip]

### A two-entry example

For a **constructed example**, take $G=(3,8)$ and $\hat V=(1,4)$. Then $U=(3,4)$ and $\operatorname{RMS}(U)=5/\sqrt{2}$. With $d=1$:

| Entry | Before clipping | After clipping |
|---|---|---|
| 1 | $3$ | $3\sqrt{2}/5$ |
| 2 | $4$ | $4\sqrt{2}/5$ |

The clipped values are approximately $(0.8485,1.1314)$. Their RMS is exactly 1 even though the second entry exceeds 1. Their ratio remains $3:4$, since both receive the same divisor.

The parameter change is subsequently $-\alpha\widetilde U$, so its RMS is at most $\alpha d$ for a positive step size $\alpha$. The paper's parameter-scale and relative-step rules determine that step size separately. An all-zero direction stays zero because the clipping divisor is 1. These are illustrative calculations, not model measurements.

[^clip]: Shazeer and Stern (2018), §6, §6.1 and Algorithm 4, listed in References; the [full paper](https://proceedings.mlr.press/v80/shazeer18a/shazeer18a.pdf) defines clipping of the adaptively scaled update and distinguishes it from gradient clipping.

## Key results

The abstract reports that combining the method with dropped momentum gives results comparable to the published Adam setting on Transformer translation (WMT 2014 English–German). It describes the auxiliary storage as very small. This page does not quote more specific numbers.

## Limitations

- The rank-one factorisation is an approximation, so the per-parameter scaling is less accurate than Adam's.
- Vector parameters keep a full second moment, so the saving applies mainly to matrices.
- The method has several design choices, such as clipping and the step-size schedule, that change the behaviour and must be set with care.

## Connections

- [Adaptive Methods](index.md) is the overview where Adafactor sits beside Adam and its other variants.
- [Adam](adam.md) is the full-state method that Adafactor approximates in memory.
- [AdaGrad](adagrad.md) is an earlier per-coordinate method whose accumulator Adafactor also reduces.
- [Shampoo](../shampoo.md) uses matrix statistics to scale updates, at a higher memory cost.

## Applications

- Pre-training large Transformer models, where optimiser memory limits the batch size or model size.

## Open questions

- How much accuracy is lost by the factorisation at very large scale, compared with full second moments?
- Can the factorisation be made to respect the matrix structure of attention and feed-forward layers more closely?

## References

### Seminal papers

- Shazeer, N. & Stern, M. (2018). *Adafactor: Adaptive Learning Rates with Sublinear Memory Cost*. ICML 2018, PMLR 80, pp. 4596–4604. https://proceedings.mlr.press/v80/shazeer18a.html — Factors the second-moment estimate of matrix parameters into row and column sums, reducing memory from linear to sublinear in the number of parameters.
- Kingma, D. P. & Ba, J. (2015). *Adam: A Method for Stochastic Optimization*. ICLR. https://arxiv.org/abs/1412.6980 — The full second-moment method that Adafactor approximates in memory.
- Chen, X., et al. (2023). *Symbolic Discovery of Optimization Algorithms*. arXiv. https://arxiv.org/abs/2302.06675 — Lion, another optimiser motivated by memory use, for comparison with Adafactor's saving.
- Duchi, J., Hazan, E. & Singer, Y. (2011). Adaptive Subgradient Methods for Online Learning and Stochastic Optimization. *Journal of Machine Learning Research*, 12. https://jmlr.org/papers/v12/duchi11a.html — The cumulative per-coordinate accumulator that Adafactor's factored estimate generalises.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — Survey of adaptive stochastic methods and their trade-offs in large-scale training.
