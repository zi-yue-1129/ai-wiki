---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/paradigms/supervised/loss-functions-and-optimization
  - theory/deep-learning
tags:
  - optimization
  - weight decay
aliases:
  - AdamW 最佳化器
  - 解耦權重衰減
  - AdamW
  - Decoupled weight decay
---

# AdamW

AdamW is Adam with decoupled weight decay. It applies the weight-decay penalty directly to the parameters, outside the adaptive step, instead of adding an L2 term to the gradient. Loshchilov and Hutter (2017, published at ICLR 2019) showed that this difference matters for adaptive methods, and AdamW is now common for training Transformer models. The family overview is on the [Adaptive Methods](index.md) page, and the method it modifies is [Adam](adam.md).

## Overview

In plain SGD, adding an L2 penalty \(\frac{\lambda}{2}\|\theta\|^2\) to the loss and taking a gradient step is the same as weight decay with factor \(\eta\lambda\). Loshchilov and Hutter observed that this equivalence breaks under Adam. The L2 term enters both of Adam's moment estimates, while decoupled decay bypasses them. This changes the update rule, rather than merely renaming a loss penalty.[^decoupling]

## Key concepts

- **L2 regularisation**: a penalty added to the loss, whose gradient is then scaled by the optimiser.
- **Weight decay**: a shrinkage of the parameters at each step, applied outside the gradient.
- **Decoupling**: applying the decay with its own coefficient \(\lambda\), independent of the adaptive denominator.
- **Hyperparameter tuning**: the paper reports reduced coupling between optimal learning-rate and decay settings in its experiments; this is not a guarantee that every coefficient convention has learning-rate-independent shrinkage.[^decoupling]

## How it works

Let $g_t$ be the task-loss gradient, excluding an L2 penalty. For ordinary AdamW (without AMSGrad), all operations below are elementwise. The bias-corrected moments $\hat m_t$ and $\hat v_t$ are defined as in [Adam](adam.md):[^implementation]

$$
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\qquad
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2,
$$

$$
\theta_t=(1-\eta_t\lambda)\theta_{t-1}
-\eta_t\frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon}.
$$

The shrinkage uses the old parameter $\theta_{t-1}$; the adaptive direction uses moments of the task gradient. In coupled L2-regularised Adam, replace $g_t$ in **both moment recurrences** by $q_t=g_t+\lambda_{\mathrm{L2}}\theta_{t-1}$ and omit the separate shrinkage. Thus L2 changes both the numerator history and the denominator, not just the scaling of an otherwise separate penalty.[^decoupling]

### A first-step example

Take the **constructed values** $\theta_0=(1,10)$, $g_1=(0,0)$, $m_0=v_0=0$, $\eta_1=0.1$, $\beta_1=0.9$, $\beta_2=0.999$ and $\epsilon=10^{-8}$. Use $\lambda=\lambda_{\mathrm{L2}}=0.1$ only to compare the two operations:

| Quantity | AdamW | Adam with coupled L2 |
|---|---|---|
| Input to moments | $(0,0)$ | $(0.1,1)$ |
| Bias-corrected first moment | $(0,0)$ | $(0.1,1)$ |
| Bias-corrected second moment | $(0,0)$ | $(0.01,1)$ |
| New parameters | $(0.99,9.9)$ | Approximately $(0.9,9.9)$ |

AdamW removes the same **fraction** (1%) from both coordinates; coupled Adam's first adaptive step removes approximately 0.1 from each. These are arithmetic examples, not training results or recommended settings. A zero current task gradient does not imply a zero adaptive step when earlier momentum remains; the example explicitly starts with zero state.

### Check the coefficient convention

Here $\eta_t$ multiplies both terms, matching PyTorch's documented convention: the decay-only multiplier is $1-\eta_t\lambda$. Decoupling keeps decay out of the moments; it does **not** make this multiplier independent of the learning rate.[^implementation] Algorithm 2 of the original paper instead writes a schedule multiplier times a base learning rate for the adaptive term, and times its own decay coefficient for shrinkage. Match the full update before transferring a numerical coefficient between conventions.[^decoupling] See [AdamW weight-decay scaling](../weight-norm-dynamics/adamw-weight-decay-scaling.md) for cumulative decay and training-length effects.

