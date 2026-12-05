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

## Connections

Replay resembles the sampling used in [active learning](../../active/index.md), where the choice of which examples to keep matters. Episodic memory also appears in [memory-based meta-learning](../../meta-learning/memory-and-model-based/index.md). The same stored-data idea underlies the generalisation discussion in [supervised learning](../../supervised/index.md).

## Applications

Keeping a recognition system current as new product categories are added, updating a speech model for new speakers without losing old ones, and personal assistants that retain earlier user information.

## Open questions

Storing real data raises privacy and storage concerns, and generative replay can drift when the generator forgets. The best selection rule for the memory is still debated, and small memories may not cover the diversity of old tasks.

## References

### Seminal papers

- Rebuffi, Kolesnikov, Sperl & Lampert (2017), "iCaRL: incremental classifier and representation learning", CVPR, [arXiv:1611.07725](https://arxiv.org/abs/1611.07725) — Exemplar replay combined with distillation for class-incremental learning.
- Lopez-Paz & Ranzato (2017), "Gradient episodic memory for continual learning", NeurIPS, [arXiv:1706.08840](https://arxiv.org/abs/1706.08840) — Uses stored examples to constrain updates so that past losses do not increase.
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
