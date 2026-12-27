---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/math
tags:
  - optimization
  - large batch
  - layer-wise adaptation
aliases:
  - LAMB
  - Layer-wise adaptive moments
  - 逐層自適應動量
---

# LAMB

LAMB (Layer-wise Adaptive Moments for Batch training) applies the layer-wise trust ratio of LARS to an Adam-style update. You et al. (2019 preprint; ICLR 2020) used it to train BERT with very large batches, reducing training time from three days to 76 minutes on a TPU Pod. The parent overview is [Gradient Clipping and Normalised Updates](gradient-clipping-and-normalisation.md), and the per-coordinate method it extends is [Adam](adaptive/adam.md).

## Overview

LARS scales each layer's step by its trust ratio, but it works with SGD-type updates. Transformers are usually trained with Adam, whose per-coordinate normalisation is important for them. LAMB keeps the Adam update, which contains the bias-corrected first and second moments, and then rescales the whole layer update by the trust ratio. The result is an adaptive optimiser in which the size of each layer's change is proportional to the layer's weight norm, clipped by a function \(\phi\).

## Problem

The abstract states the aim as large-batch training without degradation in performance. For BERT, the authors want to use batch sizes large enough to cut training time sharply, and they ask whether an Adam-based method can do this without losing accuracy.

## Core idea

Compute the Adam direction for each layer, add the decay contribution, then apply a trust ratio based on that combined direction.[^trust] With no clipping of the weight norm, the magnitude of a nonzero layer update is proportional to that norm, as in LARS. The Adam component still uses per-coordinate normalisation.

## Algorithm

For one layer, let $x_t$ be its weights and $r_t=\hat m_t/(\sqrt{\hat v_t}+\epsilon)$ the elementwise, bias-corrected Adam direction, excluding decay. Combine it with weight decay **before** computing the layer's Euclidean norm:[^trust]

$$
u_t=r_t+\lambda x_t,\qquad
\rho_t=\frac{\phi(\|x_t\|_2)}{\|u_t\|_2},\qquad
\Delta x_t=-\eta_t\rho_t u_t.
$$

Here $x_{t+1}=x_t+\Delta x_t$. One choice is $\phi(z)=\min\{\max\{z,\gamma_l\},\gamma_u\}$; the unclipped identity choice is $\phi(z)=z$. Decay stays outside the Adam moment estimates, but the same trust ratio scales **both** $r_t$ and $\lambda x_t$.[^trust]

### What the norm does and does not preserve

For $\eta_t>0$, $\phi(\|x_t\|_2)>0$ and $u_t\ne0$, taking the norm gives

$$
\|\Delta x_t\|_2=\eta_t\phi(\|x_t\|_2).
$$

Thus, with the identity $\phi$ and a nonzero layer, the relative change $\|\Delta x_t\|_2/\|x_t\|_2$ equals $\eta_t$. Clipping the weight norm changes that relation; it is not clipping the raw gradient norm.

The scaled direction $\rho_t u_t$ points the same way as $u_t$, but the actual parameter change $\Delta x_t=-\eta_t\rho_t u_t$ points the opposite way. When $\lambda=0$, the scaled direction is parallel to the Adam direction $r_t$; adding $\lambda x_t$ can rotate it. This is also why the decay contribution is not generally the fixed shrinkage $-\eta_t\lambda x_t$ of [AdamW](adaptive/adamw.md).

### A decay-direction example

Use the **constructed values** $x_t=(3,4)$, $r_t=(0,2)$, $\eta_t=0.1$ and $\phi(z)=z$:

| Decay coefficient | Combined direction $u_t$ | Trust ratio $\rho_t$ | Update norm |
|---|---|---|---|
| $\lambda=0$ | $(0,2)$ | $2.5$ | $0.5$ |
| $\lambda=0.5$ | $(1.5,4)$ | $10/\sqrt{73}$ | $0.5$ |

The second parameter change is $(-1.5/\sqrt{73},-4/\sqrt{73})\approx(-0.1756,-0.4682)$. Its norm stays 0.5 while its direction differs from the first change $(0,-0.5)$. If the weight-norm cap is instead $\gamma_u=4$ with $\gamma_l=0$, both update norms become 0.4. These are arithmetic examples, not BERT measurements or suggested hyperparameters.

### Zero-denominator boundary

The displayed ratio requires $\|u_t\|_2>0$. Even a nonzero $r_t$ can cancel decay: $r_t=-\lambda x_t$ gives $u_t=0$. The $\epsilon$ in Adam's elementwise denominator does not regularise this separate layer norm. A numerical implementation needs an explicit zero-norm policy; no universal fallback is implied by the norm identity above.

