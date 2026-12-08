---
status: draft
last_reviewed: 2026-10-28
related:
- brain-mind/neuroai
- theory/models/cnn
tags:
- neuroscience
- perception
aliases:
  - Yamins 2014
  - 效能最佳化的階層模型
  - Performance-optimised hierarchical models
---

# Performance-Optimised Networks Predict IT Cortex (Yamins et al. 2014)

Yamins et al. (2014) asked whether neural networks that are good at recognising objects also explain the responses of neurons in higher visual cortex. The answer they reported was yes, and that the match came from performance rather than from fitting the networks to neural data. The paper is a landmark of [NeuroAI](../../neuroai/index.md), and it set the pattern that later benchmark work followed.

This page is part of [Perception and the Visual System](../index.md). The parent page gives the overview; this page covers the method and its evidence.

## The problem

Object recognition in primates depends on the inferior temporal (IT) cortex, the highest area of the ventral visual stream. Its responses are hard to explain with simple models. A convolutional network trained for categorisation is one candidate, but a network that happens to categorise well might not share the brain's computations. The question was whether task performance alone selects the networks that match IT.

## The approach

The authors explored a family of hierarchical linear–nonlinear models with varying architectures and parameters. The model-family analysis included random sampling, optimization for categorization performance, and direct optimization for IT neural predictivity. The performance-optimized route selects candidates using task performance rather than neural responses (Yamins et al., 2014, Fig. 1).

The steps were:

1. Define a family of hierarchical networks, varying depth, filter sizes and connectivity.
2. Evaluate categorization performance with a classifier on model features; search model parameters using that score in the performance-optimized route.
3. Select the networks with high recognition performance. The selected model matches human performance on a range of recognition tasks.
4. Map each model layer to recorded IT and V4 responses to natural images, and measure how well it predicts each recording site. The abstract does not give the mapping method, so this page does not specify it.

In the task-optimized route, neural data are not used to select the model parameters; they are used to fit and evaluate neural readouts. The separate neural-predictivity optimization group is an explicit exception.

### Visual intuition: Select by task performance before neural evaluation

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/yamins-task-first-selection-still.svg" data-motion-src="../../../assets/concept-animations/yamins-task-first-selection-motion.svg" data-still-src="../../../assets/concept-animations/yamins-task-first-selection-still.svg" alt="Four models have task scores 0.55, 0.70, 0.80 and 0.90. D is selected before IT predictivity scores 0.20, 0.62, 0.40 and 0.72 are revealed. B outperforms C on IT predictivity despite a lower task score." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original animated teaching visual, CC BY-SA 4.0.* First compare the four task scores and select D (0.90). Only afterward reveal the IT predictivity scores on a scatterplot. Each point represents a fixed candidate, not a training trajectory. The task scores (A–D) are 0.55, 0.70, 0.80 and 0.90; the corresponding IT scores are 0.20, 0.62, 0.40 and 0.72. B is more neurally predictive than C despite lower task performance. A positive trend within a model family does not imply perfectly ordered rankings or identical computations. This synthetic example illustrates the task-only route, not a reproduction of Fig. 1 or measured results from the [original paper](https://doi.org/10.1073/pnas.1403112111).

On MkDocs, use Play/Pause (Enter or Space on the focused control); on narrow screens, swipe or focus the diagram region and use the arrow keys to scroll. Reduced-motion preferences retain the still image. [Static GitHub preview](../../../assets/concept-animations/yamins-task-first-selection-still.svg).

