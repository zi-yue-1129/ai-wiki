---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/paradigms/meta-learning/optimisation-based
  - theory/paradigms/transfer/fine-tuning-and-adaptation
  - theory/paradigms/continual/regularisation-based
tags:
  - meta-learning
  - few-shot learning
  - bi-level optimisation
aliases:
  - 模型無關元學習
  - MAML
  - Model-agnostic meta-learning
---

# MAML: Model-Agnostic Meta-Learning

MAML learns an initialisation of a network's parameters so that a few gradient steps on a new task give good performance on that task. It is trained over many small tasks, and its objective scores the parameters after adaptation rather than before. It is the reference method for the [optimisation-based meta-learning](index.md) family.

## Overview

Finn, Abbeel and Levine (2017) presented MAML at ICML 2017 (PMLR 70). The method does not depend on a particular architecture: any model trained by gradient descent with a differentiable loss can be used. The paper applies it to few-shot classification on Omniglot and miniImageNet, to regression on sinusoids, and to reinforcement learning. The change from ordinary training is that the outer update differentiates through the inner adaptation step, so the learned starting point is chosen for how well it adapts.

## Key concepts

- **Task** \(\mathcal T_i\): a small learning problem drawn from a task distribution \(p(\mathcal T)\). Each task has a few examples used for adaptation and other examples used to measure the result.
- **Inner update**: one or more gradient steps on a single task, starting from the shared parameters \(\theta\), with step size \(\alpha\).
- **Meta-objective**: the sum over sampled tasks of the loss after adaptation.
- **Meta-gradient**: the gradient of the meta-objective with respect to \(\theta\). It passes through the inner update, so it contains second derivatives. The paper describes it as "a gradient through a gradient".
- **First-order MAML (FOMAML)**: an approximation that drops the second-derivative terms and uses the gradient at the adapted parameters.

## How it works

For a task \(\mathcal T_i\), one inner step gives adapted parameters

\[
\theta_i' = \theta - \alpha\,\nabla_\theta \mathcal L_{\mathcal T_i}(f_\theta)
\]

The meta-objective is the loss of the adapted parameters, summed over tasks,