[^decoupling]: Loshchilov and Hutter (2019), §2 and Algorithm 2, listed in References.
[^implementation]: PyTorch, *AdamW*, algorithm box, listed in References; checked 2026-12-26.

![Four-stage comparison of L2-regularized Adam and AdamW, highlighting whether weight decay enters the adaptive moments or bypasses them](../../../assets/concept-animations/adamw-decoupled-paths-motion.svg)

*Original animated teaching schematic (CC BY-SA 4.0).* The orange upper path shows **Adam with an L2 penalty**: the regularisation gradient joins the task gradient before the adaptive moments. The teal lower path shows **AdamW**: the adaptive gradient step and direct parameter shrinkage remain separate until the parameter update. The four highlighted phases are a schematic of computational dependencies, **not measured gradients, coefficients or training traces**. Use the MkDocs Play/Pause control (keyboard accessible), or open the [GitHub-readable static comparison](../../../assets/concept-animations/adamw-decoupled-paths-still.svg). The diagram omits bias correction and the detailed moment recurrences; see the [original AdamW paper](https://arxiv.org/abs/1711.05101).

## Key methods

### Decoupled Weight Decay Regularization (Loshchilov & Hutter, 2017/2019)

- **Problem:** for adaptive methods, adding an L2 penalty to the loss is not the same as weight decay. The penalty enters both adaptive moment estimates, rather than acting as direct parameter shrinkage.[^decoupling]
- **Core idea:** apply weight decay directly to the parameters, outside the adaptive step, so the decay factor is decoupled from the gradient scaling.
- **Equation or algorithm:** the update above, with $\lambda$ the decay coefficient in the stated implementation convention.
- **Results:** the abstract reports that decoupled decay substantially improves Adam's generalisation and lets it compete with SGD with momentum on image classification. It gives no specific numbers in the abstract.
- **Limitations:** the paper's evidence comes mainly from image classification, and its advantage on other tasks depends on tuning. AdamW is widely used for Transformer models, where the gain over Adam with L2 regularisation depends on the setup.

## Connections

- [Adam](adam.md) is the optimiser this method modifies.
- [Loss functions and optimisation](../../paradigms/supervised/loss-functions-and-optimization/index.md) explains weight decay as a penalty on the loss.
- [SGD and momentum](../sgd-and-momentum/index.md) is the setting where L2 and weight decay coincide.

## Applications

- Pre-training and fine-tuning of Transformer language models and vision Transformers.
- Default optimiser setting in many open-source training recipes.

## Open questions

- How much of AdamW's advantage over Adam with L2 holds beyond image and language models?
- Is there an automatic rule that sets the decay coefficient from the learning rate?

## References

### Seminal papers

- Loshchilov, I. & Hutter, F. (2019). Decoupled Weight Decay Regularization. ICLR. https://arxiv.org/abs/1711.05101 — Shows that L2 regularisation and weight decay differ under adaptive methods and proposes AdamW.
- Kingma, D. P. & Ba, J. (2015). Adam: A Method for Stochastic Optimization. ICLR. https://arxiv.org/abs/1412.6980 — The base optimiser that AdamW modifies.
- Wilson, A. C., Roelofs, R., Stern, M., Srebro, N. & Recht, B. (2017). The Marginal Value of Adaptive Gradient Methods in Machine Learning. NeurIPS. https://proceedings.neurips.cc/paper_files/paper/2017/hash/81b3833e2504647f9d794f7d7b9bf341-Abstract.html — Shows that adaptive methods can find solutions that generalise worse than SGD, the gap that decoupled decay addresses.

### Surveys and textbooks

- Bottou, L., Curtis, F. E. & Nocedal, J. (2018). Optimization Methods for Large-Scale Machine Learning. *SIAM Review*. https://arxiv.org/abs/1606.04838 — Survey of stochastic gradient methods, including adaptive variants and their trade-offs.
- Goodfellow, I., Bengio, Y. & Courville, A. (2016). *Deep Learning*, Chapter 7 on regularisation. MIT Press. https://www.deeplearningbook.org/ — Textbook treatment of weight decay as a regulariser, free online.

### Official documentation

- PyTorch. *AdamW*, version 2.16 documentation. https://docs.pytorch.org/docs/2.16/generated/torch.optim.AdamW.html — Specifies moment updates and the learning-rate-scaled weight-decay convention used in the worked example.