### Visual intuition: Compare layers against both cortical areas

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/yamins-layer-area-readout-still.svg" data-motion-src="../../../assets/concept-animations/yamins-layer-area-readout-motion.svg" data-still-src="../../../assets/concept-animations/yamins-layer-area-readout-still.svg" alt="A fixed model provides intermediate and final features. The illustrative prediction scores for V4 and IT are 0.65 and 0.25 from the middle layer, and 0.45 and 0.72 from the final layer." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original animated teaching visual, CC BY-SA 4.0.* Once the model is fixed, fit separate neural readouts from the middle and final features using training observations, then score each layer–area pair on held-out observations. The travelling markers indicate readout inputs; each row is revealed after evaluation. The invented scores are 0.65 (V4) and 0.25 (IT) for the middle layer, and 0.45 and 0.72 for the final layer. Compare the rows within each column, rather than assuming one layer is best for every area. The highlights indicate column maxima, not causal connections or anatomical identities. Yamins et al. (2014) found intermediate features predictive of V4 and top features predictive of IT; this two-by-two matrix is schematic, not their fitted readouts, recordings, or reported explained-variance values. It omits readout fitting and noise-correction details.

On MkDocs, use Play/Pause (Enter or Space on the focused control); on narrow screens, swipe or focus the diagram region and use the arrow keys to scroll. Reduced-motion preferences retain the still image. [Static GitHub preview](../../../assets/concept-animations/yamins-layer-area-readout-still.svg).

## Results

The abstract reports three findings:

- Within the family, categorisation performance was strongly correlated with how well a network predicted IT responses.
- The selected network, which matched human performance on a range of recognition tasks, predicted IT spiking responses to natural images at both single-site and population levels.
- Its intermediate layers predicted responses in V4, the area before IT.

The abstract gives no numerical correlation values or explained-variance figures, so this page does not quote any.

## Limitations

- The abstract does not say how many images or recording sites were used, so the size of the match cannot be judged from it. A good predictive fit does not show that the model uses the same computation as the brain.
- Predictive success on the tested images does not establish that the model generalises to other stimuli, species or tasks.
- Later benchmark work compares many more models against neural data. Whether this predictive power transfers across stimuli and species remains an open question.

## Connections

- **Method family**: the same logic, selecting models by task performance and then testing them on neural data, underlies later vision benchmarks. See [CNN](../../../theory/models/cnn/index.md) for the architecture family.
- **Shape bias**: a related question about what these networks learn is covered in [Shape Bias in CNNs (Geirhos et al. 2019)](../geirhos-2019/index.md).
- **Neuroscience background**: the cortical hierarchy and receptive fields the paper relies on are in [Neuroscience Basics](../../neuroscience/index.md).

## Open questions

- **How far does the match extend?** The abstract reports results for visual recognition and for IT and V4 recordings. Whether the match holds for other sensory systems and tasks is open.
- **Is performance the right selector?** Selecting by performance worked here, but other selection criteria might identify different models.

## References

### Seminal papers

- Yamins, D. L. K., Hong, H., Cadieu, C. F., Solomon, E. A., Seibert, D. & DiCarlo, J. J. (2014). Performance-optimized hierarchical models predict neural responses in higher visual cortex. *PNAS*. https://doi.org/10.1073/pnas.1403112111 — Shows that object-recognition performance predicts how well networks explain IT responses.
- Krizhevsky, A., Sutskever, I. & Hinton, G. E. (2012). ImageNet Classification with Deep Convolutional Neural Networks. *NeurIPS*. https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html — The AlexNet paper, the kind of network the 2014 study examined.
- Hubel, D. H. & Wiesel, T. N. (1962). Receptive fields, binocular interaction and functional architecture in the cat's visual cortex. *The Journal of Physiology*. https://doi.org/10.1113/jphysiol.1962.sp006837 — The receptive-field work behind the hierarchy the models imitate. (Reference reused from the Neuroscience Basics page; not re-checked for this page.)

### Surveys and reviews

- Lindsay, G. W. (2021). Convolutional Neural Networks as a Model of the Visual System: Past, Present, and Future. *Journal of Cognitive Neuroscience*. https://doi.org/10.1162/jocn_a_01544 — A review of how CNNs have been used as models of the visual system, and what they explain and miss.
- Kriegeskorte, N. (2015). Deep neural networks: a new framework for modelling biological vision and brain information processing. bioRxiv preprint. https://doi.org/10.1101/029876 — Argues for deep networks as candidate models of brain information processing, and discusses how such models should be evaluated.
