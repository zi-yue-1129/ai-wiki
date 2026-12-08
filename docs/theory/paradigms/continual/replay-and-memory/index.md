---
related:
- theory/paradigms/active/index.md
- theory/paradigms/meta-learning/memory-and-model-based/index.md
tags:
  - continual learning
  - experience replay
  - episodic memory
---

# Replay and Memory-based Continual Learning

Replay methods keep some information about earlier tasks and mix it into training on new tasks. The stored information can be a small set of real past examples, a learned generator that produces pseudo-examples, or constraints derived from past gradients. Replay is among the most effective ways to reduce forgetting, but it needs memory or a generator.

## Overview

A typical replay learner holds a memory buffer, fills it with examples from earlier tasks, and trains on a mixture of the current data and the buffer. Choices that matter include how examples are selected for the buffer, how many are stored, and whether the stored examples are used as training data or as constraints.

## Main approaches

- **Exemplar replay**: store a fixed number of real examples per class and use them with a distillation loss, as in iCaRL.
- **Gradient constraints**: store examples and use them to check that an update does not increase their loss, as in gradient episodic memory.
- **Tiny episodic memory**: use only a few stored examples per task with simple experience replay, which often matches more complicated methods.
- **Generative replay**: train a generative model to produce pseudo-examples of earlier tasks, which avoids storing real data.

- **[Dark Experience Replay (DER / DER++)](der.md)**: replay historical logits, optionally adding supervised replay of true labels.

## Reservoir sampling: replacement and rejection

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/reservoir-stream-update-still.svg" data-motion-src="../../../../assets/concept-animations/reservoir-stream-update-motion.svg" data-still-src="../../../../assets/concept-animations/reservoir-stream-update-still.svg" width="640" height="360" alt="A three-slot buffer starts with A, B, C. Draw two at arrival four replaces B with D; draw five at arrival five rejects E. The final buffer is A, D, C." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/reservoir-stream-update-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed example, not measured model statistics.

A fixed-capacity reservoir keeps a uniform sample of the stream prefix without requiring its final length.[^reservoir] Fill the first $K$ slots, then at arrival $t>K$ draw an independent uniform integer $j\in\{1,\dots,t\}$. Replace slot $j$ if $j\le K$; otherwise discard the arrival. Count every arrival, including rejected ones. For $K=3$, the animation fixes one possible sequence of draws: $j=2$ at $t=4$ replaces B with D, and $j=5$ at $t=5$ rejects E. The final buffer is A, D, C; the chosen draws are illustrative, not repeated random trials.

The new item is accepted with probability $K/t$. Each already stored item is removed with conditional probability $1/t$. By induction, each earlier item has marginal inclusion probability

$$
\frac{K}{t-1}\left(1-\frac1t\right)=\frac Kt.
$$

The new item also has inclusion probability $K/t$. This is uniform over item identities, not over classes or tasks. The full reservoir is a uniform subset of size $K$ (without replacement); its inclusion indicators are generally dependent.

## Reservoir sampling: uniform items versus class balance

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/reservoir-class-mass-still.svg" data-motion-src="../../../../assets/concept-animations/reservoir-class-mass-motion.svg" data-still-src="../../../../assets/concept-animations/reservoir-class-mass-still.svg" width="640" height="360" alt="The stream grows from A, A, B to A, A, B, A, A, A. Expected class B count falls from one to one half and its retention probability falls from 100 to 50 percent." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/reservoir-class-mass-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed example, not measured model statistics.

Let $N_c(t)$ count arrivals in class $c$ among the first $t$ examples. With $t\ge K$, linearity of expectation gives

$$
\mathbb E[C_c(t)]=K\frac{N_c(t)}t,
\qquad
\Pr(C_c(t)=0)=\frac{\binom{t-N_c(t)}K}{\binom tK},
$$

where the numerator is zero if fewer than $K$ non-class-$c$ items exist. The orange segment depicts the expected number of B items, not a fractional stored example. Initially the stream is A, A, B, then three more A items arrive. With $K=3$, B is unique, so its expected count equals its inclusion probability $3/t$: 1, 0.75, 0.6 and 0.5. At six arrivals there is a 50% chance the buffer contains no B, even though all six item identities have equal inclusion probability. Bar widths interpolate between exact discrete arrival states only for visual clarity.

Reservoir sampling preserves the empirical stream distribution in expectation, not balanced class counts, equal task retention, or an unbiased estimate conditional on a particular realized buffer. Class-balanced storage or replay reweighting are different policy choices and may need class labels and a separately specified training objective.