[^trust]: You et al. (2020), §3.2 and Algorithm 2, listed in References; the [full paper](https://arxiv.org/pdf/1904.00962) normalises the combined direction after adding decay.

## Visual walkthrough

<img data-source-asset-urls src="../../assets/concept-animations/lamb-adam-layer-trust-still.svg" data-motion-src="../../assets/concept-animations/lamb-adam-layer-trust-motion.svg" data-still-src="../../assets/concept-animations/lamb-adam-layer-trust-still.svg" alt="Animated LAMB comparison of Adam directions, layerwise trust ratios and rescaled update vectors." width="640" height="360" loading="lazy">

*Original teaching animation, CC BY-SA 4.0.* Consider two layers whose bias-corrected Adam directions each have norm 1, while their weight norms are 2 and 5. Under \(\lambda=0\), \(\phi(z)=z\) (no clipping), and learning rate \(0.1\), the layerwise trust ratios are 2 and 5. Their update norms therefore become \(0.2\) and \(0.5\). Blue arrows depict the input Adam directions; teal arrows show the positive update directions $s=0.1\rho r$ on the **same scale**, so they are respectively 0.2 and 0.5 times as long. The parameter change is $\Delta w=-s$, opposite to these arrows. Arrow tips grow with their shafts, revealing fixed illustrative vectors rather than successive optimiser steps. **Layerwise scaling preserves the direction of the Adam update while changing its magnitude.** The vectors and numbers are constructed for explanation, not measured on BERT; actual LAMB also computes adaptive first and second moments and may include weight decay and clipping. MkDocs provides Play/Pause; GitHub readers can use the [static fallback](../../assets/concept-animations/lamb-adam-layer-trust-still.svg).


## Results

- The abstract reports training with very large batch sizes of 32,868 "without any degradation of performance".
- It reports that BERT training time can be reduced "from 3 days to just 76 minutes", with the shorter time coming from raising the batch size to the memory limit of a TPUv3 Pod.
- The abstract names BERT and ResNet-50 as training tasks, and it states a convergence analysis of LAMB and LARS.

## Limitations

- The reported speed-up depends on a large hardware setup, and it is not a like-for-like comparison of algorithms on one machine.
- The clipping function \(\phi\) adds bounds \(\gamma_l\) and \(\gamma_u\), which are further settings to choose.
- The convergence analysis is a general result, and it does not replace an empirical check on the target model.

## Connections

- [LARS](lars.md) is the SGD-based method whose trust ratio LAMB adopts.
- [Adam](adaptive/adam.md) provides the update that LAMB rescales.
- [AdamW](adaptive/adamw.md) keeps decay outside the moments; LAMB additionally rescales the combined adaptive and decay direction.
- [Gradual warm-up and linear scaling](gradual-warm-up.md) is the schedule recipe used alongside it in large-batch pre-training.
- [Large-batch and distributed training](large-batch-and-distributed.md) is where the method is used in practice.

## Open questions

- Does the trust ratio help across Transformer sizes, or only at the batch sizes studied?
- How does LAMB compare with adaptive methods that have no layer-wise scaling, when both are tuned?

## References

### Seminal papers

- You, Y., et al. (2020; preprint 2019). *Large Batch Optimization for Deep Learning: Training BERT in 76 Minutes*. ICLR. https://arxiv.org/abs/1904.00962 — Introduces LAMB, an Adam-based layer-wise optimiser, for BERT pre-training with very large batches.
- You, Y., Gitman, I. & Ginsburg, B. (2017). *Large Batch Training of Convolutional Networks*. arXiv. https://arxiv.org/abs/1708.03888 — The trust-ratio idea for SGD that LAMB extends to Adam.
- Kingma, D. P. & Ba, J. (2015). *Adam: A Method for Stochastic Optimization*. ICLR. https://arxiv.org/abs/1412.6980 — The per-coordinate update that LAMB rescales layer by layer.
- Loshchilov, I. & Hutter, F. (2017). *Decoupled Weight Decay Regularization*. arXiv:1711.05101 (ICLR 2019). https://arxiv.org/abs/1711.05101 — Decoupled weight decay, which the adaptive update uses alongside the trust ratio.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). *Optimization Methods for Large-Scale Machine Learning*. SIAM Review. https://arxiv.org/abs/1606.04838 — Survey of adaptive stochastic methods and their trade-offs in large-scale training.
