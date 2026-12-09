---
status: complete
last_reviewed: 2026-10-28
related:
  - society/interpretability
tags:
  - interpretability
  - probing
  - controls
aliases:
  - 控制任務
  - 選擇性
  - Control tasks
  - Selectivity
---

# Control tasks and selectivity

!!! info "Part of Probing classifiers"
    This method page belongs to [Probing classifiers and representation analysis](probing.md). It explains the method in detail; the parent page compares it with the other probing methods.

A control task is a probing task whose labels are random, assigned per word type, so that only the probe itself can learn them. Selectivity is the probe's accuracy on the real linguistic task minus its accuracy on the control task. Hewitt and Liang (2019) proposed both so that a high probe score can be read as evidence of what the representation encodes, rather than of what the probe can memorise.

## Problem

A probe that scores well on a linguistic task may have learned the task, or it may have memorised information from a flexible classifier. Accuracy alone does not separate the two. The problem is to measure how much of the probe's score comes from the representation.

## Core idea

Build a control task by giving every word type a random output label. A representation that encodes the linguistic property should score high on the real task and low on the control task. A probe that scores high on both demonstrates capacity to memorise control labels; its real-task accuracy alone is therefore weak evidence of readily decodable linguistic information. Selectivity records the gap between the two scores.

## Equation

For a linguistic task $T$ and its control $C$, the selectivity of a probe is

$$
\mathrm{Sel} = \mathrm{Acc}_T - \mathrm{Acc}_C.
$$

Probes are compared by selectivity rather than by raw accuracy, which places each result in the context of the probe's capacity.

### Visual walkthrough: accuracy versus selectivity

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/probe-control-selectivity-still.svg" width="640" data-motion-src="../../assets/concept-animations/probe-control-selectivity-motion.svg" data-still-src="../../assets/concept-animations/probe-control-selectivity-still.svg" alt="Two probes each get nine of ten real-task predictions correct, but only three versus eight control-task predictions correct, yielding gaps of 60 and 10 percentage points.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0.* The animation reveals correctness one evaluation example at a time, with a check for a correct prediction and a cross for an error. Both probes obtain 9/10 on the real task. Probe A gets 3/10 on the control and probe B gets 8/10, giving selectivity of 60 and 10 percentage points, respectively. The control labels are assigned randomly **once per word type** and held fixed across occurrences and splits; they are not redrawn for each token. These hypothetical prediction outcomes illustrate scoring, not probe training, and do not imply that a high control score rules out linguistic information in the representation. Compare probes on matched evaluation splits and interpret the gap alongside the two accuracies.

On the MkDocs site, use **Play/Pause**; pausing shows the complete still. A [GitHub-readable static preview](../../assets/concept-animations/probe-control-selectivity-still.svg) is also available. Scroll horizontally on narrow screens. All values are illustrative, **not measured model outputs**.

## Results

Hewitt and Liang argue that selectivity places linguistic task accuracy in context with a probe's capacity to memorise word-type labels. They report that probes with high accuracy on linguistic tasks can also memorise the random word-type labels of control tasks, so accuracy alone overstates what a representation contains. With default settings, the MLP probes were less selective than linear probes. For part-of-speech tagging, the linear probe reached selectivity 26.0 against 4.5 for a one-hidden-layer MLP, with similar linguistic accuracy (97.2 against 97.3).

## Limitations

- **Design dependence.** The control task must be built carefully, because a poorly designed control can be too easy or too hard for the probe.
- **Probe family.** Selectivity depends on the probe family being compared, so the same representation can receive different scores under different families.
- **Scope.** Selectivity says whether the probe reads a property beyond memorisation; it does not show that the model uses the property.

## Connections

Control tasks are a check on [linear probes](linear-probes.md), and they are needed whenever probe accuracy is used as evidence in [representational similarity analysis](representational-similarity-analysis.md) or other representation studies. The probing family as a whole is described in [probing classifiers](probing.md). A control only tells whether a probe reads information; whether the model uses that information is a question for interventions, as in [mechanistic interpretability](mechanistic-interpretability.md).

## Applications

- Reporting selectivity alongside accuracy when publishing a probing result, so readers can judge the probe.
- Choosing a probe capacity for a study by checking how much memorisation each capacity allows.
- Auditing a model's representations before using them as features for a downstream task.

## Open questions

- How should a control task be designed for images, audio or other non-text inputs?
- Is there a principled way to choose the probe capacity that makes selectivity meaningful?
- How often do published probing results change once selectivity is reported?

## References

### Seminal papers

- Hewitt, J. & Liang, P. (2019). Designing and Interpreting Probes with Control Tasks. *Proceedings of EMNLP-IJCNLP 2019*. https://doi.org/10.18653/v1/D19-1275 — Introduces control tasks and selectivity to separate probe memorisation from encoded information.
- Alain, G. & Bengio, Y. (2016). Understanding intermediate layers using linear classifier probes. arXiv:1610.01644. https://arxiv.org/abs/1610.01644 — The linear-probe method on which control tasks are built.
- Hewitt, J. & Manning, C. D. (2019). A Structural Probe for Finding Syntax in Word Representations. *Proceedings of NAACL-HLT 2019*. https://doi.org/10.18653/v1/N19-1419 — A probing study that reports on syntactic structure in contextual embeddings.

### Surveys and textbooks

- Belinkov, Y. (2022). Probing Classifiers: Promises, Shortcomings, and Advances. *Computational Linguistics*, 48(1), 207–219. https://doi.org/10.1162/coli_a_00422 — Reviews probing methods, including the design of controls, and their limitations.
- Li, K. et al. (2023). Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task. *Proceedings of ICLR 2023*. https://arxiv.org/abs/2210.13382 — Pairs a probe with interventions, a different check on what a representation is used for.