## Generative replay: use a previous snapshot

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/dgr-snapshot-flow-still.svg" data-motion-src="../../../../assets/concept-animations/dgr-snapshot-flow-motion.svg" data-still-src="../../../../assets/concept-animations/dgr-snapshot-flow-still.svg" width="640" height="360" alt="The previous generator supplies replay inputs to the previous solver and current generator; the previous solver supplies matching replay targets. Real inputs train the current generator and labelled real pairs train the current solver." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/dgr-snapshot-flow-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic process and constructed values, not measured model statistics.


Deep generative replay separates the generation of past-like inputs from the prediction of their targets.[^dgr] At task $t$, keep a fixed snapshot of the previous generator $G_{t-1}$ and solver $S_{t-1}$ during the new training stage. Blue tokens trace $x'\sim G_{t-1}$ to the previous solver and current generator; the orange token traces the corresponding target $y'=S_{t-1}(x')$ to the current solver. Green tokens carry real inputs $x$ to the generator and labelled pairs $(x,y)$ to the solver.

With new-task weight $r_t$, the solver objective is

$$
r_t\,\mathbb E_{(x,y)\sim D_t}\ell(S_t(x),y)
+(1-r_t)\,\mathbb E_{x'\sim G_{t-1}}\ell(S_t(x'),S_{t-1}(x')).
$$

The current generator learns the mixed input distribution, while the solver learns from real and replayed input–target pairs. The arrows describe training data dependencies, not direct parameter copies or a required ordering of optimizer steps. A replay target must correspond to its generated input, not the current solver's prediction. Replacing stored real examples with a generator does not guarantee privacy or complete coverage.

## Generative replay: recursive task weighting

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/dgr-task-mixture-still.svg" data-motion-src="../../../../assets/concept-animations/dgr-task-mixture-motion.svg" data-still-src="../../../../assets/concept-animations/dgr-task-mixture-still.svg" width="640" height="360" alt="Four tasks A to D: fixed new weight one half reduces the first task weight from 100 to 50, 25 and 12.5 percent; weight one over task count instead gives 100, 50, 33.3 and 25 percent." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/dgr-task-mixture-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic process and constructed values, not measured model statistics.


Even a perfect generator of the previous **mixture** need not yield uniform weights over earlier tasks. Consider disjoint task identities A–D, one new task per stage, and an idealized generator that exactly reproduces the preceding training distribution. Let $w_{i,t}$ denote the weight of task $i$ after stage $t$:

$$
w_{i,t}=(1-r_t)w_{i,t-1}\quad(i<t),
\qquad w_{t,t}=r_t,\qquad w_{1,1}=1.
$$

The upper row uses $r_t=1/2$ for $t\ge2$: the new segment takes half of the bar and older segments shrink proportionally. The first task's weights are 1, 0.5, 0.25 and 0.125. The lower row chooses $r_t=1/t$, making every task weight $1/t$ by induction. Each new column animates redistribution of the preceding mixture before revealing the endpoint percentage. Intermediate widths interpolate for readability, not a training trajectory.

These are exact constructed mixture weights under ideal reproduction and the chosen mixing policy, not measured sample counts, solver accuracy, generator quality, or a universally optimal replay schedule. Generator errors and finite sampling can further distort the mixture; task-balanced weighting does not guarantee equal retention.

## Gradient constraints: per-task versus averaged projection

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/gem-task-projection-still.svg" data-motion-src="../../../../assets/concept-animations/gem-task-projection-motion.svg" data-still-src="../../../../assets/concept-animations/gem-task-projection-still.svg" width="640" height="360" alt="The input gradient (-2,1) moves to (0,1), the closest point satisfying both old-task constraints. Both endpoint dot products are nonnegative." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/gem-task-projection-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.


Gradient Episodic Memory (GEM) uses gradients $g_k$ of losses on earlier task memories to constrain the current gradient $g$.[^gem-projection] For a plain SGD step $\theta'=\theta-\eta z$, the first-order loss change of old task $k$ is $-\eta g_k^\top z$. Thus GEM's local projection problem is

$$
\min_z \tfrac12\|z-g\|_2^2,\qquad g_k^\top z\geq 0\quad\text{for every old task }k.
$$

In the two-dimensional example, $g=(-2,1)$, $g_A=(1,0)$, and $g_B=(0,1)$. Writing $z=(u,v)$, the green region is the intersection $u\geq0,\ v\geq0$. The orange dashed arrow is the original gradient. The blue arrow moves to the nearest feasible point $g^*=(0,1)$, giving dot products 0 and 1. The animation interpolates the projection displacement for explanation, not the iterations of a quadratic-program solver. Its right panel always shows the endpoint, not intermediate values.

This is the basic projection without a positive-transfer bias. The first-order constraints apply to stored-memory losses and plain SGD direction; finite steps, higher-order terms, momentum or a nonrepresentative memory can invalidate a guarantee of actual non-increase. A zero dot product only cancels the linear term.

### Averaged Gradient Episodic Memory (A-GEM)

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/agem-average-projection-still.svg" data-motion-src="../../../../assets/concept-animations/agem-average-projection-motion.svg" data-still-src="../../../../assets/concept-animations/agem-average-projection-still.svg" width="640" height="360" alt="The same gradient projects to (-1.5,1.5) on the average constraint boundary; task A has dot product -1.5 while task B has 1.5 and their mean is zero." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/agem-average-projection-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.


A-GEM instead uses one reference gradient $g_{\rm ref}$ from a sampled memory batch, rather than computing and constraining every old task separately.[^agem-projection] If $g^\top g_{\rm ref}<0$ and $g_{\rm ref}\ne0$, the closest feasible gradient is

$$
g^*=g-\frac{g^\top g_{\rm ref}}{\|g_{\rm ref}\|^2}g_{\rm ref}.
$$

Otherwise no projection is needed. For an illustrative equally weighted reference $g_{\rm ref}=(g_A+g_B)/2=(0.5,0.5)$, the feasible region expands to $u+v\geq0$. The same input gradient projects to $(-1.5,1.5)$. Its mean dot product is zero, but its dot product with $g_A$ is negative: task A's stored loss has a positive first-order change $1.5\eta$, balanced by task B's negative change $-1.5\eta$. The animation shows this orthogonal displacement and the endpoint dot products.

A-GEM reduces the need for separate memory gradients and a multi-constraint quadratic program. The example isolates the weaker average constraint, not an empirical claim that A-GEM necessarily forgets more. The actual sampled reference need not assign equal weights to tasks.

### GEM: finite steps and curvature

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/gem-finite-step-curvature-still.svg" data-motion-src="../../../../assets/concept-animations/gem-finite-step-curvature-motion.svg" data-still-src="../../../../assets/concept-animations/gem-finite-step-curvature-still.svg" width="640" height="360" alt="A tangent step leaves the initial circular loss contour; the exact quadratic loss increase reaches 1.125 at step size 1.5 while the linear prediction remains zero." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/gem-finite-step-curvature-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

The local GEM constraint is first-order.[^gem-projection] For a constructed old memory loss $L_A(\theta)=\frac12(\theta_1^2+\theta_2^2)$ at $\theta=(1,0)$, take a feasible gradient $z=(0,1)$, so $\nabla L_A^\top z=0$. For plain SGD the exact change is

$$
L_A((1,-\eta))-L_A((1,0))=\frac{\eta^2}{2}.
$$

The left marker follows the tangent step away from the initial contour; the right marker follows the exact increase (orange) while the first-order prediction stays zero (green). At $\eta=1.5$, the exact increase is 1.125. The scan varies the size of one step from the same anchor, not successive training steps. For a general twice-differentiable loss the quadratic term is locally $\frac{\eta^2}{2}z^\top H_A z$; its sign is not universally positive. This counterexample concerns the basic local constraint and does not measure GEM's empirical retention.

### A-GEM: cancellation in the reference gradient

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/agem-reference-cancellation-still.svg" data-motion-src="../../../../assets/concept-animations/agem-reference-cancellation-motion.svg" data-still-src="../../../../assets/concept-animations/agem-reference-cancellation-still.svg" width="640" height="360" alt="As the share of task A grows from one quarter to three quarters, opposing gradients +1 and -1 cancel at one half. The projected positive gradient switches from zero to +1 at that threshold." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/agem-reference-cancellation-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

For the sampled reference formulation of A-GEM,[^agem-projection] consider a scalar gradient $g=+1$ and two groups of memory examples with fixed mean gradients $g_A=+1$ and $g_B=-1$. If group A has fraction $p$ of a mean-reduced reference batch, then

$$
g_{\rm ref}=p-(1-p)=2p-1,\qquad
g^*=\begin{cases}0&p<1/2\\1&p\geq 1/2.\end{cases}
$$

The blue and orange widths represent group fractions. The purple dot tracks the reference gradient, and the green dot switches discretely when the conflict disappears. The static preview depicts exact cancellation at $p=1/2$: the inequality $g_{\rm ref}z\geq0$ imposes no constraint and the nearest feasible gradient is the input itself. Do not divide by a zero squared norm. At that point the first-order change for group B is $+\eta$, although the reference gradient is zero. Per-task GEM with both opposing gradients would require $z=0$. This is a fixed scalar counterexample, not a claim that cancellation is frequent or that a numerically tiny reference should always be treated as zero. Real sampled batches are discrete; the continuous fraction sweep illustrates the limiting weighted mixture, not a training trajectory.

## Connections

Replay resembles the sampling used in [active learning](../../active/index.md), where the choice of which examples to keep matters. Episodic memory also appears in [memory-based meta-learning](../../meta-learning/memory-and-model-based/index.md). The same stored-data idea underlies the generalisation discussion in [supervised learning](../../supervised/index.md).

## Applications

Keeping a recognition system current as new product categories are added, updating a speech model for new speakers without losing old ones, and personal assistants that retain earlier user information.

## Open questions

Storing real data raises privacy and storage concerns, and generative replay can drift when the generator forgets. The best selection rule for the memory is still debated, and small memories may not cover the diversity of old tasks.

## References

### Seminal papers

- Vitter, J. S. (1985), *Random sampling with a reservoir*, ACM Transactions on Mathematical Software, https://doi.org/10.1145/3147.3165 — Develops one-pass reservoir sampling and faster skip-based algorithms for uniform samples.

- Rebuffi, Kolesnikov, Sperl & Lampert (2017), "iCaRL: incremental classifier and representation learning", CVPR, [arXiv:1611.07725](https://arxiv.org/abs/1611.07725) — Exemplar replay combined with distillation for class-incremental learning.
- Lopez-Paz & Ranzato (2017), "Gradient episodic memory for continual learning", NeurIPS, [arXiv:1706.08840](https://arxiv.org/abs/1706.08840) — Uses stored examples to constrain updates so that past losses do not increase.
- Chaudhry, Ranzato, Rohrbach & Elhoseiny (2019), *Efficient Lifelong Learning with A-GEM*, ICLR, https://arxiv.org/abs/1812.00420 — Replaces per-task gradient constraints with a sampled memory reference gradient to reduce computation.
- Chaudhry et al. (2019), "On tiny episodic memories in continual learning", ICLR, [arXiv:1902.10486](https://arxiv.org/abs/1902.10486) — Shows that very small episodic memories with simple replay are strong baselines.
- Shin, Lee, Kim & Kim (2017), "Continual learning with deep generative replay", NeurIPS, [arXiv:1705.08690](https://arxiv.org/abs/1705.08690) — Generates pseudo-examples of earlier tasks with a generative model instead of storing data.

### Surveys and textbooks

- De Lange et al. (2021), "A continual learning survey: defying forgetting in classification tasks", IEEE TPAMI, [arXiv:1909.08383](https://arxiv.org/abs/1909.08383) — Survey and comparison that includes replay methods under a common protocol.

### Lectures and videos

No further entries for this page.

### Articles and documentation

No further entries for this page.

## Further reading

- Robins (1995), "Catastrophic forgetting, rehearsal and pseudorehearsal", *Connection Science* 7. https://doi.org/10.1080/09540099550039318 — Introduces pseudorehearsal, which replays items generated by the network instead of stored data.

[^dgr]: Shin, H., Lee, J. K., Kim, J. & Kim, J. (2017). Continual Learning with Deep Generative Replay. NeurIPS. https://arxiv.org/abs/1705.08690 — Section 3.1 defines the previous scholar and mixed training objective.

[^gem-projection]: Lopez-Paz & Ranzato (2017), Gradient Episodic Memory for Continual Learning. https://arxiv.org/abs/1706.08840 — Section 3 describes local gradient constraints and Euclidean projection.

[^agem-projection]: Chaudhry et al. (2019), Efficient Lifelong Learning with A-GEM. https://arxiv.org/abs/1812.00420 — Section 4 derives the sampled reference gradient and projection.

[^reservoir]: NIST Dictionary of Algorithms and Data Structures, *reservoir sampling*. https://xlinux.nist.gov/dads/HTML/reservoirSampling.html — Defines the uniform integer draw, slot replacement and uniform subset property.
