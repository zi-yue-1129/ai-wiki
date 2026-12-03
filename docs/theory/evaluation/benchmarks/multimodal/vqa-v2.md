---
related:
  - engineering/evaluation
  - reference/datasets
tags:
  - evaluation
  - benchmarks
  - multimodal
---

# VQA v2

VQA v2 is the balanced version of the Visual Question Answering benchmark. Visual question answering asks an open-ended question about an image and expects a short answer (Antol et al., 2015). VQA v2 was built after it was found that models could score well by answering from the question text alone (Goyal et al., 2016).

## Task and data

Given an image and a question such as "what colour is the bus?", the system returns an answer. In VQA v2 each question is paired with two images that give different answers, which removes the shortcut of answering from the most common response to that question (Goyal et al., 2016).

## Protocol and metric

Each question has ten human answers. Official VQA evaluation averages ten leave-one-out scores, each the number of matches among the remaining nine answers divided by three and capped at one (Antol et al., 2015; [official evaluation](https://visualqa.org/evaluation.html)). Answers are normalised before matching, so the normalisation rules must be stated.

### Visual walkthrough: ten leave-one-out subsets

<div role="region" tabindex="0" aria-label="Keyboard-focusable horizontally scrollable instructional figure" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/vqa-consensus-leave-one-out-still.svg" data-motion-src="../../../../assets/concept-animations/vqa-consensus-leave-one-out-motion.svg" data-still-src="../../../../assets/concept-animations/vqa-consensus-leave-one-out-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Three of ten answers match A. Excluding each matching answer yields two thirds; excluding each other answer yields one. The average is 0.9.">
</div>

The animation holds out one human answer at a time. For a fixed prediction A with three matching and seven nonmatching answers, holding out a match leaves two matches and earns $2/3$; holding out a nonmatch leaves three and earns 1. The bar accumulates each subset's credit divided by ten. The exact final score is $(3\times 2/3+7\times1)/10=0.9$, not 1. In general, if $m$ of ten normalized answers match, the score is the average of $\min(1,(m-1)/3)$ over the $m$ matching held-outs and $\min(1,m/3)$ over the $10-m$ nonmatching held-outs (omit empty groups). Constructed answers, not model measurements. On the site use Play/Pause (Enter/Space); narrow screens can scroll horizontally.

[GitHub-readable still](../../../../assets/concept-animations/vqa-consensus-leave-one-out-still.svg) · [Full animated SVG](../../../../assets/concept-animations/vqa-consensus-leave-one-out-motion.svg). *Original instructional figure, CC BY-SA 4.0.*

## What it shows

Balancing the data lowered the scores of models that relied on language priors, and it made image understanding necessary for good performance (Goyal et al., 2016). It is the standard test for showing whether a model uses the image at all.

## Limitations

- **Short answers.** Responses are one or a few words, so the benchmark does not test explanation or multi-step reasoning.
- **Annotator agreement.** Where human answers disagree, the score reflects the consensus rule as much as the model.
- **Saturation.** Recent multimodal systems score well, so differences need intervals.

## Related

- [MMMU](mmmu.md) tests college-level reasoning over images rather than short factual answers.
- [ImageNet](../vision/imagenet.md) is the classification benchmark that visual encoders are usually evaluated on first.
- [Multimodal family overview](index.md) compares the benchmarks in this area.

## References

### Seminal papers

- Goyal, Y. et al. (2016). *Making the V in VQA Matter: Elevating the Role of Image Understanding in Visual Question Answering*. arXiv. https://arxiv.org/abs/1612.00837 — Introduces the balanced dataset and the evidence that language priors inflated scores.
- Antol, S. et al. (2015). *VQA: Visual Question Answering*. arXiv. https://arxiv.org/abs/1505.00468 — Defines the open-ended task, the dataset and the consensus-based accuracy.

### Articles and documentation

- Yue, X. et al. (2023). *MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI*. arXiv. https://arxiv.org/abs/2311.16502 — A harder multimodal benchmark that follows VQA in testing reasoning.
- He, K. et al. (2015). *Deep Residual Learning for Image Recognition*. arXiv. https://arxiv.org/abs/1512.03385 — Residual networks, a common image encoder in visual question answering.

### Additional sources

- Recht, B. et al. (2019). *Do ImageNet Classifiers Generalize to ImageNet?* arXiv. https://arxiv.org/abs/1902.10811 — Shows that a re-collected test set can reveal fit to the original collection.
