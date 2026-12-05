---
related:
- theory/paradigms/transfer/fine-tuning-and-adaptation/index.md
- theory/paradigms/meta-learning/index.md
tags:
  - continual learning
  - progressive networks
  - network expansion
---

# Architecture-based Continual Learning

Architecture-based methods change the network itself as tasks arrive. They can add new capacity for new tasks, dedicate parts of a fixed network to each task, or grow the network only when needed. Protecting old parameters and restoring compatible task-specific paths and state can prevent later updates from changing previously retained functions.

## Overview

There are two broad options. Fixed-capacity methods assign subsets of parameters to tasks, for example by pruning and reusing the freed weights. Expanding methods add new units or whole columns for each task and connect them to the old ones, with the old parameters left unchanged. Both need a way to decide which task a given input belongs to, unless tasks are known at test time.

## Main methods

- **[Progressive networks](progressive-networks.md)**: add a trainable column per task with lateral feature transfer from frozen earlier columns.
- **[PackNet](packnet.md)**: iteratively prunes and retrains a shared network, freezes retained weights, and restores task-specific masks for inference.
- **[Dynamically expandable networks](dynamically-expandable-networks.md)**: selectively retrain existing features, expand when the loss threshold is exceeded, and duplicate units with excessive weight drift.

## Connections

Expanding networks reuse the representation transfer of [fine-tuning](../../transfer/fine-tuning-and-adaptation/index.md), and they are related to the modular ideas in [meta-learning](../../meta-learning/index.md). Unlike [regularisation-based](../regularisation-based/index.md) methods, parameter isolation directly restricts which weights may change, but capacity and plasticity still trade off.

## Applications

Multi-task robot controllers that add skills over time, mobile apps that add features without retraining old ones, and vision systems that must support new object categories without losing old accuracy.

## Open questions

Models grow over time, which raises memory and inference costs. Task identity is often needed at test time, and it is unclear how to route inputs to the right part of a shared network when it is not given.

## References

### Seminal papers

- Rusu et al. (2016), "Progressive neural networks", [arXiv:1606.04671](https://arxiv.org/abs/1606.04671) — Adds a new column for each task with lateral connections to frozen earlier columns.
- Mallya & Lazebnik (2018), "PackNet: adding multiple tasks to a single network by iterative pruning", CVPR, [arXiv:1711.05769](https://arxiv.org/abs/1711.05769) — Prunes and freezes weights per task, so that many tasks share one network.
- Yoon, Yang, Lee & Hwang (2018), "Lifelong learning with dynamically expandable networks", ICLR, [arXiv:1708.01547](https://arxiv.org/abs/1708.01547) — Adds neurons only when the current capacity is insufficient for a new task.

### Surveys and textbooks

- Parisi, Kemker, Part, Kanan & Wermter (2019), "Continual lifelong learning with neural networks: a review", Neural Networks, [arXiv:1802.07569](https://arxiv.org/abs/1802.07569) — Review that groups architecture-based methods with the other families.
- De Lange et al. (2021), "A continual learning survey: defying forgetting in classification tasks", IEEE TPAMI, [arXiv:1909.08383](https://arxiv.org/abs/1909.08383) — Survey that compares architecture-based methods under a common protocol.

### Lectures and videos

No further entries for this page.

### Articles and documentation

No further entries for this page.

## Further reading

- Serra, Suris, Miron & Karatzoglou (2018), "Overcoming catastrophic forgetting with hard attention to the task", ICML. https://proceedings.mlr.press/v80/serra18a.html — Learns a task-specific attention mask that protects units important to earlier tasks.