\[
\min_\theta \sum_{\mathcal T_i \sim p(\mathcal T)} \mathcal L_{\mathcal T_i}\big(f_{\theta_i'}\big)
\]

and the shared parameters move with a meta step size \(\beta\):

\[
\theta \leftarrow \theta - \beta\,\nabla_\theta \sum_{\mathcal T_i \sim p(\mathcal T)} \mathcal L_{\mathcal T_i}\big(f_{\theta_i'}\big)
\]

Algorithm 1 in the paper repeats these steps. It samples a batch of tasks, computes the adapted parameters for each task from a few examples, and then updates \(\theta\) with the summed meta-gradient. The paper's inner step sizes include \(\alpha = 0.01\) with 5 inner steps in training for miniImageNet, and \(\alpha = 0.4\) with 1 inner step in training for 5-way Omniglot. The paper does not state a meta step size \(\beta\) for every experiment.

### Visual walkthrough: inner and outer loops

![MAML animation: a shared initialisation branches into two task-specific support-set adaptations; query losses then send meta-gradients back toward the shared parameters.](../../../../assets/concept-animations/maml-inner-outer-loop-motion.svg)

[Static four-stage overview for GitHub](../../../../assets/concept-animations/maml-inner-outer-loop-still.svg)

The animation cycles through **task sampling → inner adaptation → query evaluation → meta-gradient**. Both adapted models start from the same initial parameters, but each uses its **own support examples**. The outer objective evaluates separate **query examples** *after* adaptation; its gradient with respect to the shared initialisation differentiates through the inner updates (full MAML). The curved purple feedback arrows summarise this dependency rather than a literal computational graph. The two tasks, geometry and arrows are **schematic, not experimental trajectories or measured gradients**.

On the MkDocs site, use **Play/Pause** to stop the eight-second loop; the linked static overview also works in GitHub Markdown. This original illustration is provided under **CC BY-SA 4.0**. The procedure follows Finn, Abbeel and Levine (2017), cited below.

### Why the inner Jacobian matters

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching diagram">
  <img data-source-asset-urls src="../../../../assets/concept-animations/maml-chain-rule-sign-still.svg" data-motion-src="../../../../assets/concept-animations/maml-chain-rule-sign-motion.svg" data-still-src="../../../../assets/concept-animations/maml-chain-rule-sign-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A scalar inner step moves theta from 0 to -3. The query gradient +1 multiplied by the inner Jacobian -0.5 gives a full meta-gradient -0.5; with outer step size 1, full MAML moves to +0.5 while FOMAML moves to -1.">
</div>

For one inner step with support loss $L_S$ and query loss $L_Q$, the chain rule gives

$
\nabla_\theta L_Q(\theta')=(I-\alpha H_S(\theta))^\top\nabla_{\theta'}L_Q(\theta'),\qquad H_S=\nabla_\theta^2 L_S.
$

Full MAML uses this Jacobian factor, while first-order MAML approximates it by the identity (Finn et al., 2017; Nichol et al., 2018). In the scalar teaching example, take $L_S(\theta)=(\theta+2)^2$, $L_Q(u)=(u+4)^2/2$, $\theta=0$ and $\alpha=0.75$. The support gradient is 4 and the adapted parameter is $\theta'=-3$. The query gradient is +1; the inner Jacobian is $1-0.75(2)=-0.5$. Thus the exact meta-gradient is -0.5 but the first-order approximation is +1. With an illustrative outer step size $\beta=1$, the next shared parameters are +0.5 and -1, respectively. The two arrows show outer updates, not the inner trajectory. This deliberately chosen curvature and step size show a possible sign reversal, not a claim that FOMAML generally fails.

*Original teaching animation, CC BY-SA 4.0. On the website use Play/Pause (Enter or Space on the button). Values are constructed, not measured model gradients. [GitHub-readable still](../../../../assets/concept-animations/maml-chain-rule-sign-still.svg).*

### The optimum can change after adaptation

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching diagram">
  <img data-source-asset-urls src="../../../../assets/concept-animations/maml-post-adaptation-objective-still.svg" data-motion-src="../../../../assets/concept-animations/maml-post-adaptation-objective-motion.svg" data-still-src="../../../../assets/concept-animations/maml-post-adaptation-objective-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two quadratic loss curves plotted against the same initial parameter. The pre-adaptation minimum is +1 and the post-adaptation minimum is -1; orange markers scan the same initial parameter on both curves.">
</div>

Consider two equally weighted tasks whose illustrative support and query loss functions share the same quadratic form, $L_A(\theta)=(\theta+2)^2/2$ and $L_B(\theta)=3(\theta-2)^2/2$. This idealisation does not require reusing support examples as queries. Before adaptation their summed loss is minimised at $\theta=1$. With a single inner step of size $\alpha=0.25$, the residuals relative to the task optima are scaled by $1-\alpha h_i$ (0.75 and 0.25 for curvatures 1 and 3). The post-adaptation objective is

$
L_{\mathrm{meta}}(\theta)=\tfrac12[0.5625(\theta+2)^2+0.1875(\theta-2)^2].
$

Its minimum is at $\theta=-1$. The post-adaptation summed losses at initialisations +1 and -1 are 2.625 and 1.125, respectively. Follow the orange markers: both scan the same initial parameter, not a gradient-descent trajectory. The vertical axes have different scales; compare their numerical labels. The shift illustrates why minimising the loss *after* adaptation can select a different initialisation from minimising the original task losses, as in the MAML objective (Finn et al., 2017).

*Original teaching animation, CC BY-SA 4.0. On the website use Play/Pause (Enter or Space on the button). These are artificial quadratic losses, not benchmark results. [GitHub-readable still](../../../../assets/concept-animations/maml-post-adaptation-objective-still.svg).*

### Multiple inner steps: reverse-mode Jacobian order

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching diagram">
  <img data-source-asset-urls src="../../../../assets/concept-animations/maml-jacobian-order-still.svg" data-motion-src="../../../../assets/concept-animations/maml-jacobian-order-motion.svg" data-still-src="../../../../assets/concept-animations/maml-jacobian-order-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="The query gradient (2, 0) passes through the second inner-step Jacobian transpose to become (1, 1), then through the first to become (0.5, 1). Reversing their order gives (0.5, 0.5).">
</div>


Let $\theta_0$ be the initial parameters, $\theta_{k+1}=\theta_k-\alpha\nabla L_{S_k}(\theta_k)$, and $J_k=I-\alpha H_{S_k}(\theta_k)$. With two steps and query gradient $g_2=\nabla_{\theta_2}L_Q$, reverse-mode differentiation computes

$
g_0=J_0^\top J_1^\top g_2.
$

For a constructed two-dimensional example, take $J_0=\begin{pmatrix}0.5&0\\0&1\end{pmatrix}$, $J_1=\begin{pmatrix}0.5&0.5\\0.5&0.5\end{pmatrix}$, and $g_2=(2,0)^\top$. The successive support losses may be different minibatch quadratics: for $\alpha=1$, their Hessians are $I-J_0$ and $I-J_1$, both positive semidefinite. Follow the arrows from right to left: $J_1^\top g_2=(1,1)^\top$, then $J_0^\top(1,1)^\top=(0.5,1)^\top$. Reversing the multiplication order gives $(0.5,0.5)^\top$ instead. Matrix factors generally do not commute, even when each is symmetric. This extends the chain rule through the inner steps of MAML (Finn et al., 2017); the plotted vectors share a common scale and are gradients, not parameter trajectories.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Enter or Space when focused). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/maml-jacobian-order-still.svg).*

### Additional inner steps need not improve query loss

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching diagram">
  <img data-source-asset-urls src="../../../../assets/concept-animations/maml-inner-step-overfit-still.svg" data-motion-src="../../../../assets/concept-animations/maml-inner-step-overfit-motion.svg" data-still-src="../../../../assets/concept-animations/maml-inner-step-overfit-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two loss plots against inner step. Support loss decreases from 2 to 0.03125; query loss decreases from 0.5 to zero at step one and rises to 0.28125 by step three. The vertical scales differ.">
</div>


In a scalar example, start at $\theta_0=0$ and use support loss $L_S(\theta)=(\theta-2)^2/2$, query loss $L_Q(\theta)=(\theta-1)^2/2$, and $\alpha=0.5$. The support-gradient update gives $\theta_{k+1}=(\theta_k+2)/2$. The two plots reveal successive **discrete** inner steps, with different vertical scales:

| Inner step | Parameter | Support loss | Query loss |
|---:|---:|---:|---:|
| 0 | 0 | 2 | 0.5 |
| 1 | 1 | 0.5 | 0 |
| 2 | 1.5 | 0.125 | 0.125 |
| 3 | 1.75 | 0.03125 | 0.28125 |

The support loss decreases monotonically while the query loss increases after step one. This counterexample illustrates a mismatch between support and query objectives, not a universal claim about additional adaptation steps. MAML optimises the query loss after a specified adaptation procedure; changing the number of steps changes that objective. Select adaptation hyperparameters on meta-validation tasks, not by consulting held-out test query labels.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Enter or Space when focused). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/maml-inner-step-overfit-still.svg).*

## Key methods

### Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks (Finn, Abbeel & Levine, 2017)

- **Problem:** deep networks need many examples to learn a new task, while few-shot learning provides only a handful. The paper asks for an initialisation from which a new task can be learned in a few gradient steps.
- **Core idea:** train the shared initialisation across many tasks, scoring each candidate by its loss after a few gradient steps on each task. The learned initialisation is sensitive to the task, so a small gradient step gives a large improvement.
- **Equation or algorithm:** the inner update, the meta-objective and Algorithm 1, as above. The first-order variant, FOMAML, drops the second derivatives.
- **Results:**
  - Omniglot, convolutional network (Table 1): 5-way accuracy 98.7 ± 0.4% at 1 shot and 99.9 ± 0.1% at 5 shots. 20-way accuracy 95.8 ± 0.3% at 1 shot and 98.9 ± 0.2% at 5 shots.
  - miniImageNet, 5-way (Table 1): 48.70 ± 1.84% at 1 shot and 63.11 ± 0.92% at 5 shots. A fine-tuning baseline reaches 28.86 ± 0.54% and 49.79 ± 0.79%. FOMAML reaches 48.07 ± 1.75% and 63.15 ± 0.91%, which is nearly the same as full MAML.
  - Sinusoid regression, 5 shots (Table 2): the mean squared error is 0.67 after one gradient step and 0.35 after 10 steps. The best baseline in that table, pre-training on all tasks, reaches 2.41 and 2.19.
  - The paper notes that the Omniglot comparisons "may not be strictly comparable" with earlier work, because the earlier data splits were not available.
- **Limitations:** the paper has no dedicated limitations section. In the text, the authors say that "a significant computational expense in MAML comes from the use of second derivatives". On-policy reinforcement learning also needs fresh samples from the current policy at every adaptation step. Results depend on the inner step size and the number of inner steps, which differ between experiments and between training and testing.

## Connections

- The wider family, including Reptile and latent embedding optimisation, is on the [Optimisation-based Meta-learning](index.md) page.
- Metric-based methods, such as matching networks, are compared with MAML on Omniglot. They are on the [Metric-based Meta-learning](../metric-based/index.md) page.
- The inner loop is the same operation as [fine-tuning](../../transfer/fine-tuning-and-adaptation/index.md), but MAML learns the starting point for that operation. The fine-tuning baseline in the miniImageNet table is well behind MAML at 1 shot (28.86% against 48.70%).
- Memory-based meta-learners are on the [Memory and model-based](../memory-and-model-based/index.md) page.
- Continual learning uses similar parameter-space ideas but aims to avoid forgetting. See [regularisation-based continual learning](../../continual/regularisation-based/index.md) and [EWC](../../continual/regularisation-based/ewc.md).

## Open questions

- Second-order gradients are costly. First-order approximations keep most of the accuracy on miniImageNet, but when do they fail?
- The inner step size and number of steps matter. Can they be learned reliably across very different tasks?
- Probabilistic and latent-space extensions, such as probabilistic MAML and latent embedding optimisation, address uncertainty and scale. How do they compare on the same benchmarks?

## References

### Seminal papers

- Finn, C., Abbeel, P. & Levine, S. (2017). Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks. ICML (PMLR 70). https://arxiv.org/abs/1703.03400 — Introduces MAML and reports the Omniglot and miniImageNet results used on this page.
- Nichol, A., Achiam, J. & Schulman, J. (2018). On First-Order Meta-Learning Algorithms. arXiv:1803.02999. https://arxiv.org/abs/1803.02999 — Analyses first-order MAML and introduces Reptile.
- Rusu, A. A. et al. (2018). Meta-Learning with Latent Embedding Optimization. arXiv:1807.05960. https://arxiv.org/abs/1807.05960 — Performs gradient-based adaptation in a learned low-dimensional latent space instead of the raw parameter space.
- Finn, C., Xu, K. & Levine, S. (2018). Probabilistic Model-Agnostic Meta-Learning. arXiv:1806.02817. https://arxiv.org/abs/1806.02817 — Places a distribution over the initialisation, so that adaptation can sample plausible models for ambiguous tasks.
- Antoniou, A., Edwards, H. & Storkey, A. (2018). How to train your MAML. arXiv:1810.09502. https://arxiv.org/abs/1810.09502 — Lists changes that make MAML training more stable and cheaper.

### Surveys and textbooks

- Hospedales, T. et al. (2020). Meta-Learning in Neural Networks: A Survey. arXiv:2004.05439. https://arxiv.org/abs/2004.05439 — Surveys meta-learning and places gradient-based methods among the other families.
